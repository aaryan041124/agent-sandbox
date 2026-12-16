# agent-sandbox

Throwaway practice repo for Autonomous Agent. Safe to break.

A tiny Python calculator library.

## Geometry

`calc/geometry.py` has formulas for common shapes:

| Shape | Functions |
| --- | --- |
| Circle | `circle_area(radius)`, `circle_circumference(radius)` |
| Rectangle | `rectangle_area(width, height)`, `rectangle_perimeter(width, height)` |
| Triangle | `triangle_area(a, b, c)` (Heron's formula), `triangle_perimeter(a, b, c)` |
| Sphere | `sphere_volume(radius)`, `sphere_surface(radius)` |
| Cylinder | `cylinder_volume(radius, height)`, `cylinder_surface(radius, height)` (total, including both ends) |

```python
from calc.geometry import circle_area, triangle_area

circle_area(2)          # 12.566...
triangle_area(3, 4, 5)  # 6.0
```

Every function raises `ValueError` for negative inputs. The triangle functions
also raise `ValueError` when the sides violate the triangle inequality.

## Run the tests
```bash
pip install pytest
pytest -q
```
