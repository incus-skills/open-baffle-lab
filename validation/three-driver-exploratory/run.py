#!/usr/bin/env python3
"""Preliminary three-driver frequency sweep with explicit evidence boundaries.

This is an exploratory free-air LEM / source-range sweep, not a baffle BEM,
complex acoustic summation, crossover or physical-driver prediction.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np

F_MIN_HZ = 20.0
F_MAX_HZ = 20_000.0
POINTS = 301
INPUT_V = 1.0
RHO_KG_M3 = 1.22
C_M_S = 343.0

# Source-reported usable/reproduction ranges. These are not flat-response
# limits and their test conditions are not assumed to be identical.
PUBLISHED_BANDS = {
    "alpha15a": (46.0, 3500.0),   # Eminence datasheet transcription
    "beta12lta": (48.0, 8000.0),  # datasheet/Loudspeaker Database transcription
    "ft17h": (5000.0, 35000.0),  # Fostex product page / catalogue
}

# Historical working windows retained as explicit hypotheses, not limits.
PROVISIONAL_WINDOWS = {
    "alpha15a": (40.0, 200.0),
    "beta12lta": (200.0, 5000.0),
    "ft17h": (5000.0, 35000.0),
}


def lem(frequency_hz: np.ndarray, *, re_ohm: float, le_h: float,
        mms_kg: float, cms_m_n: float, rms_ns_m: float,
        bl_tm: float, sd_m2: float) -> dict[str, np.ndarray]:
    """Small-signal free-air LEM driven by an ideal 1 V source."""
    omega = 2.0 * np.pi * frequency_hz
    s = 1j * omega
    ze = re_ohm + s * le_h
    zms = rms_ns_m + s * mms_kg + 1.0 / (s * cms_m_n)
    zin = ze + bl_tm**2 / zms
    current = INPUT_V / zin
    velocity = bl_tm * current / zms
    displacement = velocity / s
    return {
        "zin": zin,
        "velocity": velocity,
        "displacement": displacement,
        "volume_velocity": sd_m2 * velocity,
    }


def load_ft17h_impedance(path: Path, frequency_hz: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    data = np.genfromtxt(path, delimiter=",", names=True)
    source_f = data["frequency_Hz"]
    source_mag = data["impedance_magnitude_ohm_digitised"]
    source_phase = data["phase_deg_digitised_approx"]
    valid = (frequency_hz >= source_f.min()) & (frequency_hz <= source_f.max())
    mag = np.full(frequency_hz.shape, np.nan)
    phase = np.full(frequency_hz.shape, np.nan)
    # Interpolation is in log frequency. The source phase is approximate;
    # interpolation does not improve its evidence status.
    mag[valid] = np.interp(np.log10(frequency_hz[valid]), np.log10(source_f), source_mag)
    phase[valid] = np.interp(np.log10(frequency_hz[valid]), np.log10(source_f), source_phase)
    return mag, phase


def complex_fields(prefix: str, result: dict[str, np.ndarray], index: int) -> dict:
    row = {}
    for key in ("zin", "velocity", "displacement", "volume_velocity"):
        value = result[key][index]
        row[f"{prefix}_{key}_real"] = float(value.real)
        row[f"{prefix}_{key}_imag"] = float(value.imag)
        row[f"{prefix}_{key}_magnitude"] = float(abs(value))
    row[f"{prefix}_displacement_mm_per_V"] = float(abs(result["displacement"][index]) * 1e3)
    return row


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    output = Path("artifacts/three-driver-exploratory-sweep")
    output.mkdir(parents=True, exist_ok=True)
    frequency = np.geomspace(F_MIN_HZ, F_MAX_HZ, POINTS)
    omega = 2.0 * np.pi * frequency

    # Alpha-15A manufacturer catalogue projection. Rms is derived from
    # rounded Mms/Cms/Qms; catalogue Mms is stated to include air load.
    alpha_mms, alpha_cms, alpha_qms = 59e-3, 0.25e-3, 7.23
    alpha_rms = np.sqrt(alpha_mms / alpha_cms) / alpha_qms
    alpha = lem(frequency, re_ohm=5.88, le_h=0.84e-3,
                mms_kg=alpha_mms, cms_m_n=alpha_cms, rms_ns_m=alpha_rms,
                bl_tm=7.70, sd_m2=856.3e-4)

    # Beta-12LTA datasheet projection. Le is intentionally omitted so that
    # the factory and forum parameter sets share a Re-only electrical model;
    # this isolates the T/S-set comparison and is not a full Ze(f) model.
    beta_factory_mms, beta_factory_cms, beta_factory_qms = 36e-3, 0.34e-3, 6.44
    beta_factory_rms = np.sqrt(beta_factory_mms / beta_factory_cms) / beta_factory_qms
    beta_factory = lem(
        frequency, re_ohm=7.37, le_h=0.0, mms_kg=beta_factory_mms,
        cms_m_n=beta_factory_cms, rms_ns_m=beta_factory_rms,
        bl_tm=11.70, sd_m2=532.4e-4,
    )

    # Beta-12LTA diyAudio two-unit average. Cms and Mms are derived from
    # reported Vas/Sd/Fs using the declared medium; Rms is derived from
    # Mms/Cms/Qms. Le is unknown and is not borrowed from the datasheet.
    beta_forum_fs, beta_forum_vas = 53.38, 92.19e-3
    beta_forum_sd, beta_forum_qms = 530.93e-4, 5.17
    beta_forum_cms = beta_forum_vas / (RHO_KG_M3 * C_M_S**2 * beta_forum_sd**2)
    beta_forum_mms = 1.0 / ((2.0 * np.pi * beta_forum_fs)**2 * beta_forum_cms)
    beta_forum_rms = np.sqrt(beta_forum_mms / beta_forum_cms) / beta_forum_qms
    beta_forum = lem(
        frequency, re_ohm=7.30, le_h=0.0, mms_kg=beta_forum_mms,
        cms_m_n=beta_forum_cms, rms_ns_m=beta_forum_rms,
        bl_tm=11.96, sd_m2=beta_forum_sd,
    )

    ft_mag, ft_phase = load_ft17h_impedance(
        root / "docs/measurements/published-driver-charts/fostex-ft17h/ft17h-impedance-digitised.csv",
        frequency,
    )

    rows = []
    for i, f_hz in enumerate(frequency):
        row = {"frequency_hz": float(f_hz)}
        row.update(complex_fields("alpha15a", alpha, i))
        row.update(complex_fields("beta_factory", beta_factory, i))
        row.update(complex_fields("beta_forum", beta_forum, i))
        row["ft17h_impedance_magnitude_ohm_digitised"] = (
            float(ft_mag[i]) if np.isfinite(ft_mag[i]) else ""
        )
        row["ft17h_impedance_phase_deg_approx"] = (
            float(ft_phase[i]) if np.isfinite(ft_phase[i]) else ""
        )
        for name, (lo, hi) in PUBLISHED_BANDS.items():
            row[f"{name}_within_published_range"] = bool(lo <= f_hz <= hi)
        for name, (lo, hi) in PROVISIONAL_WINDOWS.items():
            row[f"{name}_within_provisional_window"] = bool(lo <= f_hz <= hi)
        row["alpha_beta_published_range_overlap"] = bool(
            PUBLISHED_BANDS["alpha15a"][0] <= f_hz <= PUBLISHED_BANDS["alpha15a"][1]
            and PUBLISHED_BANDS["beta12lta"][0] <= f_hz <= PUBLISHED_BANDS["beta12lta"][1]
        )
        row["beta_ft_published_range_overlap"] = bool(
            PUBLISHED_BANDS["beta12lta"][0] <= f_hz <= PUBLISHED_BANDS["beta12lta"][1]
            and PUBLISHED_BANDS["ft17h"][0] <= f_hz <= PUBLISHED_BANDS["ft17h"][1]
        )
        rows.append(row)

    with (output / "frequency-sweep.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "status": "exploratory; not predictive",
        "frequency_grid_hz": {"minimum": F_MIN_HZ, "maximum": F_MAX_HZ, "points": POINTS, "spacing": "logarithmic"},
        "input_normalisation": {"ideal_voltage_source_V": INPUT_V},
        "medium_for_forum_derivations": {"rho_kg_m3": RHO_KG_M3, "c_m_s": C_M_S},
        "alpha15a": {
            "source": "Eminence catalogue T/S projection",
            "parameters": {"Re_ohm": 5.88, "Le_mH": 0.84, "Mms_g": 59.0, "Cms_mm_N": 0.25, "Qms": 7.23, "Bl_Tm": 7.70, "Sd_cm2": 856.3},
            "derived": {"Rms_Ns_m": float(alpha_rms), "Fs_from_rounded_Mms_Cms_Hz": float(1/(2*np.pi*np.sqrt(alpha_mms*alpha_cms)))},
            "qualification": "Mms includes air load; free-air LEM only; no OB-1 radiation feedback."
        },
        "beta12lta_factory": {
            "source": "Eminence datasheet source record",
            "parameters": {"Re_ohm": 7.37, "Le_mH_source": 0.83, "Mms_g": 36.0, "Cms_mm_N": 0.34, "Qms": 6.44, "Qes": 0.55, "Bl_Tm": 11.70, "Sd_cm2": 532.4},
            "derived": {"Rms_Ns_m": float(beta_factory_rms), "Fs_from_rounded_Mms_Cms_Hz": float(1/(2*np.pi*np.sqrt(beta_factory_mms*beta_factory_cms)))},
            "qualification": "Le intentionally omitted in this comparative Re-only Beta LEM."
        },
        "beta12lta_forum_average": {
            "source": "diyAudio post #52, 2008-02-05; reported average of two units",
            "reported": {"Fs_Hz": 53.38, "Re_ohm": 7.30, "Qms": 5.17, "Qes": 0.66, "Qts": 0.59, "Vas_L": 92.19, "Sd_cm2": 530.93, "Bl_Tm": 11.96},
            "derived": {"Cms_mm_N": float(beta_forum_cms*1e3), "Mms_g": float(beta_forum_mms*1e3), "Rms_Ns_m": float(beta_forum_rms)},
            "qualification": "Le unknown; not borrowed from datasheet. Derived Cms/Mms depend on rho=1.22 kg/m3 and c=343 m/s."
        },
        "ft17h": {
            "source": "Fostex primary specifications plus separate third-party LIMP impedance digitisation",
            "manufacturer": {"nominal_impedance_ohm": 8.0, "sensitivity_db_w_m": 96.0, "reproduction_range_hz": [5000.0, 35000.0]},
            "third_party_impedance": {"frequency_range_hz": [20.0, 19330.54592], "samples": 120, "phase_status": "approximate; unaudited"},
            "qualification": "No FT17H T/S/LEM response or digitised manufacturer acoustic response curve; no flat-response assumption."
        },
        "source_reported_frequency_ranges_hz": PUBLISHED_BANDS,
        "provisional_investigation_windows_hz": PROVISIONAL_WINDOWS,
        "overlap_observations": {
            "alpha_beta_published_range_hz": [48.0, 3500.0],
            "beta_ft17h_published_range_hz": [5000.0, 8000.0],
            "alpha_ft17h_published_range": "no overlap in the stated source ranges",
            "qualification": "These are overlaps of source-reported frequency ranges, not measured response overlaps or crossover regions."
        },
        "model_boundaries": [
            "No baffle transfer function or BEM solve in this three-driver run.",
            "No coherent acoustic sum, acoustic phase, acoustic centre, driver placement, crossover filter or room/floor model.",
            "The Alpha-15A catalogue LEM does not feed OB-1 radiation impedance back into driver velocity.",
            "The Beta factory and forum sets are separate; both use a common Re-only approximation for this comparison. The forum Le is unknown.",
            "FT17H digitised impedance magnitude and approximate phase are third-party chart extraction, not native LIMP data; manufacturer acoustic response graph remains undigitised.",
            "Nominal sensitivities and published response bands are not treated as flat acoustic transfer functions.",
            "1 V is a normalisation, not an amplifier operating point."
        ]
    }
    (output / "run-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
