"""Tests for the FreeCAD-independent FT17H assembly architecture.

Run with the Python interpreter bundled with FreeCAD 1.1.3:
    python test_assembly_architecture.py
"""

import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.component_registry import COMPONENTS, validate_registry
from ft17h.interfaces import INTERFACES, validate_interfaces
from ft17h.exploded_views import (
    ExplodedStep,
    ExplodedView,
    component_explosion_offsets,
    validate_exploded_view,
)


class AssemblyArchitectureTests(unittest.TestCase):
    def test_component_registry_is_consistent(self):
        validate_registry()
        component_ids = {item.component_id for item in COMPONENTS}
        self.assertIn("motor_front", component_ids)
        self.assertIn("phase_plug_bullet", component_ids)
        self.assertIn("terminal_board", component_ids)

    def test_interfaces_reference_known_components(self):
        validate_interfaces(INTERFACES, {item.component_id for item in COMPONENTS})

    def test_exploded_view_accumulates_presentation_steps(self):
        view = ExplodedView(
            "test",
            "Test exploded view",
            (
                ExplodedStep("group", ("phase_plug_bullet", "phase_plug_supports"),
                             (0.0, 0.0, 5.0)),
                ExplodedStep("bullet_detail", ("phase_plug_bullet",),
                             (1.0, 0.0, 0.0)),
            ),
            "test",
        )
        validate_exploded_view(view)
        offsets = component_explosion_offsets(view)
        self.assertEqual(offsets["phase_plug_bullet"], (1.0, 0.0, 5.0))
        self.assertEqual(offsets["phase_plug_supports"], (0.0, 0.0, 5.0))

    def test_exploded_view_rejects_unknown_component(self):
        view = ExplodedView(
            "invalid",
            "Invalid test",
            (ExplodedStep("bad", ("not_a_component",), (0.0, 0.0, 1.0)),),
            "test",
        )
        with self.assertRaises(ValueError):
            validate_exploded_view(view)


if __name__ == "__main__":
    unittest.main()
