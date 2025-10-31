from math import prod
from typing import List

STANDARD = "STANDARD"
SPECIAL = "SPECIAL"
REJECTED = "REJECTED"


def sort(width: int, height: int, length: int, mass: int) -> str:
    """
    Given the dimensions and mass of a package,
    sort it to the correct category.
    """
    params = [width, height, length, mass]
    dimensions = [width, height, length]

    _validate_inputs(params)

    if _is_bulky(dimensions) and _is_heavy(mass):
        return REJECTED

    if _is_bulky(dimensions):
        return SPECIAL

    if _is_heavy(mass):
        return SPECIAL

    return STANDARD


def _is_bulky(dimensions: List[int]) -> bool:
    """
    A package is considered bulky if:
    - any of the dimensions >= than 150cm
    - or the volume >= 1,000,000 cm3
    """
    for d in dimensions:
        if d >= 150:
            return True

    volume = prod(dimensions)
    if volume >= 1000000:
        return True
    return False


def _is_heavy(mass: int) -> bool:
    return mass >= 20


def _validate_inputs(params: List[int]) -> None:
    for p in params:
        if p <= 0:
            raise ValueError("Inputs must be positive integers.")
        if type(p) != int:
            raise TypeError("Inputs must be integers.")
