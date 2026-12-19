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
    square_area,
    square_perimeter,
    ellipse_area,
    trapezoid_area,
    cube_volume,
    cube_surface,
    cone_volume,
    cone_surface,
    cuboid_volume,
    cuboid_surface,
    parallelogram_area,
    rhombus_area,
    regular_polygon_perimeter,
    regular_polygon_area,
    square_pyramid_volume,
    annulus_area,
    sector_area,
    arc_length,
    hemisphere_volume,
    hemisphere_surface,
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


def test_square_area_integer():
    assert square_area(4) == 16


def test_square_area_float():
    assert square_area(1.5) == pytest.approx(2.25)


def test_square_area_zero():
    assert square_area(0) == 0


def test_square_area_negative_raises():
    with pytest.raises(ValueError):
        square_area(-1)


def test_square_perimeter_integer():
    assert square_perimeter(4) == 16


def test_square_perimeter_float():
    assert square_perimeter(2.5) == pytest.approx(10.0)


def test_square_perimeter_zero():
    assert square_perimeter(0) == 0


def test_square_perimeter_negative_raises():
    with pytest.raises(ValueError):
        square_perimeter(-2)


def test_ellipse_area_basic():
    assert ellipse_area(3, 2) == pytest.approx(6 * math.pi)


def test_ellipse_area_equal_axes_is_circle():
    assert ellipse_area(2, 2) == pytest.approx(circle_area(2))


def test_ellipse_area_zero_axis():
    assert ellipse_area(5, 0) == 0


@pytest.mark.parametrize("a, b", [(-3, 2), (3, -2)])
def test_ellipse_area_negative_raises(a, b):
    with pytest.raises(ValueError):
        ellipse_area(a, b)


def test_trapezoid_area_basic():
    assert trapezoid_area(3, 5, 4) == pytest.approx(16)


def test_trapezoid_area_equal_bases_is_rectangle():
    assert trapezoid_area(4, 4, 3) == pytest.approx(rectangle_area(4, 3))


def test_trapezoid_area_zero_base_is_triangle():
    # Base 6, height 4: a triangle of area 12.
    assert trapezoid_area(6, 0, 4) == pytest.approx(12)


def test_trapezoid_area_zero_height():
    assert trapezoid_area(3, 5, 0) == 0


@pytest.mark.parametrize("b1, b2, h", [(-3, 5, 4), (3, -5, 4), (3, 5, -4)])
def test_trapezoid_area_negative_raises(b1, b2, h):
    with pytest.raises(ValueError):
        trapezoid_area(b1, b2, h)


def test_cube_volume_integer():
    assert cube_volume(3) == 27


def test_cube_volume_float():
    assert cube_volume(0.5) == pytest.approx(0.125)


def test_cube_volume_zero():
    assert cube_volume(0) == 0


def test_cube_volume_negative_raises():
    with pytest.raises(ValueError):
        cube_volume(-1)


def test_cube_surface_unit():
    assert cube_surface(1) == 6


def test_cube_surface_integer():
    assert cube_surface(3) == 54


def test_cube_surface_float():
    assert cube_surface(0.5) == pytest.approx(1.5)


def test_cube_surface_negative_raises():
    with pytest.raises(ValueError):
        cube_surface(-3)


def test_cone_volume_basic():
    assert cone_volume(3, 4) == pytest.approx(12 * math.pi)


def test_cone_volume_is_third_of_cylinder():
    assert cone_volume(2, 5) == pytest.approx(cylinder_volume(2, 5) / 3)


def test_cone_volume_zero_height():
    assert cone_volume(3, 0) == 0


@pytest.mark.parametrize("radius, height", [(-1, 2), (2, -1)])
def test_cone_volume_negative_raises(radius, height):
    with pytest.raises(ValueError):
        cone_volume(radius, height)


def test_cone_surface_3_4_5():
    # Slant height 5: pi * 3 * (3 + 5).
    assert cone_surface(3, 4) == pytest.approx(24 * math.pi)


def test_cone_surface_unit():
    assert cone_surface(1, 1) == pytest.approx(math.pi * (1 + math.sqrt(2)))


def test_cone_surface_zero_height_is_two_discs():
    assert cone_surface(2, 0) == pytest.approx(2 * circle_area(2))


