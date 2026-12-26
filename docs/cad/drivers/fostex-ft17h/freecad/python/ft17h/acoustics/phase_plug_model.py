"""Parameterised analytical interfaces for the FT17H phase-plug investigation.

This module deliberately separates stock-driver inputs, replaceable horn
profiles, diaphragm geometry, phase-plug candidate geometry and derived
passage descriptors. It is pure Python so relationships can be tested without
FreeCAD. It does not claim that provisional values describe the physical
driver or that geometric passage area predicts acoustic directivity.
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


def tractrix_radius_at_throat_station(axial_from_throat, mouth_radius,
                                       throat_radius):
    """Invert the retained tractrix to obtain horn radius at a throat-based Z.

    Z=0 is the throat and Z=depth is the mouth. The result is only defined
    within that stock-horn interval; plug portions outside it need a separately
    evidenced/injected continuation rather than extrapolation.
    """
    x = float(axial_from_throat)
    mouth = float(mouth_radius)
    throat = float(throat_radius)
    if throat <= 0.0 or mouth <= throat:
        raise ValueError("Tractrix requires mouth radius > positive throat radius")
    depth = tractrix_axial_from_mouth(mouth, throat)
    tolerance = max(1e-9, depth * 1e-10)
    if x < -tolerance or x > depth + tolerance:
        raise ValueError("Axial station lies outside the registered tractrix horn")
    x = min(depth, max(0.0, x))
    if x <= tolerance:
        return throat
    if depth - x <= tolerance:
        return mouth
    low, high = throat, mouth
    # x(r) = depth - axial_from_mouth(r) is strictly increasing.
    for _ in range(80):
        mid = (low + high) / 2.0
        mid_x = depth - tractrix_axial_from_mouth(mouth, mid)
        if mid_x < x:
            low = mid
        else:
            high = mid
    return (low + high) / 2.0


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


def phase_plug_power_profile(axial_position, base_axial_position,
                             tip_axial_position, base_radius, alpha):
    """Evaluate r=rPT*(1-u**alpha), with u measured base-to-tip.

    The base and tip axial positions are independent registered parameters;
    either increasing or decreasing global Z is supported. For finite positive
    alpha the tip derivative with respect to u is -rPT*alpha (finite). At the
    base it is singular for alpha<1, finite for alpha=1 and zero for alpha>1.
    """
    z = float(axial_position)
    base_z, tip_z = float(base_axial_position), float(tip_axial_position)
    radius, exponent = float(base_radius), float(alpha)
    if radius <= 0.0 or exponent <= 0.0 or tip_z == base_z:
        raise ValueError("Plug base radius and alpha must be positive; base and tip stations must differ")
    u = (z - base_z) / (tip_z - base_z)
    tolerance = 1e-12
    if u < -tolerance or u > 1.0 + tolerance:
        raise ValueError("Axial station lies outside the registered plug base-to-tip interval")
    u = min(1.0, max(0.0, u))
    return radius * (1.0 - u ** exponent)


def annular_passage_area(outer_radius, inner_radius):
    """Ideal axisymmetric annular area at one matched axial station."""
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


def registered_phase_plug_passage(horn_parameters, phase_plug_parameters,
                                  sample_count=41, horn_radius_profile=None):
    """Couple a candidate alpha-meridian to a registered horn passage.

    Required plug parameters:
      bullet_max_radius (rPT), bullet_alpha, bullet_base_axial_from_throat,
      bullet_tip_axial_from_throat. The axial positions are measured from the
      horn throat datum in mm; their order defines the base-to-tip direction.

    Optional arm parameters:
      support_arm_count (default 3), support_arm_width, support_arm_height,
      support_arm_invalid_zones (pairs of throat-based axial coordinates).
    Width and height are cross-sectional dimensions in the plane normal to the
    acoustic axis. If either is absent, A_eff is deliberately left unresolved.
    """
    horn_parameters = horn_parameters or {}
    plug = phase_plug_parameters or {}
    throat_r = float(_value(horn_parameters, "horn_throat_id", {})) / 2.0
    mouth_r = float(_value(horn_parameters, "horn_mouth_id", {})) / 2.0
    depth = tractrix_axial_from_mouth(mouth_r, throat_r)
    base_z = float(_value(plug, "bullet_base_axial_from_throat", {}))
    tip_z = float(_value(plug, "bullet_tip_axial_from_throat", {}))
    base_radius = float(_value(plug, "bullet_max_radius", {}))
    alpha = float(_value(plug, "bullet_alpha", {}))
    count = int(_value(plug, "support_arm_count", {"support_arm_count": {"value": 3}}))
    if sample_count < 2 or count < 0:
        raise ValueError("At least two stations and a non-negative support-arm count are required")
    if base_radius <= 0.0 or alpha <= 0.0 or base_z == tip_z:
        raise ValueError("Invalid phase-plug radius, alpha or axial registration")
    if min(base_z, tip_z) < -1e-9 or max(base_z, tip_z) > depth + 1e-9:
        raise ValueError("Registered plug extends outside the tractrix horn interval; provide evidenced horn continuation separately")
    if horn_radius_profile is None:
        horn_radius_profile = lambda z: tractrix_radius_at_throat_station(z, mouth_r, throat_r)

    arm_width = plug.get("support_arm_width")
    arm_height = plug.get("support_arm_height")
    if isinstance(arm_width, dict):
        arm_width = arm_width.get("value")
    if isinstance(arm_height, dict):
        arm_height = arm_height.get("value")
    arm_dimensions_known = arm_width is not None and arm_height is not None
    if arm_dimensions_known:
        arm_width, arm_height = float(arm_width), float(arm_height)
        if arm_width <= 0.0 or arm_height <= 0.0:
            raise ValueError("Support-arm cross-sectional width and height must be positive")
    invalid_zones = plug.get("support_arm_invalid_zones", ())
    invalid_zones = tuple((float(a), float(b)) for a, b in invalid_zones)

    low, high = sorted((base_z, tip_z))
    rows = []
    for index in range(sample_count):
        z = low + (high - low) * index / (sample_count - 1)
        horn_r = float(horn_radius_profile(z))
        plug_r = phase_plug_power_profile(z, base_z, tip_z, base_radius, alpha)
        if horn_r <= plug_r:
            raise ValueError("Phase plug intersects the horn or has no positive radial clearance at Z=%.9g mm" % z)
        annular = annular_passage_area(horn_r, plug_r)
        in_invalid_zone = any(a <= z <= b for a, b in invalid_zones)
        if arm_dimensions_known:
            arm_area = count * arm_width * arm_height
            effective = annular - arm_area
            if effective <= 0.0:
                raise ValueError("Support-arm blockage consumes the passage area at Z=%.9g mm" % z)
            if in_invalid_zone:
                effective = None
            arm_status = "invalid_zone" if in_invalid_zone else "first_order_area_subtraction"
        else:
            arm_area = None
            effective = None
            arm_status = "dimensions_unresolved"
        rows.append({
            "axial_from_throat": z,
            "horn_inner_radius": horn_r,
            "phase_plug_outer_radius": plug_r,
            "radial_clearance": horn_r - plug_r,
            "annular_passage_area": annular,
            "support_arm_blockage_area": arm_area,
            "effective_passage_area": effective,
            "arm_model_status": arm_status,
        })
    return {
        "profile_model": "power_law_rPT_1_minus_u_alpha",
        "base_axial_from_throat": base_z,
        "tip_axial_from_throat": tip_z,
        "base_radius": base_radius,
        "alpha": alpha,
        "sample_count": sample_count,
        "horn_depth": depth,
        "arm_count": count,
        "arm_dimensions_status": "provisional_inputs" if arm_dimensions_known else "unresolved",
        "stations": tuple(rows),
        "evidence_boundary": (
            "The alpha power law is a candidate meridian, not an established FT17H shape. "
            "Axial registration is explicit relative to the throat. Horn radius uses the "
            "retained stock tractrix approximation. A_eff is calculated only when arm "
            "cross-section dimensions normal to the acoustic axis are supplied and is "
            "invalidated in declared arm/carrier intersection zones. Passage area is not "
            "a directivity or acoustic-phase prediction."
        ),
    }


def resolve_model(horn_parameters, diaphragm_parameters=None,
                  phase_plug_parameters=None, horn_profile=None,
                  horn_radius_profile=None):
    """Resolve current interfaces and derived geometry without selecting acoustics.

    horn_profile may be a callable (mouth_radius, local_radius) -> axial
    distance. The default is the retained stock tractrix approximation.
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

    registered_profile = None
    registration_keys = (
        "bullet_alpha", "bullet_base_axial_from_throat",
        "bullet_tip_axial_from_throat",
    )
    if all(key in phase_plug_parameters for key in registration_keys):
        registered_profile = registered_phase_plug_passage(
            horn_parameters, phase_plug_parameters,
            horn_radius_profile=horn_radius_profile,
        )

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
        "registered_phase_plug_passage": registered_profile,
        "evidence_boundary": (
            "Horn diameters retain the front_case builder's raster-derived provisional provenance. "
            "Dome chord and sagitta are illustrative generic placeholders, not FT17H data. "
            "Plug radius remains a generic scaffold value. Axisymmetric clear area excludes "
            "support-arm blockage and is not the actual three-channel passage area. "
            "No acoustic phase, impedance, directivity or performance validation is implied."
        ),
    }
