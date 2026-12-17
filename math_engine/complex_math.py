"""From-scratch complex numbers and 2D Euclidean point arithmetic."""

import math
from math_engine.exceptions import InvalidInputError


def validate_real(value: float, name: str = "value") -> float:
    """Validate that a value is a finite real number (int or float, not bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InvalidInputError(f"Parameter '{name}' must be a numeric type, got {type(value).__name__}.")
    if math.isnan(value) or math.isinf(value):
        raise InvalidInputError(f"Parameter '{name}' must be finite, got {value}.")
    return float(value)


class Complex2D:
    """Represents a 2D point or vector using complex numbers z = x + iy built from scratch."""

    def __init__(self, real: float, imag: float) -> None:
        self.real: float = validate_real(real, "real")
        self.imag: float = validate_real(imag, "imag")

    def __add__(self, other: "Complex2D") -> "Complex2D":
        if not isinstance(other, Complex2D):
            raise InvalidInputError("Operand must be an instance of Complex2D.")
        return Complex2D(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other: "Complex2D") -> "Complex2D":
        if not isinstance(other, Complex2D):
            raise InvalidInputError("Operand must be an instance of Complex2D.")
        return Complex2D(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other: "Complex2D | float | int") -> "Complex2D":
        if isinstance(other, Complex2D):
            r = self.real * other.real - self.imag * other.imag
            i = self.real * other.imag + self.imag * other.real
            return Complex2D(r, i)
        scalar = validate_real(other, "scalar")
        return Complex2D(self.real * scalar, self.imag * scalar)

    def conjugate(self) -> "Complex2D":
        """Return the complex conjugate z* = x - iy."""
        return Complex2D(self.real, -self.imag)

    def modulus(self) -> float:
        """Return the Euclidean norm |z| = sqrt(x^2 + y^2)."""
        return math.hypot(self.real, self.imag)

    def distance_to(self, other: "Complex2D") -> float:
        """Compute Euclidean distance |z1 - z2| between two points."""
        if not isinstance(other, Complex2D):
            raise InvalidInputError("Target point must be an instance of Complex2D.")
        return (self - other).modulus()

    def rotate(self, angle_rad: float, origin: "Complex2D | None" = None) -> "Complex2D":
        """Rotate this point around an origin by angle_rad radians using Euler's formula."""
        theta = validate_real(angle_rad, "angle_rad")
        center = Complex2D(0.0, 0.0) if origin is None else origin
        if not isinstance(center, Complex2D):
            raise InvalidInputError("Origin must be an instance of Complex2D.")
        rotor = Complex2D(math.cos(theta), math.sin(theta))
        return center + (self - center) * rotor

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Complex2D):
            return False
        return math.isclose(self.real, other.real, abs_tol=1e-9) and math.isclose(
            self.imag, other.imag, abs_tol=1e-9
        )

    def __repr__(self) -> str:
        return f"Complex2D({self.real:.4f}, {self.imag:.4f})"