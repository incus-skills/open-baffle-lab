#!/usr/bin/env python3
"""Run a free-air Alpha-15A catalogue-parameter LEM diagnostic.

This is a source-model check only. It does not run BEM, select a baffle, or
represent measured parameters from a particular physical driver.
"""
from __future__ import annotations

import csv
import hashlib
import inspect
import json
import platform
import re
from importlib.metadata import version
from pathlib import Path

import electroacPy as ep
import numpy as np
import scipy
from electroacPy.loudspeakerSystem import apply_Velocity_From_EAD, updateResults
from electroacPy.speakerSim.electroAcousticDriver import electroAcousticDriver
from electroacPy.acousticSim.bem import bem

INPUT_V = 1.0
RE_OHM = 5.88
LE_H = 0.84e-3
CMS_M_N = 0.25e-3
MMS_KG = 59e-3
BL_TM = 7.70
SD_M2 = 856.3e-4
FS_HZ_PUBLISHED = 41.0
QMS_PUBLISHED = 7.23
QES_PUBLISHED = 1.53
QTS_PUBLISHED = 1.26
VAS_L_PUBLISHED = 260.0

# Derive Rms from the catalogue Qms using the relation used by ElectroAcPy.
# This is not an independent measured value.
RMS_NS_M = np.sqrt(MMS_KG / CMS_M_N) / QMS_PUBLISHED
FREQUENCIES_HZ = np.geomspace(10.0, 1000.0, 241)


def relative_max_error(actual: np.ndarray, expected: np.ndarray) -> float:
    scale = max(float(np.max(np.abs(expected))), np.finfo(float).tiny)
    return float(np.max(np.abs(actual - expected)) / scale)


def source_record(obj) -> dict:
    path = Path(inspect.getsourcefile(obj)).resolve()
    source = path.read_bytes()
    return {
        "path": str(path),
        "sha256": hashlib.sha256(source).hexdigest(),
    }


def compact_source(text: str) -> str:
    return re.sub(r"\s+", "", text)


