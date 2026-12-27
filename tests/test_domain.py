"""Unit & integration tests for Euclid's Elements domain models and validators."""

import unittest
from domain.graph_model import EuclidDependencyTree, ProofNode
from domain.proofs_catalog import build_euclid_book_1
from domain.validators import (
    validate_canvas_bounds,
    validate_node_id,
    validate_proof_step_index,
    validate_segment_points,
)
from math_engine.complex_math import Complex2D
from math_engine.exceptions import InvalidInputError


class TestDomainAndCatalog(unittest.TestCase):
    def test_catalog_build_and_dag_properties(self) -> None:
        tree = build_euclid_book_1()
        roots = tree.get_roots()
        self.assertGreaterEqual(len(roots), 4)
        self.assertEqual(tree.get_dependency_depth("Post.1"), 0)
        self.assertGreaterEqual(tree.get_dependency_depth("Prop.I.10"), 3)

        for node in tree.all_nodes():
            self.assertGreaterEqual(len(node.steps), 1)
            validate_proof_step_index(node, 0)

    def test_tree_error_handling(self) -> None:
        tree = EuclidDependencyTree()
        with self.assertRaises(InvalidInputError):
            tree.add_node("not_a_node")  # type: ignore[arg-type]

        n1 = ProofNode("N1", "Postulate", "T", "S", [], lambda a, b: [])
        tree.add_node(n1)
        with self.assertRaises(InvalidInputError):
            tree.add_node(n1)
        with self.assertRaises(InvalidInputError):
            tree.add_node(ProofNode("N2", "Proposition", "T", "S", ["MISSING"], lambda a, b: []))
        with self.assertRaises(InvalidInputError):
            tree.get_node("UNKNOWN")

    def test_domain_validators(self) -> None:
        self.assertEqual(validate_node_id(" Prop.I.1 "), "Prop.I.1")
        with self.assertRaises(InvalidInputError):
            validate_node_id("   ")
        with self.assertRaises(InvalidInputError):
            validate_node_id("X" * 40)

        self.assertEqual(validate_canvas_bounds(400, 300), (400.0, 300.0))
        with self.assertRaises(InvalidInputError):
            validate_canvas_bounds(50, 300)

        p1, p2 = validate_segment_points(Complex2D(0, 0), Complex2D(10, 0))
        self.assertEqual(p1, Complex2D(0, 0))
        with self.assertRaises(InvalidInputError):
            validate_segment_points("bad", p2)  # type: ignore[arg-type]
        with self.assertRaises(InvalidInputError):
            validate_segment_points(p1, p1)

        node = build_euclid_book_1().get_node("Prop.I.1")
        with self.assertRaises(InvalidInputError):
            validate_proof_step_index(node, True)
        with self.assertRaises(InvalidInputError):
            validate_proof_step_index(node, 99)


if __name__ == "__main__":
    unittest.main()