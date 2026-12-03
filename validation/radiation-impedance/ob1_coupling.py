#!/usr/bin/env python3
"""Extract OB-1 rigid-piston radiation impedance and compare LEM projections.

The direct addition of raw OB-1 radiation impedance to catalogue Zms is an
uncorrected diagnostic only: catalogue Mms is published as including air load.
"""
from __future__ import annotations
import argparse,csv,hashlib,importlib,json,platform,sys
from importlib.metadata import version
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

RHO0,C0=1.22,343.0
FRONT_GROUP,REAR_GROUP=3,4
GLOBAL_MOTION=[0.0,0.0,1.0]
POLAR_ANGLES_DEG=[0.0,20.0,40.0,60.0,80.0]
OBSERVATION_RADIUS_M=1.0
# Catalogue Alpha-15A primitive parameters; Rms is derived from rounded Mms/Cms/Qms.
RE,LE,MMS,CMS,QMS,BL,SD,XMAX=5.88,0.84e-3,59e-3,0.25e-3,7.23,7.70,856.3e-4,3.80e-3
RMS=float(np.sqrt(MMS/CMS)/QMS)
INPUT_VOLTAGE=1.0+0.0j

def track_gmres(study):
    module=importlib.import_module("electroacPy.acousticSim.bem"); original=module.gmres; records=[]
    def wrapped(*args,**kwargs):
        kwargs["return_residuals"]=True; solution,info,residuals=original(*args,**kwargs)
        values=np.asarray(residuals,dtype=float).reshape(-1)
        records.append({"info":int(info),"iteration_count":int(len(values)),
                        "final_callback_residual":float(values[-1]) if len(values) else None})
        return solution,info
    module.gmres=wrapped
    try: study.solve(solver="gmres")
    finally: module.gmres=original
    if len(records)!=2*len(study.frequency) or any(x["info"]!=0 for x in records):
        raise RuntimeError(f"OB-1 source solves did not all converge: {records}")
    return records

