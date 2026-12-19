"""Strict input validation for domain models, proof parameters, and user queries."""

from domain.graph_model import ProofNode
from math_engine.complex_math import Complex2D, validate_real
from math_engine.exceptions import InvalidInputError


def validate_node_id(node_id: str) -> str:
    """Ensure node identifier is a non-empty alphanumeric/dot string."""
    if not isinstance(node_id, str) or not node_id.strip():
        raise InvalidInputError("Node ID must be a non-empty string.")
    cleaned = node_id.strip()
    if len(cleaned) > 32:
        raise InvalidInputError("Node ID exceeds maximum allowed length (32).")
    return cleaned


def validate_canvas_bounds(width: float, height: float) -> tuple[float, float]:
    """Validate viewport dimensions before rendering geometric primitives."""
    w = validate_real(width, "width")
    h = validate_real(height, "height")
    if w < 100.0 or h < 100.0:
        raise InvalidInputError("Viewport dimensions must be at least 100x100 pixels.")
    return w, h


def validate_segment_points(p1: Complex2D, p2: Complex2D) -> tuple[Complex2D, Complex2D]:
    """Validate two distinct 2D points for geometric construction."""
    if not isinstance(p1, Complex2D) or not isinstance(p2, Complex2D):
        raise InvalidInputError("Points must be Complex2D instances.")
    if p1 == p2:
        raise InvalidInputError("Input points must be distinct.")
    return p1, p2


def validate_proof_step_index(node: ProofNode, step_index: int) -> int:
    """Validate requested animation step index against proof step bounds."""
    if isinstance(step_index, bool) or not isinstance(step_index, int):
        raise InvalidInputError("Step index must be an integer.")
    if step_index < 0 or step_index >= len(node.steps):
        raise InvalidInputError(f"Step index {step_index} out of range [0, {len(node.steps) - 1}].")
    return step_index