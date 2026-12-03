#!/usr/bin/env python3
"""Calibrate generalised boundary-pressure integration on a pulsating sphere."""
from __future__ import annotations
import argparse,csv,hashlib,importlib,json,platform,sys
from importlib.metadata import version
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
C0,RHO0,RADIUS_M=343.0,1.22,0.05
VELOCITY_M_S=1.0+0.0j
FREQUENCIES_HZ=np.array([200.0,400.0,800.0,1200.0])
def make_sphere_mesh(path,radius,mesh_size):
    import gmsh,meshio
    gmsh.initialize()
    try:
        gmsh.option.setNumber("General.Terminal",0); gmsh.option.setNumber("Mesh.MshFileVersion",2.2)
        gmsh.option.setNumber("Mesh.Binary",0); gmsh.option.setNumber("Mesh.MeshSizeMin",mesh_size); gmsh.option.setNumber("Mesh.MeshSizeMax",mesh_size)
        gmsh.model.add("radiation-impedance-sphere"); gmsh.model.occ.addSphere(0,0,0,radius); gmsh.model.occ.synchronize()
        surfaces=[tag for dim,tag in gmsh.model.getEntities(2) if dim==2]
        if len(surfaces)!=1: raise RuntimeError(f"Expected one sphere surface, found {len(surfaces)}")
        gmsh.model.addPhysicalGroup(2,surfaces,1); gmsh.model.setPhysicalName(2,1,"pulsating_sphere")
        gmsh.model.mesh.generate(2); gmsh.write(str(path))
    finally: gmsh.finalize()
    triangles=meshio.read(path).cells_dict.get("triangle")
    if triangles is None or len(triangles)==0: raise RuntimeError("Sphere mesh contains no triangles")
    return int(len(triangles))
def track_gmres(study):
    module=importlib.import_module("electroacPy.acousticSim.bem"); original=module.gmres; diagnostics=[]
    def wrapped(*args,**kwargs):
        kwargs["return_residuals"]=True; solution,info,residuals=original(*args,**kwargs)
        values=np.asarray(residuals,dtype=float).reshape(-1)
        diagnostics.append({"info":int(info),"iteration_count":int(len(values)),"final_callback_residual":float(values[-1]) if len(values) else None})
        return solution,info
    module.gmres=wrapped
    try: study.solve(solver="gmres")
    finally: module.gmres=original
    if len(diagnostics)!=len(study.frequency) or any(x["info"]!=0 for x in diagnostics): raise RuntimeError(f"Sphere BEM solves did not all converge: {diagnostics}")
    return diagnostics
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--output-dir",type=Path,default=Path("artifacts/radiation-impedance-sphere"))
    p.add_argument("--radius",type=float,default=RADIUS_M); p.add_argument("--mesh-size",type=float,default=RADIUS_M/6)
    p.add_argument("--frequencies",type=float,nargs="+",default=FREQUENCIES_HZ.tolist()); p.add_argument("--tolerance",type=float,default=1e-5)
    a=p.parse_args()
    if min(a.radius,a.mesh_size,a.tolerance)<=0: p.error("radius, mesh size and tolerance must be positive")
    f=np.asarray(a.frequencies,dtype=float)
    if len(f)==0 or np.any(~np.isfinite(f)) or np.any(f<=0) or np.any(np.diff(f)<=0): p.error("frequencies must be finite, positive and strictly increasing")
    out=a.output_dir.resolve(); out.mkdir(parents=True,exist_ok=True)
    import electroacPy,gmsh,meshio,scipy
    from electroacPy.acousticSim.bem import bem
    from radiation_impedance import integrate_generalised_pressure
    mesh=out/"pulsating-sphere.msh"; count=make_sphere_mesh(mesh,a.radius,a.mesh_size)
    study=bem(str(mesh),[1],[np.full(len(f),VELOCITY_M_S,dtype=complex)],f,domain="exterior",c_0=C0,rho_0=RHO0,tol=a.tolerance)
    gmres=track_gmres(study); rows=[]; details=[]
    for i,frequency in enumerate(f):
        force,diag=integrate_generalised_pressure(study.grid_sim,study.p_mesh[i,0],[1],"uniform_normal")
        zn=force/VELOCITY_M_S; omega=2*np.pi*frequency; k=omega/C0
        ps=1j*omega*RHO0*VELOCITY_M_S*a.radius/(1+1j*k*a.radius); za=4*np.pi*a.radius**2*ps/VELOCITY_M_S
        err=abs(zn-za)/abs(za)
        if not np.isfinite(zn.real) or not np.isfinite(zn.imag) or zn.real<=0: raise RuntimeError(f"Invalid sphere impedance at {frequency:g} Hz: {zn}")
        row={"frequency_hz":float(frequency),"numerical_zrad_real_n_s_m":float(zn.real),"numerical_zrad_imag_n_s_m":float(zn.imag),
             "analytical_zrad_real_n_s_m":float(za.real),"analytical_zrad_imag_n_s_m":float(za.imag),"relative_complex_error":float(err)}
        rows.append(row); details.append({**row,"integration":diag,"gmres":gmres[i]})
    with (out/"radiation-impedance.csv").open("w",newline="",encoding="utf-8") as stream:
        w=csv.DictWriter(stream,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    result={"case":"pulsating-sphere-generalised-radiation-impedance","geometry":{"radius_m":a.radius,"analytical_surface_area_m2":4*np.pi*a.radius**2,
        "mesh_triangle_count":count,"mesh_target_size_m":a.mesh_size,"mesh_sha256":hashlib.sha256(mesh.read_bytes()).hexdigest()},
        "medium":{"rho_kg_m3":RHO0,"c_m_s":C0},"solver":{"electroacPy_version":version("electroacPy"),"bempp_cl_version":version("bempp-cl"),
        "python_version":platform.python_version(),"numpy_version":np.__version__,"scipy_version":scipy.__version__,"domain":"exterior",
        "gmres_tolerance":a.tolerance,"gmres_source_solves":gmres},"frequency_results":details,
        "maximum_relative_complex_impedance_error":max(x["relative_complex_error"] for x in rows),
        "interpretation":["P1 centroid quadrature is exact on each planar triangle.","Faceted geometry and BEM solution both contribute to the analytical discrepancy.","Sphere calibration does not establish finite-plate impedance accuracy."]}
    (out/"results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8"); print(json.dumps(result,indent=2))
if __name__=="__main__": main()
