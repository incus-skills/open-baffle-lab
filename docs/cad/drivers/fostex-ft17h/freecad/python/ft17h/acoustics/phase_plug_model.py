"""Parameterised analytical interfaces for the FT17H phase-plug investigation.

This module deliberately separates stock-driver inputs, replaceable horn
profiles, diaphragm geometry, phase-plug envelope and derived acoustic
quantities. It is pure Python so the relationships can be tested without
FreeCAD. It does not claim that the present placeholder values describe the
physical driver or that geometric path equality predicts acoustic phase.
"""
import math


DEFAULT_DIAPHRAGM_PARAMETERS = {
    "dome_chord": {
        "value": 16.0, "unit": "mm", "status": "provisional_placeholder",
        "provenance": "Illustrative 16 mm chord supplied by the user as a generic aluminium-dome example; not an FT17H measurement.",
    },
    "dome_sagitta": {
        "value": 4.0, "unit": "mm", "status": "provisional_placeholder",
        "provenance": "Illustrative 4 mm sagitta supplied with the generic dome example; not an FT17H measurement.",
    },
    "dome_profile_model": {
        "value": "spherical_cap", "unit": "model", "status": "provisional_model_choice",
        "provenance": "Spherical cap is a convenient editable starting approximation; actual FT17H diaphragm profile remains unresolved.",
    },
}


DEFAULT_MODEL_PARAMETERS = {
    "horn_profile_model": {
        "value": "stock_tractrix_approximation", "unit": "model",
        "status": "provisional_model_choice",
        "provenance": "Nearest current mathematical approximation to the undimensioned internal horn profile; retained pending physical profile measurement.",
    },
    "waveguide_perturbation": {
        "value": "geddes_constant_directivity_design_criteria", "unit": "design_context",
        "status": "investigative_perturbation",
        "provenance": "Used to question throat-exit field and passage behaviour; does not replace the stock FT17H horn profile or assert a Geddes horn implementation.",
    },
}


def _value(records, key, defaults):
    record = records[key] if key in records else defaults.get(key)
    if record is None:
        raise KeyError("Missing required parameter: %s" % key)
    return record.get("value") if isinstance(record, dict) else record


def tractrix_axial_from_mouth(mouth_radius, local_radius):
    """Axial distance from mouth plane for an ideal circular tractrix."""
    a = float(mouth_radius)
    r = float(local_radius)
    if a <= 0.0 or r <= 0.0 or r > a:
        raise ValueError("Tractrix radii require 0 < local radius <= mouth radius")
    q = math.sqrt(max(0.0, a * a - r * r))
    return a * math.log((a + q) / r) - q


def spherical_cap_radius(chord, sagitta):
    """Return sphere radius for a circular cap, given chord and sagitta."""
    c, h = float(chord), float(sagitta)
    if c <= 0.0 or h <= 0.0 or h >= c:
        raise ValueError("Spherical-cap chord and sagitta must be positive, with sagitta < chord")
    return (h * h + (c / 2.0) ** 2) / (2.0 * h)


def spherical_cap_profile_radius(axial_from_base, chord, sagitta):
    """Radius of a spherical cap at axial height measured from its base plane."""
    c, h, z = float(chord), float(sagitta), float(axial_from_base)
    if c <= 0.0 or h <= 0.0 or z < 0.0 or z > h:
        raise ValueError("Cap station must lie between base and apex")
    sphere_r = spherical_cap_radius(c, h)
    centre_z = h - sphere_r
    radicand = sphere_r * sphere_r - (z - centre_z) ** 2
    return math.sqrt(max(0.0, radicand))



def annular_passage_area(outer_radius, inner_radius):
    """Ideal axisymmetric annular area at one matched axial station.

    This is a geometric area descriptor only. It excludes radial supports,
    boundary-layer effects, non-axisymmetric flow and frequency-dependent
    acoustic impedance/phase.
    """
    outer, inner = float(outer_radius), float(inner_radius)
    if inner < 0.0 or outer <= inner:
        raise ValueError("Annular passage requires outer radius > non-negative inner radius")
    return math.pi * (outer * outer - inner * inner)


