"""FastAPI app exposing the calc functions.

Run with:  uvicorn api.app:app --reload   (from the repo root)
"""

import math
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .registry import FUNCTIONS, Entry

app = FastAPI(title="calc API")


class ParamOut(BaseModel):
    name: str
    type: str


class FunctionOut(BaseModel):
    name: str
    group: str
    description: str
    params: list[ParamOut]


class CalculateIn(BaseModel):
    args: dict[str, Any]


class CalculateOut(BaseModel):
    function: str
    result: float


def _describe(entry: Entry) -> FunctionOut:
    return FunctionOut(
        name=entry.name,
        group=entry.group,
        description=entry.description,
        params=[ParamOut(name=p.name, type=p.type) for p in entry.params],
    )


@app.get("/api/functions", response_model=list[FunctionOut])
def list_functions() -> list[FunctionOut]:
    """List every function with its group, description and parameters."""
    return [_describe(entry) for entry in FUNCTIONS.values()]


def _parse_args(entry: Entry, args: dict[str, Any]) -> dict[str, float]:
    expected = [p.name for p in entry.params]
    missing = [name for name in expected if name not in args]
    unexpected = [name for name in args if name not in expected]
    if missing or unexpected:
        parts = []
        if missing:
            parts.append("missing: " + ", ".join(missing))
        if unexpected:
            parts.append("unexpected: " + ", ".join(unexpected))
        raise HTTPException(422, "Wrong arguments (" + "; ".join(parts) + ")")

    parsed: dict[str, float] = {}
    for param in entry.params:
        value = args[param.name]
        # bool is a subclass of int; reject it explicitly.
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise HTTPException(422, f"{param.name} must be a number")
        if param.type == "int" and not isinstance(value, int):
            if isinstance(value, float) and value.is_integer():
                value = int(value)
            else:
                raise HTTPException(422, f"{param.name} must be a whole number")
        if not math.isfinite(value):
            raise HTTPException(422, f"{param.name} must be a finite number")
        parsed[param.name] = value
    return parsed


@app.post("/api/functions/{name}", response_model=CalculateOut)
def calculate(name: str, body: CalculateIn) -> CalculateOut:
    """Run one function. Invalid input from the library comes back as a 400."""
    entry = FUNCTIONS.get(name)
    if entry is None:
        raise HTTPException(404, f"Unknown function: {name}")
    args = _parse_args(entry, body.args)
    try:
        result = entry.func(**args)
    except ZeroDivisionError:
        raise HTTPException(400, "Cannot divide by zero")
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    except OverflowError:
        raise HTTPException(400, "Result is too large to compute")
    if not math.isfinite(result):
        raise HTTPException(400, "Result is too large to compute")
    return CalculateOut(function=name, result=result)
