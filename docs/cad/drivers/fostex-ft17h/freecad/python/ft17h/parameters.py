"""Evidence-aware parameter records for parameterized FT17H component builders.

This module is FreeCAD-independent. Values are inputs to geometry, while status
and provenance describe how well each value is currently supported.
"""
from dataclasses import dataclass
from typing import Any, Optional, Tuple

PARAMETER_STATUSES = (
    "drawing_specified",
    "measured",
    "user_confirmed",
    "observed",
    "derived",
    "preliminary",
    "unknown",
)


@dataclass(frozen=True)
class ParameterSpec:
    parameter_id: str
    component_id: str
    value: Optional[Any]
    unit: str
    status: str
    provenance: str
    note: str = ""
    depends_on: Tuple[str, ...] = ()


def validate_parameter(parameter: ParameterSpec) -> None:
    """Validate evidence metadata without judging the physical value."""
    if not parameter.parameter_id.strip():
        raise ValueError("Parameter ID must not be empty")
    if not parameter.component_id.strip():
        raise ValueError("Parameter component ID must not be empty")
    if parameter.status not in PARAMETER_STATUSES:
        raise ValueError("Unknown parameter status: %s" % parameter.status)
    if not parameter.unit.strip():
        raise ValueError("Parameter unit must be explicit (use 'unitless' if needed)")
    if not parameter.provenance.strip():
        raise ValueError("Parameter provenance must be explicit")
    if parameter.status == "unknown" and parameter.value is not None:
        raise ValueError("Unknown parameters must use value=None")
    if parameter.status != "unknown" and parameter.value is None:
        raise ValueError("Known-status parameters require a value")


def validate_parameters(parameters, component_ids=None) -> None:
    """Validate unique parameter IDs, evidence metadata and component ownership."""
    ids = [item.parameter_id for item in parameters]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate FT17H parameter ID")
    for item in parameters:
        validate_parameter(item)
        if component_ids is not None and item.component_id not in component_ids:
            raise ValueError(
                "Unknown component %s for parameter %s" %
                (item.component_id, item.parameter_id)
            )
    known = set(ids)
    for item in parameters:
        missing = set(item.depends_on) - known
        if missing:
            raise ValueError(
                "Unknown dependencies for %s: %s" %
                (item.parameter_id, ", ".join(sorted(missing)))
            )