def test_cone_surface_zero_radius():
    assert cone_surface(0, 5) == 0


@pytest.mark.parametrize("radius, height", [(-1, 2), (2, -1)])
def test_cone_surface_negative_raises(radius, height):
    with pytest.raises(ValueError):
        cone_surface(radius, height)


def test_cuboid_volume_integers():
    assert cuboid_volume(2, 3, 4) == 24


def test_cuboid_volume_equal_sides_is_cube():
    assert cuboid_volume(3, 3, 3) == cube_volume(3)


def test_cuboid_volume_floats():
    assert cuboid_volume(1.5, 2, 0.5) == pytest.approx(1.5)


def test_cuboid_volume_zero_dimension():
    assert cuboid_volume(2, 0, 4) == 0


@pytest.mark.parametrize("l, w, h", [(-2, 3, 4), (2, -3, 4), (2, 3, -4)])
def test_cuboid_volume_negative_raises(l, w, h):
    with pytest.raises(ValueError):
        cuboid_volume(l, w, h)


def test_cuboid_surface_integers():
    assert cuboid_surface(2, 3, 4) == 52


def test_cuboid_surface_equal_sides_is_cube():
    assert cuboid_surface(3, 3, 3) == cube_surface(3)


def test_cuboid_surface_floats():
    assert cuboid_surface(1, 0.5, 2) == pytest.approx(7)


def test_cuboid_surface_flat_box():
    # Zero height: just the top and bottom rectangles.
    assert cuboid_surface(2, 3, 0) == 12


@pytest.mark.parametrize("l, w, h", [(-2, 3, 4), (2, -3, 4), (2, 3, -4)])
def test_cuboid_surface_negative_raises(l, w, h):
    with pytest.raises(ValueError):
        cuboid_surface(l, w, h)


def test_parallelogram_area_integers():
    assert parallelogram_area(6, 4) == 24


def test_parallelogram_area_floats():
    assert parallelogram_area(2.5, 3) == pytest.approx(7.5)


def test_parallelogram_area_zero_height():
    assert parallelogram_area(5, 0) == 0


@pytest.mark.parametrize("base, height", [(-6, 4), (6, -4)])
def test_parallelogram_area_negative_raises(base, height):
    with pytest.raises(ValueError):
        parallelogram_area(base, height)


def test_rhombus_area_integers():
    assert rhombus_area(6, 8) == pytest.approx(24)


def test_rhombus_area_equal_diagonals_is_square():
    # A square with diagonal 2 has side sqrt(2), so area 2.
    assert rhombus_area(2, 2) == pytest.approx(square_area(math.sqrt(2)))


def test_rhombus_area_zero_diagonal():
    assert rhombus_area(5, 0) == 0


@pytest.mark.parametrize("d1, d2", [(-6, 8), (6, -8)])
def test_rhombus_area_negative_raises(d1, d2):
    with pytest.raises(ValueError):
        rhombus_area(d1, d2)


def test_regular_polygon_perimeter_hexagon():
    assert regular_polygon_perimeter(6, 2) == 12


def test_regular_polygon_perimeter_square_matches():
    assert regular_polygon_perimeter(4, 3) == square_perimeter(3)


def test_regular_polygon_perimeter_float_side():
    assert regular_polygon_perimeter(5, 1.5) == pytest.approx(7.5)


def test_regular_polygon_perimeter_negative_side_raises():
    with pytest.raises(ValueError):
        regular_polygon_perimeter(5, -1)


@pytest.mark.parametrize("sides", [-4, 0, 2, 4.5, True])
def test_regular_polygon_perimeter_invalid_sides_raises(sides):
    with pytest.raises(ValueError):
        regular_polygon_perimeter(sides, 1)


def test_regular_polygon_area_square_matches():
    assert regular_polygon_area(4, 3) == pytest.approx(square_area(3))


def test_regular_polygon_area_equilateral_triangle_matches():
    assert regular_polygon_area(3, 2) == pytest.approx(triangle_area(2, 2, 2))


def test_regular_polygon_area_hexagon():
    assert regular_polygon_area(6, 1) == pytest.approx(3 * math.sqrt(3) / 2)


def test_regular_polygon_area_many_sides_approaches_circle():
    # A 10,000-gon with circumference 2*pi is very close to the unit circle.
    n = 10_000
    assert regular_polygon_area(n, 2 * math.pi / n) == pytest.approx(math.pi, rel=1e-6)


