"""From-scratch Linear Algebra & Analytic Geometry solvers for Euclidean constructions."""

import math
from math_engine.complex_math import Complex2D, validate_real
from math_engine.exceptions import DegenerateGeometryError, InvalidInputError


class Matrix2x2:
    """2x2 Matrix implementation for solving linear systems Ax = b via Cramer's rule."""

    def __init__(self, a: float, b: float, c: float, d: float) -> None:
        self.a = validate_real(a, "a")
        self.b = validate_real(b, "b")
        self.c = validate_real(c, "c")
        self.d = validate_real(d, "d")

    def determinant(self) -> float:
        """Compute det(A) = ad - bc."""
        return self.a * self.d - self.b * self.c

    def solve(self, rhs_x: float, rhs_y: float) -> tuple[float, float]:
        """Solve 2x2 system Ax = rhs. Raises DegenerateGeometryError if singular."""
        rx = validate_real(rhs_x, "rhs_x")
        ry = validate_real(rhs_y, "rhs_y")
        det = self.determinant()
        if math.isclose(det, 0.0, abs_tol=1e-12):
            raise DegenerateGeometryError("Matrix is singular; lines are parallel or coincident.")
        x = (rx * self.d - self.b * ry) / det
        y = (self.a * ry - rx * self.c) / det
        return x, y


def line_intersection(p1: Complex2D, p2: Complex2D, p3: Complex2D, p4: Complex2D) -> Complex2D:
    """Find intersection point of line (p1, p2) and line (p3, p4)."""
    for pt in (p1, p2, p3, p4):
        if not isinstance(pt, Complex2D):
            raise InvalidInputError("All line endpoints must be Complex2D instances.")
    if p1 == p2 or p3 == p4:
        raise DegenerateGeometryError("Line endpoints must be distinct.")

    a1 = p2.imag - p1.imag
    b1 = p1.real - p2.real
    c1 = a1 * p1.real + b1 * p1.imag

    a2 = p4.imag - p3.imag
    b2 = p3.real - p4.real
    c2 = a2 * p3.real + b2 * p3.imag

    matrix = Matrix2x2(a1, b1, a2, b2)
    ix, iy = matrix.solve(c1, c2)
    return Complex2D(ix, iy)


def circle_intersections(
    c1: Complex2D, r1: float, c2: Complex2D, r2: float
) -> tuple[Complex2D, Complex2D]:
    """Compute the two intersection points of circles (c1, r1) and (c2, r2)."""
    if not isinstance(c1, Complex2D) or not isinstance(c2, Complex2D):
        raise InvalidInputError("Circle centers must be Complex2D instances.")
    rad1 = validate_real(r1, "r1")
    rad2 = validate_real(r2, "r2")
    if rad1 <= 0 or rad2 <= 0:
        raise InvalidInputError("Circle radii must be strictly positive.")

    d = c1.distance_to(c2)
    if math.isclose(d, 0.0, abs_tol=1e-9):
        raise DegenerateGeometryError("Concentric circles do not have discrete intersections.")
    if d > rad1 + rad2 + 1e-9 or d < abs(rad1 - rad2) - 1e-9:
        raise DegenerateGeometryError("Circles do not intersect.")

    a = (rad1**2 - rad2**2 + d**2) / (2.0 * d)
    h_sq = max(0.0, rad1**2 - a**2)
    h = math.sqrt(h_sq)

    direction = (c2 - c1) * (1.0 / d)
    midpoint = c1 + direction * a
    perp = Complex2D(-direction.imag, direction.real) * h

    return midpoint + perp, midpoint - perp