"""Coupled voice-coil / magnetic-gap fit contract.

FreeCAD-independent interface calculations. The two builders own their
respective geometry; this module evaluates the shared radial/axial fit.
All defaults are preliminary construction seeds, not measured dimensions.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class VoiceCoilGapFit:
    pole_piece_od: float
    former_id: float
    former_od: float
    winding_od: float
    gap_outer_id: float
    winding_axial_start: float
    winding_axial_end: float
    gap_axial_start: float
    gap_axial_end: float

    @property
    def inner_clearance(self):
        return (self.former_id - self.pole_piece_od) / 2.0

    @property
    def outer_clearance(self):
        return (self.gap_outer_id - self.winding_od) / 2.0

    @property
    def winding_axial_overlap(self):
        return max(0.0, min(self.winding_axial_end, self.gap_axial_end)
                   - max(self.winding_axial_start, self.gap_axial_start))

    def validate(self, minimum_clearance=0.0):
        if min(self.pole_piece_od, self.former_id, self.former_od,
               self.winding_od, self.gap_outer_id) <= 0:
            raise ValueError("Voice-coil and gap diameters must be positive")
        if not (self.pole_piece_od < self.former_id < self.former_od
                < self.winding_od < self.gap_outer_id):
            raise ValueError("Radial envelopes must nest pole -> former -> winding -> outer gap")
        if self.inner_clearance < minimum_clearance:
            raise ValueError("Insufficient inner radial clearance")
        if self.outer_clearance < minimum_clearance:
            raise ValueError("Insufficient outer radial clearance")
        if self.winding_axial_end <= self.winding_axial_start:
            raise ValueError("Winding axial envelope is inverted")
        if self.gap_axial_end <= self.gap_axial_start:
            raise ValueError("Gap axial envelope is inverted")
        if self.winding_axial_overlap <= 0:
            raise ValueError("Winding does not overlap the magnetic gap axially")
        return True


DEFAULT_FIT = VoiceCoilGapFit(
    pole_piece_od=15.0,
    former_id=15.4,
    former_od=15.8,
    winding_od=16.6,
    gap_outer_id=17.2,
    winding_axial_start=0.0,
    winding_axial_end=2.5,
    gap_axial_start=-1.0,
    gap_axial_end=3.5,
)


def fit_report(fit=DEFAULT_FIT):
    """Return explicit preliminary radial and axial fit values in mm."""
    fit.validate()
    return {
        "inner_radial_clearance": fit.inner_clearance,
        "outer_radial_clearance": fit.outer_clearance,
        "winding_axial_overlap": fit.winding_axial_overlap,
    }
