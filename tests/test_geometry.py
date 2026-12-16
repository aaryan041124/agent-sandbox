import math

import pytest

from calc.geometry import (
    circle_area,
    circle_circumference,
    rectangle_area,
    rectangle_perimeter,
    triangle_area,
    triangle_perimeter,
    sphere_volume,
    sphere_surface,
    cylinder_volume,
    cylinder_surface,
)


def test_circle_area_unit_radius():
    assert circle_area(1) == pytest.approx(math.pi)


def test_circle_area_radius_two():
    assert circle_area(2) == pytest.approx(4 * math.pi)


def test_circle_area_zero_radius():
    assert circle_area(0) == 0


def test_circle_area_negative_radius_raises():
    with pytest.raises(ValueError):
        circle_area(-1)


def test_circle_circumference_unit_radius():
    assert circle_circumference(1) == pytest.approx(2 * math.pi)


def test_circle_circumference_fractional_radius():
    assert circle_circumference(0.5) == pytest.approx(math.pi)


def test_circle_circumference_zero_radius():
    assert circle_circumference(0) == 0


def test_circle_circumference_negative_radius_raises():
    with pytest.raises(ValueError):
        circle_circumference(-3)


def test_rectangle_area_integers():
    assert rectangle_area(3, 4) == 12


def test_rectangle_area_square():
    assert rectangle_area(5, 5) == 25


def test_rectangle_area_floats():
    assert rectangle_area(2.5, 4) == pytest.approx(10.0)


def test_rectangle_area_zero_side():
    assert rectangle_area(0, 7) == 0


@pytest.mark.parametrize("width, height", [(-1, 2), (2, -1)])
def test_rectangle_area_negative_raises(width, height):
    with pytest.raises(ValueError):
        rectangle_area(width, height)


def test_rectangle_perimeter_integers():
    assert rectangle_perimeter(3, 4) == 14


def test_rectangle_perimeter_square():
    assert rectangle_perimeter(5, 5) == 20


def test_rectangle_perimeter_floats():
    assert rectangle_perimeter(1.5, 2.25) == pytest.approx(7.5)


def test_rectangle_perimeter_zero_sides():
    assert rectangle_perimeter(0, 0) == 0


@pytest.mark.parametrize("width, height", [(-1, 2), (2, -1)])
def test_rectangle_perimeter_negative_raises(width, height):
    with pytest.raises(ValueError):
        rectangle_perimeter(width, height)


def test_triangle_area_right_triangle():
    assert triangle_area(3, 4, 5) == pytest.approx(6)


def test_triangle_area_equilateral():
    assert triangle_area(2, 2, 2) == pytest.approx(math.sqrt(3))


def test_triangle_area_isosceles():
    # Base 6, legs 5: height 4, area 12.
    assert triangle_area(5, 5, 6) == pytest.approx(12)


def test_triangle_area_degenerate_is_zero():
    assert triangle_area(1, 2, 3) == pytest.approx(0)


@pytest.mark.parametrize("a, b, c", [(-3, 4, 5), (3, -4, 5), (3, 4, -5)])
def test_triangle_area_negative_raises(a, b, c):
    with pytest.raises(ValueError):
        triangle_area(a, b, c)


def test_triangle_area_impossible_triangle_raises():
    with pytest.raises(ValueError):
        triangle_area(1, 2, 10)


def test_triangle_perimeter_right_triangle():
    assert triangle_perimeter(3, 4, 5) == 12


def test_triangle_perimeter_equilateral():
    assert triangle_perimeter(2, 2, 2) == 6


def test_triangle_perimeter_floats():
    assert triangle_perimeter(1.5, 2.5, 3.5) == pytest.approx(7.5)


@pytest.mark.parametrize("a, b, c", [(-3, 4, 5), (3, -4, 5), (3, 4, -5)])
def test_triangle_perimeter_negative_raises(a, b, c):
    with pytest.raises(ValueError):
        triangle_perimeter(a, b, c)


def test_triangle_perimeter_impossible_triangle_raises():
    with pytest.raises(ValueError):
        triangle_perimeter(1, 1, 5)


def test_sphere_volume_unit_radius():
    assert sphere_volume(1) == pytest.approx(4 / 3 * math.pi)


def test_sphere_volume_radius_three():
    assert sphere_volume(3) == pytest.approx(36 * math.pi)


def test_sphere_volume_zero_radius():
    assert sphere_volume(0) == 0


def test_sphere_volume_negative_radius_raises():
    with pytest.raises(ValueError):
        sphere_volume(-1)


def test_sphere_surface_unit_radius():
    assert sphere_surface(1) == pytest.approx(4 * math.pi)


def test_sphere_surface_radius_half():
    assert sphere_surface(0.5) == pytest.approx(math.pi)


def test_sphere_surface_zero_radius():
    assert sphere_surface(0) == 0


def test_sphere_surface_negative_radius_raises():
    with pytest.raises(ValueError):
        sphere_surface(-2)


def test_cylinder_volume_unit():
    assert cylinder_volume(1, 1) == pytest.approx(math.pi)


def test_cylinder_volume_radius_two_height_five():
    assert cylinder_volume(2, 5) == pytest.approx(20 * math.pi)


def test_cylinder_volume_zero_height():
    assert cylinder_volume(3, 0) == 0


@pytest.mark.parametrize("radius, height", [(-1, 2), (2, -1)])
def test_cylinder_volume_negative_raises(radius, height):
    with pytest.raises(ValueError):
        cylinder_volume(radius, height)


def test_cylinder_surface_unit():
    assert cylinder_surface(1, 1) == pytest.approx(4 * math.pi)


def test_cylinder_surface_radius_two_height_three():
    assert cylinder_surface(2, 3) == pytest.approx(20 * math.pi)


def test_cylinder_surface_zero_height_is_two_discs():
    assert cylinder_surface(1, 0) == pytest.approx(2 * math.pi)


@pytest.mark.parametrize("radius, height", [(-1, 2), (2, -1)])
def test_cylinder_surface_negative_raises(radius, height):
    with pytest.raises(ValueError):
        cylinder_surface(radius, height)
