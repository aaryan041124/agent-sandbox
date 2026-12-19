# agent-sandbox

Throwaway practice repo for Autonomous Agent. Safe to break.

A tiny Python library with basic arithmetic and geometry formulas, plus a web
app for it: a FastAPI backend in `api/` and a React frontend in `web/`. The
library itself is Python 3 with no dependencies besides pytest for the tests.

## Layout

```
calc/
  __init__.py   # exports the arithmetic functions
  core.py       # add, subtract, multiply, divide
  geometry.py   # area, perimeter, volume and surface formulas
api/
  app.py        # FastAPI app: lists and runs the calc functions
  registry.py   # which functions are exposed, grouped by shape
web/            # React (Vite) frontend
tests/
  test_core.py
  test_geometry.py
  test_api.py   # skipped if FastAPI isn't installed
```

## Arithmetic

`calc/core.py` has four functions, importable straight from `calc`:

| Function | Returns |
| --- | --- |
| `add(a, b)` | `a + b` |
| `subtract(a, b)` | `a - b` |
| `multiply(a, b)` | `a * b` |
| `divide(a, b)` | `a / b` (raises `ZeroDivisionError` when `b` is 0) |

```python
from calc import add, divide

add(2, 3)     # 5
divide(7, 2)  # 3.5
```

## Geometry

`calc/geometry.py` has formulas for common shapes. Import them from
`calc.geometry` (they aren't re-exported from `calc`):

| Shape | Functions |
| --- | --- |
| Circle | `circle_area(radius)`, `circle_circumference(radius)` |
| Circle parts | `sector_area(radius, angle)`, `arc_length(radius, angle)` (angle in radians), `annulus_area(outer_radius, inner_radius)` |
| Square | `square_area(side)`, `square_perimeter(side)` |
| Rectangle | `rectangle_area(width, height)`, `rectangle_perimeter(width, height)` |
| Triangle | `triangle_area(a, b, c)` (Heron's formula), `triangle_perimeter(a, b, c)` |
| Trapezoid | `trapezoid_area(base1, base2, height)` |
| Parallelogram | `parallelogram_area(base, height)` |
| Rhombus | `rhombus_area(diagonal1, diagonal2)` |
| Regular polygon | `regular_polygon_area(sides, side_length)`, `regular_polygon_perimeter(sides, side_length)` |
| Ellipse | `ellipse_area(semi_major, semi_minor)` |
| Cube | `cube_volume(side)`, `cube_surface(side)` |
| Cuboid (box) | `cuboid_volume(length, width, height)`, `cuboid_surface(length, width, height)` |
| Sphere | `sphere_volume(radius)`, `sphere_surface(radius)` |
| Hemisphere | `hemisphere_volume(radius)`, `hemisphere_surface(radius)` (total, including the flat base) |
| Cylinder | `cylinder_volume(radius, height)`, `cylinder_surface(radius, height)` (total, including both ends) |
| Cone | `cone_volume(radius, height)`, `cone_surface(radius, height)` (total, including the base) |
| Square pyramid | `square_pyramid_volume(base_side, height)` |

```python
from calc.geometry import circle_area, triangle_area

circle_area(2)          # 12.566...
triangle_area(3, 4, 5)  # 6.0
```

Every geometry function raises `ValueError` for negative inputs. The triangle
functions also raise `ValueError` when the sides violate the triangle
inequality (for example 1, 2, 10). A flat triangle such as 1, 2, 3 is allowed
and has area 0. The regular polygon functions raise `ValueError` unless `sides`
is an integer of at least 3. `sector_area` and `arc_length` take the angle in
radians and raise `ValueError` above a full turn (2π). `annulus_area` raises
`ValueError` if the inner radius is larger than the outer one.

## Web app

The React app lets you pick a shape and function, fill in its inputs and see
the result, which the Python backend computes. Invalid input (a negative
radius, an impossible triangle) shows the library's error message.

Start the backend, from the repo root:

```bash
pip install -r api/requirements.txt
python -m uvicorn api.app:app --reload --port 8000
```

Then the frontend, in another terminal (needs Node 22.22.3+, 24.15+ or 26+):

```bash
cd web
npm install
npm start
```

Open http://localhost:4200. The dev server forwards `/api` requests to the
backend on port 8000 (see `web/vite.config.ts`).

### API

| Method | Path | Does |
| --- | --- | --- |
| `GET` | `/api/functions` | Lists every function with its group, description and parameters |
| `POST` | `/api/functions/{name}` | Runs a function. Body: `{"args": {"radius": 2}}`. Returns `{"function": ..., "result": ...}` |

Errors come back as `{"detail": "..."}`: 404 for an unknown function, 422 for
missing, extra or non-numeric arguments, and 400 when the library rejects the
input (for example `radius must be non-negative, got -1`). Interactive docs are
at http://localhost:8000/docs while the backend is running.

## Run the tests

From the repo root:

```bash
pip install pytest
python -m pytest -q
```

Use `python -m pytest` rather than bare `pytest`: it puts the repo root on the
import path, so the tests can import `calc`. The API tests in `tests/test_api.py`
run only when the backend dependencies are installed
(`pip install -r api/requirements.txt`); otherwise they're skipped.

Frontend tests:

```bash
cd web
npm test   # runs once, no watch mode
```