def test_regular_polygon_area_negative_side_raises():
    with pytest.raises(ValueError):
        regular_polygon_area(6, -1)


@pytest.mark.parametrize("sides", [-4, 0, 2, 4.5, True])
def test_regular_polygon_area_invalid_sides_raises(sides):
    with pytest.raises(ValueError):
        regular_polygon_area(sides, 1)


def test_square_pyramid_volume_basic():
    assert square_pyramid_volume(3, 4) == pytest.approx(12)


def test_square_pyramid_volume_is_third_of_cuboid():
    assert square_pyramid_volume(2, 5) == pytest.approx(cuboid_volume(2, 2, 5) / 3)


def test_square_pyramid_volume_zero_height():
    assert square_pyramid_volume(3, 0) == 0


@pytest.mark.parametrize("base_side, height", [(-3, 4), (3, -4)])
def test_square_pyramid_volume_negative_raises(base_side, height):
    with pytest.raises(ValueError):
        square_pyramid_volume(base_side, height)


def test_annulus_area_basic():
    assert annulus_area(3, 2) == pytest.approx(5 * math.pi)


def test_annulus_area_zero_inner_is_circle():
    assert annulus_area(2, 0) == pytest.approx(circle_area(2))


def test_annulus_area_equal_radii_is_zero():
    assert annulus_area(4, 4) == 0


@pytest.mark.parametrize("outer, inner", [(-3, 2), (3, -2)])
def test_annulus_area_negative_raises(outer, inner):
    with pytest.raises(ValueError):
        annulus_area(outer, inner)


def test_annulus_area_inner_larger_than_outer_raises():
    with pytest.raises(ValueError):
        annulus_area(2, 3)


def test_sector_area_quarter_circle():
    assert sector_area(2, math.pi / 2) == pytest.approx(math.pi)


def test_sector_area_full_turn_is_circle():
    assert sector_area(3, 2 * math.pi) == pytest.approx(circle_area(3))


def test_sector_area_one_radian():
    assert sector_area(4, 1) == pytest.approx(8)


def test_sector_area_zero_angle():
    assert sector_area(5, 0) == 0


@pytest.mark.parametrize("radius, angle", [(-1, 1), (1, -1)])
def test_sector_area_negative_raises(radius, angle):
    with pytest.raises(ValueError):
        sector_area(radius, angle)


def test_sector_area_angle_over_full_turn_raises():
    with pytest.raises(ValueError):
        sector_area(1, 7)


def test_arc_length_half_circle():
    assert arc_length(2, math.pi) == pytest.approx(2 * math.pi)


def test_arc_length_full_turn_is_circumference():
    assert arc_length(3, 2 * math.pi) == pytest.approx(circle_circumference(3))


def test_arc_length_one_radian_equals_radius():
    assert arc_length(5, 1) == pytest.approx(5)


@pytest.mark.parametrize("radius, angle", [(-1, 1), (1, -1)])
def test_arc_length_negative_raises(radius, angle):
    with pytest.raises(ValueError):
        arc_length(radius, angle)


def test_arc_length_angle_over_full_turn_raises():
    with pytest.raises(ValueError):
        arc_length(1, 7)


def test_hemisphere_volume_unit_radius():
    assert hemisphere_volume(1) == pytest.approx(2 / 3 * math.pi)


def test_hemisphere_volume_is_half_sphere():
    assert hemisphere_volume(3) == pytest.approx(sphere_volume(3) / 2)


def test_hemisphere_volume_zero_radius():
    assert hemisphere_volume(0) == 0


def test_hemisphere_volume_negative_raises():
    with pytest.raises(ValueError):
        hemisphere_volume(-1)


def test_hemisphere_surface_unit_radius():
    assert hemisphere_surface(1) == pytest.approx(3 * math.pi)


def test_hemisphere_surface_is_half_sphere_plus_base():
    assert hemisphere_surface(2) == pytest.approx(sphere_surface(2) / 2 + circle_area(2))


def test_hemisphere_surface_zero_radius():
    assert hemisphere_surface(0) == 0


def test_hemisphere_surface_negative_raises():
    with pytest.raises(ValueError):
        hemisphere_surface(-2)
