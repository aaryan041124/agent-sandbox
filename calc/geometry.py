"""Area, perimeter, volume and surface formulas for common shapes.

All functions take lengths as non-negative numbers and raise ``ValueError``
for negative inputs.
"""

import math


def _check_non_negative(**values: float) -> None:
    for name, value in values.items():
        if value < 0:
            raise ValueError(f"{name} must be non-negative, got {value}")


def circle_area(radius: float) -> float:
    """Return the area of a circle: pi * r**2.

    Raises ValueError if ``radius`` is negative.
    """
    _check_non_negative(radius=radius)
    return math.pi * radius**2


def circle_circumference(radius: float) -> float:
    """Return the circumference of a circle: 2 * pi * r.

    Raises ValueError if ``radius`` is negative.
    """
    _check_non_negative(radius=radius)
    return 2 * math.pi * radius


def rectangle_area(width: float, height: float) -> float:
    """Return the area of a rectangle: width * height.

    Raises ValueError if ``width`` or ``height`` is negative.
    """
    _check_non_negative(width=width, height=height)
    return width * height


def rectangle_perimeter(width: float, height: float) -> float:
    """Return the perimeter of a rectangle: 2 * (width + height).

    Raises ValueError if ``width`` or ``height`` is negative.
    """
    _check_non_negative(width=width, height=height)
    return 2 * (width + height)


def _check_triangle(a: float, b: float, c: float) -> None:
    _check_non_negative(a=a, b=b, c=c)
    if a + b < c or a + c < b or b + c < a:
        raise ValueError(f"sides {a}, {b}, {c} violate the triangle inequality")


def triangle_area(a: float, b: float, c: float) -> float:
    """Return the area of a triangle with side lengths a, b, c (Heron's formula).

    With semi-perimeter s = (a + b + c) / 2, the area is
    sqrt(s * (s - a) * (s - b) * (s - c)). Degenerate (flat) triangles have
    area 0.

    Raises ValueError if any side is negative or the sides violate the
    triangle inequality.
    """
    _check_triangle(a, b, c)
    s = (a + b + c) / 2
    # Clamp tiny negative products caused by floating-point rounding.
    return math.sqrt(max(0.0, s * (s - a) * (s - b) * (s - c)))


def triangle_perimeter(a: float, b: float, c: float) -> float:
    """Return the perimeter of a triangle with side lengths a, b, c: a + b + c.

    Raises ValueError if any side is negative or the sides violate the
    triangle inequality.
    """
    _check_triangle(a, b, c)
    return a + b + c


def sphere_volume(radius: float) -> float:
    """Return the volume of a sphere: 4/3 * pi * r**3.

    Raises ValueError if ``radius`` is negative.
    """
    _check_non_negative(radius=radius)
    return 4 / 3 * math.pi * radius**3


def sphere_surface(radius: float) -> float:
    """Return the surface area of a sphere: 4 * pi * r**2.

    Raises ValueError if ``radius`` is negative.
    """
    _check_non_negative(radius=radius)
    return 4 * math.pi * radius**2


def cylinder_volume(radius: float, height: float) -> float:
    """Return the volume of a right circular cylinder: pi * r**2 * h.

    Raises ValueError if ``radius`` or ``height`` is negative.
    """
    _check_non_negative(radius=radius, height=height)
    return math.pi * radius**2 * height


def cylinder_surface(radius: float, height: float) -> float:
    """Return the total surface area of a closed right circular cylinder.

    Includes both circular ends: 2 * pi * r * (r + h).

    Raises ValueError if ``radius`` or ``height`` is negative.
    """
    _check_non_negative(radius=radius, height=height)
    return 2 * math.pi * radius * (radius + height)


def square_area(side: float) -> float:
    """Return the area of a square: side**2.

    Raises ValueError if ``side`` is negative.
    """
    _check_non_negative(side=side)
    return side**2


def square_perimeter(side: float) -> float:
    """Return the perimeter of a square: 4 * side.

    Raises ValueError if ``side`` is negative.
    """
    _check_non_negative(side=side)
    return 4 * side


def ellipse_area(semi_major: float, semi_minor: float) -> float:
    """Return the area of an ellipse: pi * a * b, where a and b are the semi-axes.

    Raises ValueError if either semi-axis is negative.
    """
    _check_non_negative(semi_major=semi_major, semi_minor=semi_minor)
    return math.pi * semi_major * semi_minor


def trapezoid_area(base1: float, base2: float, height: float) -> float:
    """Return the area of a trapezoid: (base1 + base2) / 2 * height.

    ``base1`` and ``base2`` are the two parallel sides; ``height`` is the
    perpendicular distance between them.

    Raises ValueError if any argument is negative.
    """
    _check_non_negative(base1=base1, base2=base2, height=height)
    return (base1 + base2) / 2 * height


def cube_volume(side: float) -> float:
    """Return the volume of a cube: side**3.

    Raises ValueError if ``side`` is negative.
    """
    _check_non_negative(side=side)
    return side**3


def cube_surface(side: float) -> float:
    """Return the surface area of a cube: 6 * side**2.

    Raises ValueError if ``side`` is negative.
    """
    _check_non_negative(side=side)
    return 6 * side**2


def cone_volume(radius: float, height: float) -> float:
    """Return the volume of a right circular cone: pi * r**2 * h / 3.

    Raises ValueError if ``radius`` or ``height`` is negative.
    """
    _check_non_negative(radius=radius, height=height)
    return math.pi * radius**2 * height / 3


def cone_surface(radius: float, height: float) -> float:
    """Return the total surface area of a right circular cone, including the base.

    With slant height l = sqrt(r**2 + h**2), the area is pi * r * (r + l).

    Raises ValueError if ``radius`` or ``height`` is negative.
    """
    _check_non_negative(radius=radius, height=height)
    slant = math.hypot(radius, height)
    return math.pi * radius * (radius + slant)


def cuboid_volume(length: float, width: float, height: float) -> float:
    """Return the volume of a cuboid (rectangular box): length * width * height.

    Raises ValueError if any dimension is negative.
    """
    _check_non_negative(length=length, width=width, height=height)
    return length * width * height


def cuboid_surface(length: float, width: float, height: float) -> float:
    """Return the surface area of a cuboid: 2 * (l*w + l*h + w*h).

    Raises ValueError if any dimension is negative.
    """
    _check_non_negative(length=length, width=width, height=height)
    return 2 * (length * width + length * height + width * height)