def annular_passage_area_profile(stations):
    """Evaluate ideal annular area from (x, horn radius, plug radius) stations.

    The supplied radii must already share a common axial datum. This function
    does not register or infer the relative axial placement of horn and plug.
    """
    resolved = []
    previous_x = None
    for station in stations:
        if len(station) != 3:
            raise ValueError("Each passage station must be (axial_position, horn_radius, plug_radius)")
        x, horn_radius, plug_radius = (float(value) for value in station)
        if previous_x is not None and x <= previous_x:
            raise ValueError("Passage axial stations must be strictly increasing")
        area = annular_passage_area(horn_radius, plug_radius)
        resolved.append({
            "axial_position": x,
            "horn_inner_radius": horn_radius,
            "phase_plug_outer_radius": plug_radius,
            "axisymmetric_clear_area": area,
        })
        previous_x = x
    if len(resolved) < 2:
        raise ValueError("At least two matched axial stations are required")
    return tuple(resolved)


def resolve_model(horn_parameters, diaphragm_parameters=None,
                  phase_plug_parameters=None, horn_profile=None):
    """Resolve current interfaces and derived geometry without selecting acoustics.

    horn_profile may be a callable (mouth_radius, local_radius) -> axial
    distance. The default is the retained stock tractrix approximation.
    A future measured or alternative profile can implement the same interface.
    """
    horn_parameters = horn_parameters or {}
    diaphragm_parameters = diaphragm_parameters or {}
    phase_plug_parameters = phase_plug_parameters or {}

    throat_d = float(_value(horn_parameters, "horn_throat_id", {}))
    mouth_d = float(_value(horn_parameters, "horn_mouth_id", {}))
    if throat_d <= 0.0 or mouth_d <= throat_d:
        raise ValueError("Horn clear mouth ID must exceed positive clear throat ID")
    throat_r, mouth_r = throat_d / 2.0, mouth_d / 2.0

    profile = horn_profile or tractrix_axial_from_mouth
    horn_depth = float(profile(mouth_r, throat_r))
    if horn_depth <= 0.0:
        raise ValueError("Horn profile must return a positive throat-to-mouth depth")

    chord = float(_value(diaphragm_parameters, "dome_chord",
                         DEFAULT_DIAPHRAGM_PARAMETERS))
    sagitta = float(_value(diaphragm_parameters, "dome_sagitta",
                           DEFAULT_DIAPHRAGM_PARAMETERS))
    dome_radius = spherical_cap_radius(chord, sagitta)
    dome_edge_area = math.pi * (chord / 2.0) ** 2
    throat_area = math.pi * throat_r ** 2

    bullet_radius = float(_value(phase_plug_parameters, "bullet_max_radius",
                                 {"bullet_max_radius": {"value": 4.2}}))
    if bullet_radius <= 0.0 or bullet_radius >= throat_r:
        raise ValueError("Phase-plug maximum radius must be positive and smaller than throat radius")
    axisymmetric_clear_area = math.pi * (throat_r ** 2 - bullet_radius ** 2)

    return {
        "horn_profile_model": (
            "stock_tractrix_approximation" if horn_profile is None
            else "injected_replaceable_profile"
        ),
        "waveguide_perturbation": _value(
            {}, "waveguide_perturbation", DEFAULT_MODEL_PARAMETERS
        ),
        "horn_throat_id": throat_d,
        "horn_mouth_id": mouth_d,
        "horn_throat_area": throat_area,
        "horn_mouth_area": math.pi * mouth_r ** 2,
        "horn_throat_to_mouth_depth": horn_depth,
        "horn_area_expansion_ratio": (mouth_r / throat_r) ** 2,
        "diaphragm_dome_chord": chord,
        "diaphragm_dome_sagitta": sagitta,
        "diaphragm_spherical_cap_radius": dome_radius,
        "diaphragm_edge_area": dome_edge_area,
        "phase_plug_max_radius": bullet_radius,
        "axisymmetric_throat_clear_area": axisymmetric_clear_area,
        "axisymmetric_throat_clear_area_ratio": axisymmetric_clear_area / throat_area,
        "evidence_boundary": (
            "Horn diameters retain the front_case builder's raster-derived provisional provenance. "
            "Dome chord and sagitta are illustrative generic placeholders, not FT17H data. "
            "Plug radius remains a generic scaffold value. Axisymmetric clear area excludes "
            "support-arm blockage and is not the actual three-channel passage area. "
            "No acoustic phase, impedance, directivity or performance validation is implied."
        ),
    }
