"""Image-space registration for unordered circular feature patterns.

This module compares topology and angular correspondence only. Coordinates are
image-plane units (normally pixels); the fitted scale is not a millimetre
calibration and must never be used as a physical dimension.
"""
import itertools
import math


def _points(values, label):
    result = tuple((float(p[0]), float(p[1])) for p in values)
    if len(result) < 3:
        raise ValueError("%s requires at least three points" % label)
    if any(not (math.isfinite(x) and math.isfinite(y)) for x, y in result):
        raise ValueError("%s contains non-finite coordinates" % label)
    return result


def _rms_radius(points):
    return math.sqrt(sum(x*x + y*y for x, y in points) / len(points))


def fit_circular_pattern(reference_points, observed_points):
    """Fit rotation + uniform scale for unordered, centre-relative 2D points.

    Both point sets must already be expressed relative to their independently
    established pattern centres. The function enumerates correspondence
    permutations, rejects reflection, and reports normalized residuals.
    It does not estimate a physical scale or prove mechanical identity.
    """
    reference = _points(reference_points, "reference_points")
    observed = _points(observed_points, "observed_points")
    if len(reference) != len(observed):
        raise ValueError("Point patterns must have equal feature counts")
    if len(reference) > 8:
        raise ValueError("Unordered matching is limited to eight points")

    ref_radius = _rms_radius(reference)
    obs_radius = _rms_radius(observed)
    if ref_radius <= 1e-12 or obs_radius <= 1e-12:
        raise ValueError("Pattern radius must be non-zero")

    ref = tuple((x/ref_radius, y/ref_radius) for x, y in reference)
    obs = tuple((x/obs_radius, y/obs_radius) for x, y in observed)
    candidates = []

    for permutation in itertools.permutations(range(len(obs))):
        pairs = tuple(obs[index] for index in permutation)
        dot = sum(rx*ox + ry*oy for (rx, ry), (ox, oy) in zip(ref, pairs))
        cross = sum(rx*oy - ry*ox for (rx, ry), (ox, oy) in zip(ref, pairs))
        angle = math.atan2(cross, dot)
        cosine, sine = math.cos(angle), math.sin(angle)
        residuals = []
        for (rx, ry), (ox, oy) in zip(ref, pairs):
            tx = cosine*ox - sine*oy
            ty = sine*ox + cosine*oy
            residuals.append((rx-tx)**2 + (ry-ty)**2)
        rms = math.sqrt(sum(residuals) / len(residuals))
        candidates.append({
            "permutation": permutation,
            "rotation_degrees": math.degrees(angle),
            "normalized_rms_residual": rms,
            "observed_to_reference_scale": ref_radius / obs_radius,
        })

    candidates.sort(key=lambda item: item["normalized_rms_residual"])
    best = candidates[0]
    tolerance = max(1e-9, best["normalized_rms_residual"] + 1e-7)
    equivalent = [item for item in candidates
                  if item["normalized_rms_residual"] <= tolerance]
    return {
        "best_fit": best,
        "equivalent_correspondences": equivalent,
        "correspondence_ambiguous": len(equivalent) > 1,
        "candidate_count": len(candidates),
        "reflection_considered": False,
        "physical_scale_available": False,
        "interpretation": (
            "Image-plane similarity fit only; requires independently "
            "established centres and manually identified feature coordinates."
        ),
    }
