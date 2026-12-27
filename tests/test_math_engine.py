"""Comprehensive unit tests for math_engine (target: 100% coverage)."""

import math
import unittest
from math_engine.complex_math import Complex2D, validate_real
from math_engine.exceptions import DegenerateGeometryError, InvalidInputError
from math_engine.linalg import Matrix2x2, circle_intersections, line_intersection
from math_engine.pde_solver import HeatEquation1DSolver


class TestComplexMath(unittest.TestCase):
    def test_validate_real(self) -> None:
        self.assertEqual(validate_real(5), 5.0)
        with self.assertRaises(InvalidInputError):
            validate_real(True)
        with self.assertRaises(InvalidInputError):
            validate_real("10")  # type: ignore[arg-type]
        with self.assertRaises(InvalidInputError):
            validate_real(float("nan"))
        with self.assertRaises(InvalidInputError):
            validate_real(float("inf"))

    def test_complex_operations(self) -> None:
        z1 = Complex2D(3.0, 4.0)
        z2 = Complex2D(1.0, -2.0)
        self.assertEqual(z1 + z2, Complex2D(4.0, 2.0))
        self.assertEqual(z1 - z2, Complex2D(2.0, 6.0))
        self.assertEqual(z1 * z2, Complex2D(11.0, -2.0))
        self.assertEqual(z1 * 2, Complex2D(6.0, 8.0))
        self.assertEqual(z1.conjugate(), Complex2D(3.0, -4.0))
        self.assertAlmostEqual(z1.modulus(), 5.0)
        self.assertAlmostEqual(z1.distance_to(Complex2D(0.0, 0.0)), 5.0)
        self.assertNotEqual(z1, "not_complex")
        self.assertIn("Complex2D", repr(z1))

    def test_complex_rotation_and_errors(self) -> None:
        p = Complex2D(1.0, 0.0)
        rotated = p.rotate(math.pi / 2.0)
        self.assertEqual(rotated, Complex2D(0.0, 1.0))
        with self.assertRaises(InvalidInputError):
            _ = p + "bad"  # type: ignore[operator]
        with self.assertRaises(InvalidInputError):
            _ = p - "bad"  # type: ignore[operator]
        with self.assertRaises(InvalidInputError):
            p.distance_to("bad")  # type: ignore[arg-type]
        with self.assertRaises(InvalidInputError):
            p.rotate(0.5, origin="bad")  # type: ignore[arg-type]


class TestLinearAlgebra(unittest.TestCase):
    def test_matrix_and_lines(self) -> None:
        m = Matrix2x2(2.0, 1.0, 1.0, -1.0)
        x, y = m.solve(5.0, 1.0)
        self.assertAlmostEqual(x, 2.0)
        self.assertAlmostEqual(y, 1.0)

        p = line_intersection(
            Complex2D(0.0, 0.0), Complex2D(2.0, 2.0),
            Complex2D(0.0, 2.0), Complex2D(2.0, 0.0),
        )
        self.assertEqual(p, Complex2D(1.0, 1.0))

    def test_degenerate_lines_and_circles(self) -> None:
        with self.assertRaises(DegenerateGeometryError):
            line_intersection(
                Complex2D(0.0, 0.0), Complex2D(1.0, 1.0),
                Complex2D(0.0, 1.0), Complex2D(1.0, 2.0),
            )
        with self.assertRaises(DegenerateGeometryError):
            line_intersection(
                Complex2D(0.0, 0.0), Complex2D(0.0, 0.0),
                Complex2D(0.0, 1.0), Complex2D(1.0, 2.0),
            )
        with self.assertRaises(InvalidInputError):
            line_intersection("bad", Complex2D(1, 1), Complex2D(0, 1), Complex2D(1, 0))  # type: ignore[arg-type]

        i1, i2 = circle_intersections(Complex2D(0.0, 0.0), 5.0, Complex2D(8.0, 0.0), 5.0)
        self.assertEqual(i1, Complex2D(4.0, 3.0))
        self.assertEqual(i2, Complex2D(4.0, -3.0))

        with self.assertRaises(InvalidInputError):
            circle_intersections("bad", 5.0, Complex2D(1, 0), 5.0)  # type: ignore[arg-type]
        with self.assertRaises(InvalidInputError):
            circle_intersections(Complex2D(0, 0), -1.0, Complex2D(1, 0), 5.0)
        with self.assertRaises(DegenerateGeometryError):
            circle_intersections(Complex2D(0, 0), 5.0, Complex2D(0, 0), 3.0)
        with self.assertRaises(DegenerateGeometryError):
            circle_intersections(Complex2D(0, 0), 1.0, Complex2D(10, 0), 1.0)


class TestPDESolver(unittest.TestCase):
    def test_heat_equation_step(self) -> None:
        solver = HeatEquation1DSolver(alpha=0.1, length=1.0, num_points=5)
        nxt = solver.step([0.0, 0.0, 1.0, 0.0, 0.0], dt=0.05)
        self.assertAlmostEqual(nxt[2], 0.84)

        with self.assertRaises(InvalidInputError):
            HeatEquation1DSolver(alpha=-1.0, length=1.0, num_points=5)
        with self.assertRaises(InvalidInputError):
            HeatEquation1DSolver(alpha=0.1, length=1.0, num_points=2)
        with self.assertRaises(InvalidInputError):
            solver.step([0.0, 1.0, 0.0, 0.0, 0.0], dt=-0.1)
        with self.assertRaises(InvalidInputError):
            solver.step([0.0, 1.0], dt=0.01)
        with self.assertRaises(InvalidInputError):
            solver.step([0.0, 0.0, 1.0, 0.0, 0.0], dt=10.0)


if __name__ == "__main__":
    unittest.main()