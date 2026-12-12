"""Reusable, FreeCAD-independent architecture for the FT17H reconstruction.

FreeCAD-facing builders and adapters will be added in later extraction steps.
The modules describe component identity, parameter evidence, interfaces and
presentation transforms without importing FreeCAD.
"""

__all__ = [
    "component_registry",
    "parameters",
    "interfaces",
    "placements",
    "exploded_views",
]
