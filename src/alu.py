"""Арифметико-логическое устройство УВМ."""
from isa import ZERO


def sgn(value):
    """Знак числа: -1, 0 или 1."""
    return (value > ZERO) - (value < ZERO)
