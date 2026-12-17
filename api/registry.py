"""The functions the API exposes, grouped by shape, with their parameters."""

import inspect
from dataclasses import dataclass
from typing import Callable

from calc import core, geometry


@dataclass(frozen=True)
class Param:
    name: str
    type: str  # "int" or "float"


@dataclass(frozen=True)
class Entry:
    name: str
    group: str
    func: Callable[..., float]
    params: tuple[Param, ...]
    description: str


# (group, module, function names) in the order the UI shows them.
_GROUPS: list[tuple[str, object, list[str]]] = [
    ("Arithmetic", core, ["add", "subtract", "multiply", "divide"]),
    ("Circle", geometry, ["circle_area", "circle_circumference"]),
    ("Circle parts", geometry, ["sector_area", "arc_length", "annulus_area"]),
    ("Ellipse", geometry, ["ellipse_area"]),
    ("Square", geometry, ["square_area", "square_perimeter"]),
    ("Rectangle", geometry, ["rectangle_area", "rectangle_perimeter"]),
    ("Triangle", geometry, ["triangle_area", "triangle_perimeter"]),
    ("Trapezoid", geometry, ["trapezoid_area"]),
    ("Parallelogram", geometry, ["parallelogram_area"]),
    ("Rhombus", geometry, ["rhombus_area"]),
    ("Regular polygon", geometry, ["regular_polygon_area", "regular_polygon_perimeter"]),
    ("Cube", geometry, ["cube_volume", "cube_surface"]),
    ("Cuboid", geometry, ["cuboid_volume", "cuboid_surface"]),
    ("Sphere", geometry, ["sphere_volume", "sphere_surface"]),
    ("Hemisphere", geometry, ["hemisphere_volume", "hemisphere_surface"]),
    ("Cylinder", geometry, ["cylinder_volume", "cylinder_surface"]),
    ("Cone", geometry, ["cone_volume", "cone_surface"]),
    ("Square pyramid", geometry, ["square_pyramid_volume"]),
]


def _params(func: Callable[..., float]) -> tuple[Param, ...]:
    return tuple(
        Param(name, "int" if p.annotation is int else "float")
        for name, p in inspect.signature(func).parameters.items()
    )


def _description(func: Callable[..., float]) -> str:
    doc = inspect.getdoc(func)
    if doc:
        return doc.splitlines()[0]
    # The arithmetic functions have no docstrings.
    return func.__name__.capitalize() + " two numbers."


def _build() -> dict[str, Entry]:
    entries: dict[str, Entry] = {}
    for group, module, names in _GROUPS:
        for name in names:
            func = getattr(module, name)
            entries[name] = Entry(name, group, func, _params(func), _description(func))
    return entries


FUNCTIONS: dict[str, Entry] = _build()
