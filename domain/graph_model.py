"""Tree/DAG model representing Euclid's Elements dependency structure."""

from dataclasses import dataclass, field
from typing import Callable
from math_engine.complex_math import Complex2D
from math_engine.exceptions import InvalidInputError


@dataclass(frozen=True)
class GeometricPrimitive:
    """Represents a single drawable element in a proof animation frame."""

    kind: str  # 'point', 'segment', 'circle', 'arc', 'polygon', 'label'
    coords: tuple[float, ...]
    color: str = "#1E293B"
    label: str = ""
    dashed: bool = False


@dataclass(frozen=True)
class ProofStep:
    """Single algorithmic step in a Euclidean geometric construction."""

    step_number: int
    title: str
    explanation: str
    primitives: list[GeometricPrimitive] = field(default_factory=list)


@dataclass
class ProofNode:
    """Node in Euclid's Elements dependency graph (Postulate, Common Notion, or Proposition)."""

    node_id: str
    category: str  # 'Postulate', 'Common Notion', 'Proposition'
    title: str
    statement: str
    prerequisites: list[str]
    algorithm_builder: Callable[[Complex2D, Complex2D], list[ProofStep]]
    children: list[str] = field(default_factory=list)
    steps: list[ProofStep] = field(default_factory=list)

    def build_steps(self, p1: Complex2D, p2: Complex2D) -> list[ProofStep]:
        """Execute algorithmic construction for given base points."""
        self.steps = self.algorithm_builder(p1, p2)
        return self.steps


class EuclidDependencyTree:
    """Directed Acyclic Graph (tree-like hierarchy) of Euclid's Elements."""

    def __init__(self) -> None:
        self._nodes: dict[str, ProofNode] = {}

    def add_node(self, node: ProofNode) -> None:
        """Register a postulate or proposition and link it to its prerequisites."""
        if not isinstance(node, ProofNode):
            raise InvalidInputError("Expected a ProofNode instance.")
        if node.node_id in self._nodes:
            raise InvalidInputError(f"Duplicate node ID '{node.node_id}'.")
        for req_id in node.prerequisites:
            if req_id not in self._nodes:
                raise InvalidInputError(
                    f"Prerequisite '{req_id}' for '{node.node_id}' does not exist yet."
                )
        self._nodes[node.node_id] = node
        for req_id in node.prerequisites:
            self._nodes[req_id].children.append(node.node_id)

    def get_node(self, node_id: str) -> ProofNode:
        """Retrieve a node by ID."""
        if node_id not in self._nodes:
            raise InvalidInputError(f"Unknown proof node '{node_id}'.")
        return self._nodes[node_id]

    def get_roots(self) -> list[ProofNode]:
        """Return all root nodes (nodes with no prerequisites)."""
        return [n for n in self._nodes.values() if not n.prerequisites]

    def all_nodes(self) -> list[ProofNode]:
        """Return all nodes in insertion (topological) order."""
        return list(self._nodes.values())

    def get_dependency_depth(self, node_id: str) -> int:
        """Compute maximum path length from any root to the given node."""
        node = self.get_node(node_id)
        if not node.prerequisites:
            return 0
        return 1 + max(self.get_dependency_depth(req) for req in node.prerequisites)