def pair(z):
    return {"real":float(np.real(z)),"imag":float(np.imag(z))}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mesh",type=Path,required=True)
    p.add_argument("--geometry-audit",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,default=Path("artifacts/ob1-radiation-impedance"))
    p.add_argument("--frequencies",type=str,default="200,250")
    p.add_argument("--tolerance",type=float,default=1e-5)
    p.add_argument("--voltage",type=complex,default=INPUT_VOLTAGE)
    a=p.parse_args()
    f=np.asarray([float(x.strip()) for x in a.frequencies.split(",")],dtype=float)
    if len(f)==0 or np.any(~np.isfinite(f)) or np.any(f<=0) or np.any(np.diff(f)<=0): p.error("frequencies must be finite, positive and strictly increasing")
    if a.tolerance<=0: p.error("tolerance must be positive")
    mesh=a.mesh.resolve(); audit_path=a.geometry_audit.resolve()
    if not mesh.is_file() or not audit_path.is_file(): p.error("mesh and geometry audit must exist")
    audit=json.loads(audit_path.read_text(encoding="utf-8"))
    import electroacPy,meshio,scipy
    from electroacPy.acousticSim.bem import bem
    from radiation_impedance import integrate_generalised_pressure
    study=bem(str(mesh),[FRONT_GROUP,REAR_GROUP],
        [np.full(len(f),1+0j,dtype=complex),np.full(len(f),1+0j,dtype=complex)],
        f,domain="exterior",c_0=C0,rho_0=RHO0,tol=a.tolerance,
        direction=[GLOBAL_MOTION,GLOBAL_MOTION])
    gmres=track_gmres(study)
    rows=[]; detail=[]; zrad_values=[]; p_unit_values=[]
    # A single rigid diaphragm translates in +Z. Sum the boundary-pressure
    # fields from both independent source solves before integrating p*n_z.
    for i,frequency in enumerate(f):
        total_boundary_pressure=study.p_mesh[i,0]+study.p_mesh[i,1]
        force,diag=integrate_generalised_pressure(study.grid_sim,total_boundary_pressure,
            [FRONT_GROUP,REAR_GROUP],mode="normal_translation",axis=GLOBAL_MOTION)
        zrad=force/(1.0+0.0j)
        if not np.isfinite(zrad.real) or not np.isfinite(zrad.imag) or zrad.real<=0:
            raise RuntimeError(f"Non-finite or non-passive OB-1 radiation impedance at {frequency:g} Hz: {zrad}")
        zrad_values.append(zrad)
        detail.append({"frequency_hz":float(frequency),"zrad_n_s_m":pair(zrad),
            "generalised_force_n":pair(force),"integration":diag,
            "gmres_source_solves":gmres[2*i:2*i+2]})
    # External field uses the same prescribed unit-velocity BEM source.
    points=[]; pairs=[]
    geometry=audit["geometry"]; thickness=float(geometry["trial_thickness_m"])
    cx,cy=map(float,geometry["diaphragm_centre_m"]); mid=thickness/2
    for angle_deg in POLAR_ANGLES_DEG:
        angle=np.deg2rad(angle_deg); x=cx+OBSERVATION_RADIUS_M*np.sin(angle); z=OBSERVATION_RADIUS_M*np.cos(angle)
        fi=len(points); points.append([x,cy,mid+z]); ri=len(points); points.append([x,cy,mid-z])
        pairs.append({"angle_deg":angle_deg,"front_index":fi,"rear_index":ri})
    p_total,p_sources=study.getMicPressure(np.asarray(points),individualSpeakers=True)
    p_total=np.asarray(p_total,dtype=complex); p_sources=np.asarray(p_sources,dtype=complex)
    if p_total.shape!=(len(f),len(points)) or p_sources.shape!=(len(f),len(points),2):
        raise RuntimeError(f"Unexpected microphone pressure shapes: {p_total.shape}, {p_sources.shape}")
    if not np.allclose(p_total,np.sum(p_sources,axis=2),rtol=1e-10,atol=1e-12):
        raise RuntimeError("Total pressure does not equal sum of the two source contributions")
    # Independently evaluate scalar free-air and direct-addition diagnostic equations.
    rows=[]
    for i,frequency in enumerate(f):
        w=2*np.pi*frequency; ze=RE+1j*w*LE; zms=RMS+1j*w*MMS+1/(1j*w*CMS); zr=zrad_values[i]
        v_free=BL*a.voltage/(ze*zms+BL**2)
        v_loaded=BL*a.voltage/(ze*(zms+zr)+BL**2)
        x_free=v_free/(1j*w); x_loaded=v_loaded/(1j*w)
        excursion_free=abs(x_free)/XMAX; excursion_loaded=abs(x_loaded)/XMAX
        row={"frequency_hz":float(frequency),"zrad_real_n_s_m":float(zr.real),"zrad_imag_n_s_m":float(zr.imag),
            "free_air_velocity_real_m_s":float(v_free.real),"free_air_velocity_imag_m_s":float(v_free.imag),
            "uncorrected_loaded_velocity_real_m_s":float(v_loaded.real),"uncorrected_loaded_velocity_imag_m_s":float(v_loaded.imag),
            "free_air_displacement_um":float(abs(x_free)*1e6),"uncorrected_loaded_displacement_um":float(abs(x_loaded)*1e6),
            "free_air_xmax_ratio":float(excursion_free),"uncorrected_loaded_xmax_ratio":float(excursion_loaded),
            "free_air_input_impedance_real_ohm":float((ze+BL**2/zms).real),"free_air_input_impedance_imag_ohm":float((ze+BL**2/zms).imag)}
        for label,velocity in [("free_air",v_free),("uncorrected_loaded",v_loaded)]:
            for j,pairing in enumerate(pairs):
                idx=pairing["front_index"]; value=p_total[i,idx]*velocity
                row[f"{label}_pressure_{pairing['angle_deg']:g}deg_real_pa"]=float(value.real)
                row[f"{label}_pressure_{pairing['angle_deg']:g}deg_imag_pa"]=float(value.imag)
        rows.append(row)
    out=a.output_dir.resolve(); out.mkdir(parents=True,exist_ok=True)
    with (out/"ob1-radiation-impedance-and-lem.csv").open("w",newline="",encoding="utf-8") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    mesh_data=meshio.read(mesh); tri=mesh_data.cells_dict.get("triangle")
    result={"case":"OB-1 rigid translating area-equivalent piston radiation impedance",
        "status":"prescribed-velocity BEM extraction; free-air LEM and uncorrected direct-addition scalar equations evaluated independently",
        "convention":{"time_dependence":"exp(+j omega t)","outgoing_wave":"exp(-j k r)",
            "physical_motion":"one diaphragm translates globally in +Z; both face source groups use the same physical velocity",
            "generalised_force":"integral over groups 3 and 4 of total boundary pressure times n_z",
            "radiation_impedance":"generalised force divided by unit global +Z diaphragm velocity",
            "passive_sign_check":"positive real part required and observed"},
        "geometry":{"source_model":"idealised rigid finite plate with area-equivalent flush piston",
            "trial_thickness_m":thickness,"baffle_width_m":geometry["baffle_width_m"],"baffle_height_m":geometry["baffle_height_m"],
            "diaphragm_centre_m":[cx,cy],"mesh_file":mesh.name,"mesh_sha256":hashlib.sha256(mesh.read_bytes()).hexdigest(),
            "triangle_count":int(len(tri)),"physical_groups_integrated":[FRONT_GROUP,REAR_GROUP]},
        "medium":{"rho_kg_m3":RHO0,"c_m_s":C0},
        "solver":{"electroacPy_version":version("electroacPy"),"bempp_cl_version":version("bempp-cl"),
            "python_version":platform.python_version(),"numpy_version":np.__version__,"scipy_version":scipy.__version__,
            "domain":"exterior","method":"gmres","tolerance":a.tolerance,"source_solves":gmres},
        "lem":{"parameter_source":"Eminence Alpha-15A catalogue values as transcribed in docs/design/alpha-15a-source-model.md",
            "Re_ohm":RE,"Le_H":LE,"Mms_kg":MMS,"Cms_m_per_N":CMS,"Qms":QMS,"Rms_derived_N_s_m":RMS,
            "Bl_T_m":BL,"Sd_m2":SD,"Xmax_one_way_m":XMAX,"input_voltage_V":pair(a.voltage),
            "air_load_caveat":"Catalogue Mms is stated to include air load. No reference impedance convention has been established; direct addition of raw OB-1 Zrad is an uncorrected illustrative projection, not a physically reconciled loaded-driver prediction."},
        "frequency_results":[{**detail[i],"lem_and_field":rows[i]} for i in range(len(f))],
        "interpretation_limits":["The BEM result is for a rigid uniform-velocity area-equivalent piston on the existing OB-1 fixture.",
            "The free-air LEM is retained as the baseline. The raw OB-1 radiation impedance is not corrected for the acoustic air load already included in catalogue Mms.",
            "Uncorrected loaded velocity, excursion ratio and pressure are diagnostics only; do not interpret them as validated Alpha-15A physical-unit predictions.",
            "No physical measurements, room/floor, slot, crossover, nonlinear or cone/surround effects are represented."]}
    (out/"results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
