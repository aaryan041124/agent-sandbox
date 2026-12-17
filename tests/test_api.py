import inspect
import math

import pytest

pytest.importorskip("fastapi")  # API deps are optional; see api/requirements.txt

from fastapi.testclient import TestClient  # noqa: E402

from api.app import app  # noqa: E402
from api.registry import FUNCTIONS  # noqa: E402
from calc import geometry  # noqa: E402

client = TestClient(app)


def calc(name, **args):
    return client.post(f"/api/functions/{name}", json={"args": args})


def test_registry_covers_every_public_geometry_function():
    public = {
        name
        for name, func in inspect.getmembers(geometry, inspect.isfunction)
        if not name.startswith("_") and func.__module__ == geometry.__name__
    }
    assert public <= set(FUNCTIONS)


def test_list_functions_shape():
    response = client.get("/api/functions")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == len(FUNCTIONS)
    by_name = {item["name"]: item for item in data}
    assert by_name["circle_area"] == {
        "name": "circle_area",
        "group": "Circle",
        "description": "Return the area of a circle: pi * r**2.",
        "params": [{"name": "radius", "type": "float"}],
    }
    assert by_name["regular_polygon_area"]["params"][0] == {"name": "sides", "type": "int"}
    assert by_name["add"]["group"] == "Arithmetic"


def test_calculate_geometry():
    response = calc("triangle_area", a=3, b=4, c=5)
    assert response.status_code == 200
    assert response.json() == {"function": "triangle_area", "result": pytest.approx(6)}


def test_calculate_circle_area():
    assert calc("circle_area", radius=2).json()["result"] == pytest.approx(4 * math.pi)


def test_calculate_arithmetic():
    assert calc("divide", a=7, b=2).json()["result"] == 3.5


def test_integer_param_accepts_whole_float():
    response = calc("regular_polygon_perimeter", sides=6.0, side_length=2)
    assert response.status_code == 200
    assert response.json()["result"] == 12


def test_negative_input_returns_400_with_library_message():
    response = calc("circle_area", radius=-1)
    assert response.status_code == 400
    assert response.json()["detail"] == "radius must be non-negative, got -1"


def test_impossible_triangle_returns_400():
    response = calc("triangle_area", a=1, b=2, c=10)
    assert response.status_code == 400
    assert "triangle inequality" in response.json()["detail"]


def test_divide_by_zero_returns_400():
    response = calc("divide", a=1, b=0)
    assert response.status_code == 400
    assert response.json()["detail"] == "Cannot divide by zero"


def test_overflowing_result_returns_400():
    response = calc("cube_volume", side=1e200)
    assert response.status_code == 400
    assert response.json()["detail"] == "Result is too large to compute"


def test_unknown_function_returns_404():
    assert calc("hexagon_magic", x=1).status_code == 404


def test_missing_argument_returns_422():
    response = calc("rectangle_area", width=2)
    assert response.status_code == 422
    assert "missing: height" in response.json()["detail"]


def test_unexpected_argument_returns_422():
    response = calc("circle_area", radius=1, diameter=2)
    assert response.status_code == 422
    assert "unexpected: diameter" in response.json()["detail"]


@pytest.mark.parametrize("value", ["3", None, True, [1]])
def test_non_number_argument_returns_422(value):
    response = calc("circle_area", radius=value)
    assert response.status_code == 422


def test_fractional_integer_param_returns_422():
    response = calc("regular_polygon_area", sides=4.5, side_length=1)
    assert response.status_code == 422
    assert response.json()["detail"] == "sides must be a whole number"
