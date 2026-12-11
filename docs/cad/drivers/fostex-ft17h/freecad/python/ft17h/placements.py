"""Pure coordinate helpers for assembled and presentation transforms.

Translations are expressed in millimetres in the assembly coordinate frame.
This module does not import FreeCAD and does not assign physical placements.
"""

from typing import Iterable, Tuple

Vector3 = Tuple[float, float, float]


def add_vectors(a: Vector3, b: Vector3) -> Vector3:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sum_translations(translations: Iterable[Vector3]) -> Vector3:
    result = (0.0, 0.0, 0.0)
    for translation in translations:
        result = add_vectors(result, translation)
    return result


def presentation_translation(assembled_translation: Vector3,
                             explosion_translation: Vector3) -> Vector3:
    """Return display translation without mutating the assembled placement."""
    return add_vectors(assembled_translation, explosion_translation)
