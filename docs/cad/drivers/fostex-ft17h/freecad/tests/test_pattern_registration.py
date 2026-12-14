"""Tests for image-space circular-pattern registration."""
import math
import pytest

from ft17h.evidence.pattern_registration import fit_circular_pattern


def asymmetric_pattern(radius=1.0, phase=0.0):
    base = ((1.0, 0.0), (-0.3, 0.8), (-0.6, -0.4))
    angle = math.radians(phase)
    cosine, sine = math.cos(angle), math.sin(angle)
    return tuple((radius * (cosine*x - sine*y),
                  radius * (sine*x + cosine*y)) for x, y in base)



def triangle():
    """Return a centred three-point reference pattern for validation cases."""
    return ((1.0, 0.0), (-0.5, math.sqrt(3.0) / 2.0),
            (-0.5, -math.sqrt(3.0) / 2.0))

def test_recovers_rotation_and_scale_without_physical_units():
    result = fit_circular_pattern(asymmetric_pattern(), asymmetric_pattern(37.0, 43.0))
    assert result["best_fit"]["normalized_rms_residual"] < 1e-9
    assert abs(result["best_fit"]["rotation_degrees"] + 43.0) < 1e-7
    assert result["physical_scale_available"] is False
    assert result["reflection_considered"] is False


def test_pattern_shape_mismatch_has_nonzero_residual():
    observed = ((1.0, 0.0), (-0.2, 0.8), (-0.7, -0.4))
    result = fit_circular_pattern(triangle(), observed)
    assert result["best_fit"]["normalized_rms_residual"] > 0.01


def test_requires_three_points_and_equal_feature_counts():
    with pytest.raises(ValueError):
        fit_circular_pattern(((1, 0), (0, 1)), ((1, 0), (0, 1)))
    with pytest.raises(ValueError):
        fit_circular_pattern(triangle(), ((1, 0), (0, 1), (-1, 0), (0, -1)))


def test_rejects_non_finite_coordinates():
    with pytest.raises(ValueError):
        fit_circular_pattern(((1, 0), (0, 1), (float("nan"), 0)),
                             triangle())