def main() -> None:
    output = Path("artifacts/alpha15a-lem")
    output.mkdir(parents=True, exist_ok=True)

    system = ep.loudspeakerSystem(
        FREQUENCIES_HZ,
        c=343.0,
        rho=1.22,
    )
    system.lem_driver(
        "alpha15a_catalogue",
        INPUT_V,
        LE_H,
        RE_OHM,
        CMS_M_N,
        MMS_KG,
        RMS_NS_M,
        BL_TM,
        SD_M2,
    )
    driver = system.driver["alpha15a_catalogue"]

    omega = 2.0 * np.pi * FREQUENCIES_HZ
    s = 1j * omega
    ze = RE_OHM + s * LE_H
    zms = RMS_NS_M + s * MMS_KG + 1.0 / (s * CMS_M_N)
    zin = ze + BL_TM**2 / zms
    current = INPUT_V / zin
    velocity = BL_TM * current / zms
    displacement = velocity / s
    acceleration = velocity * s
    volume_velocity = SD_M2 * velocity

    comparisons = {
        "input_impedance": relative_max_error(np.asarray(driver.ZeTot), zin),
        "velocity": relative_max_error(np.asarray(driver.Hv), velocity),
        "displacement": relative_max_error(np.asarray(driver.Hx), displacement),
        "acceleration": relative_max_error(np.asarray(driver.Ha), acceleration),
        "volume_velocity": relative_max_error(np.asarray(driver.Q), volume_velocity),
    }
    if not all(np.all(np.isfinite(value)) for value in (
        driver.ZeTot, driver.Hv, driver.Hx, driver.Ha, driver.Q
    )):
        raise RuntimeError("The LEM returned non-finite values")
    if max(comparisons.values()) > 1e-10:
        raise RuntimeError(f"LEM response does not match the declared equations: {comparisons}")

    driver_init = inspect.getsource(electroAcousticDriver.__init__)
    system_module = inspect.getmodule(system.__class__)
    bem_module = inspect.getmodule(bem)
    lem_driver_source = inspect.getsource(system.__class__.lem_driver)
    study_bem_source = inspect.getsource(system.__class__.study_acousticBEM)
    apply_ead_source = inspect.getsource(apply_Velocity_From_EAD)
    update_results_source = inspect.getsource(updateResults)
    get_pmic_source = inspect.getsource(system.__class__.get_pMic)
    bem_solve_source = inspect.getsource(bem.solve)

    source_flags = {
        "lem_driver_builds_electroacoustic_driver": "electroAcousticDriver(" in lem_driver_source,
        "driver_velocity_formula_excludes_radiation_impedance": (
            "self.Hv=Bl/self.Ze/(self.Zms+Bl**2/self.Ze)*self.U"
            in compact_source(driver_init)
        ),
        "bem_study_uses_unit_velocity_transfer": "surf_v.append(np.ones(Nfft))"
        in compact_source(study_bem_source),
        "postprocess_reads_driver_velocity": "v=ls.driver[radiatorName].v"
        in compact_source(apply_ead_source),
        "postprocess_attaches_transfer_function": "addTransferFunction" in apply_ead_source,
        "update_results_applies_ead_velocity": "apply_Velocity_From_EAD" in update_results_source,
        "bem_solver_uses_supplied_surface_coefficients": "self.coeff_radSurf" in bem_solve_source,
        "bem_solver_has_no_driver_feedback_reference": "self.radiator" not in compact_source(bem_solve_source),
        "get_pMic_applies_postprocessed_transfer_functions": "updateResults" in get_pmic_source and "getPressure" in get_pmic_source,
    }

    source_audit = {
        "package": "electroacPy",
        "package_version": version("electroacPy"),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "scipy_version": scipy.__version__,
        "source_files": {
            "electroAcousticDriver": source_record(electroAcousticDriver),
            "loudspeakerSystem": source_record(system_module.loudspeakerSystem),
            "bem": source_record(bem),
        },
        "implementation_flags": source_flags,
        "relevant_source": {
            "electroAcousticDriver.__init__": driver_init,
            "loudspeakerSystem.lem_driver": lem_driver_source,
            "loudspeakerSystem.study_acousticBEM": study_bem_source,
            "apply_Velocity_From_EAD": apply_ead_source,
            "updateResults": update_results_source,
            "loudspeakerSystem.get_pMic": get_pmic_source,
        },
    }
    (output / "package-source-audit.json").write_text(
        json.dumps(source_audit, indent=2) + "\n", encoding="utf-8"
    )

    rows = []
    for index, frequency in enumerate(FREQUENCIES_HZ):
        rows.append({
            "frequency_hz": float(frequency),
            "zin_real_ohm": float(np.real(driver.ZeTot[index])),
            "zin_imag_ohm": float(np.imag(driver.ZeTot[index])),
            "zin_magnitude_ohm": float(abs(driver.ZeTot[index])),
            "zin_phase_deg": float(np.angle(driver.ZeTot[index], deg=True)),
            "displacement_real_m_per_v": float(np.real(driver.Hx[index])),
            "displacement_imag_m_per_v": float(np.imag(driver.Hx[index])),
            "displacement_magnitude_mm_per_v": float(abs(driver.Hx[index]) * 1e3),
            "velocity_real_m_s_per_v": float(np.real(driver.Hv[index])),
            "velocity_imag_m_s_per_v": float(np.imag(driver.Hv[index])),
            "velocity_magnitude_m_s_per_v": float(abs(driver.Hv[index])),
            "acceleration_magnitude_m_s2_per_v": float(abs(driver.Ha[index])),
            "volume_velocity_m3_s_per_v": float(abs(driver.Q[index])),
        })
    with (output / "frequency-response.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    derived = {
        "Rms_ohm_s_per_m": float(RMS_NS_M),
        "Fs_hz": float(driver.Fs),
        "Qms": float(driver.Qms),
        "Qes": float(driver.Qes),
        "Qts": float(driver.Qts),
        "Vas_l": float(driver.Vas * 1e3),
        "area_equivalent_radius_mm": float(np.sqrt(SD_M2 / np.pi) * 1e3),
        "Vd_cm3_at_Xmax": float(SD_M2 * 3.8e-3 * 1e6),
    }
    result = {
        "case": "alpha15a-catalogue-free-air-lem",
        "status": "executed; acoustic and physical-driver validation not established",
        "input": {
            "model": "Eminence catalogue small-signal T/S projection",
            "drive": "ideal 1.0 V source for transfer-function normalisation only",
            "Re_ohm": RE_OHM,
            "Le_h": LE_H,
            "Cms_m_per_n": CMS_M_N,
            "Mms_kg": MMS_KG,
            "Rms_ns_per_m": RMS_NS_M,
            "Rms_derivation": "sqrt(Mms/Cms)/Qms using the package's Qms definition",
            "Bl_tm": BL_TM,
            "Sd_m2": SD_M2,
            "Xmax_one_way_mm": 3.8,
            "frequency_hz": FREQUENCIES_HZ.tolist(),
            "medium": {"rho_kg_m3": 1.22, "c_m_s": 343.0},
        },
        "published_reference": {
            "Fs_hz": FS_HZ_PUBLISHED,
            "Qms": QMS_PUBLISHED,
            "Qes": QES_PUBLISHED,
            "Qts": QTS_PUBLISHED,
            "Vas_l": VAS_L_PUBLISHED,
        },
        "package_derived": derived,
        "maximum_relative_difference_from_independent_equations": comparisons,
        "source_audit": {
            "package_version": source_audit["package_version"],
            "source_files": source_audit["source_files"],
            "implementation_flags": source_flags,
        },
        "interpretation": [
            "Small-signal free-air LEM only; no BEM solve was run.",
            "The 1 V input is a normalisation, not an amplifier or operating-level assumption.",
            "Rms is derived from rounded catalogue Mms, Cms and Qms; it is not a separately published manufacturer value.",
            "Package-derived Fs and Vas may differ slightly from catalogue values because the published T/S values are rounded and the package recomputes them from Mms, Cms, Sd and the selected medium.",
            "No cone/surround geometry, baffle, floor/room, slot, T-Bass, crossover, amplifier output impedance, nonlinear behaviour, thermal compression or physical-unit measurement is represented.",
            "Source inspection records the exact installed package files and relevant LEM/BEM coupling code; interpretation remains subject to reviewing the retained source audit.",
        ],
    }
    (output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print(f"electroacPy version: {source_audit['package_version']}")
    print(f"Catalogue-derived Rms: {RMS_NS_M:.8f} N s/m")
    print("Package-derived Fs/Qms/Qes/Qts/Vas:")
    print(json.dumps(derived, indent=2))
    print("Maximum relative differences from independent equations:")
    print(json.dumps(comparisons, indent=2))
    print("Installed source audit flags:")
    print(json.dumps(source_flags, indent=2))
    print(f"Results written to {output}")


if __name__ == "__main__":
    main()
