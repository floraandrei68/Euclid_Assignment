"""Algorithmic constructions for Euclid's Elements Book I (Postulates & Propositions I.1 - I.11)."""

import math
from domain.graph_model import EuclidDependencyTree, GeometricPrimitive, ProofNode, ProofStep
from math_engine.complex_math import Complex2D
from math_engine.linalg import circle_intersections, line_intersection
from math_engine.pde_solver import HeatEquation1DSolver


def _build_postulate_1(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    return [
        ProofStep(1, "Given Points", "Let A and B be two distinct points in the plane.", [
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
        ]),
        ProofStep(2, "Draw Straight Line", "Postulate 1: Draw a unique straight line segment from A to B.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#2563EB", "AB"),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
        ]),
    ]


def _build_postulate_2(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    ext_a = a + (a - b) * 0.45
    ext_b = b + (b - a) * 0.45
    return [
        ProofStep(1, "Finite Straight Line", "Start with finite segment AB.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
        ]),
        ProofStep(2, "Produce Continuously", "Postulate 2: Extend AB continuously in both directions.", [
            GeometricPrimitive("segment", (ext_a.real, ext_a.imag, a.real, a.imag), "#059669", "", True),
            GeometricPrimitive("segment", (b.real, b.imag, ext_b.real, ext_b.imag), "#059669", "", True),
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#2563EB", "AB"),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
        ]),
    ]


def _build_postulate_3(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    r = a.distance_to(b)
    return [
        ProofStep(1, "Center and Radius", "Select center A and distance AB as radius.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#64748B", "r = AB", True),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A (Center)"),
            GeometricPrimitive("point", (b.real, b.imag), "#2563EB", "B"),
        ]),
        ProofStep(2, "Describe Circle", "Postulate 3: Describe circle BCD with center A and radius AB.", [
            GeometricPrimitive("circle", (a.real, a.imag, r), "#2563EB", "Circle(A, AB)"),
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#64748B", "r", True),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#2563EB", "B"),
        ]),
    ]


def _build_postulate_4(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    mid = (a + b) * 0.5
    perp = (b - a).rotate(math.pi / 2.0) * 0.5
    top = mid + perp
    return [
        ProofStep(1, "Perpendicular Rays", "Construct two right angles at M.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", ""),
            GeometricPrimitive("segment", (mid.real, mid.imag, top.real, top.imag), "#2563EB", ""),
            GeometricPrimitive("point", (mid.real, mid.imag), "#DC2626", "M"),
        ]),
        ProofStep(2, "Equality of Right Angles", "Postulate 4: All right angles are equal to one another (90°).", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", ""),
            GeometricPrimitive("segment", (mid.real, mid.imag, top.real, top.imag), "#2563EB", ""),
            GeometricPrimitive("arc", (mid.real, mid.imag, 22.0, 0.0, 90.0), "#059669", "90°"),
            GeometricPrimitive("arc", (mid.real, mid.imag, 22.0, 90.0, 180.0), "#D97706", "90°"),
            GeometricPrimitive("point", (mid.real, mid.imag), "#DC2626", "M"),
        ]),
    ]


def _build_postulate_5(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    p1 = Complex2D(a.real, a.imag - 45.0)
    p2 = Complex2D(b.real, b.imag - 25.0)
    q1 = Complex2D(a.real, a.imag + 45.0)
    q2 = Complex2D(b.real, b.imag + 25.0)
    inter = line_intersection(p1, p2, q1, q2)
    return [
        ProofStep(1, "Transversal Line", "Transversal AB cuts two lines with interior angles < 180°.", [
            GeometricPrimitive("segment", (p1.real, p1.imag, p2.real, p2.imag), "#2563EB", "L1"),
            GeometricPrimitive("segment", (q1.real, q1.imag, q2.real, q2.imag), "#2563EB", "L2"),
            GeometricPrimitive("segment", (a.real + 30, a.imag - 60, a.real + 30, a.imag + 60), "#DC2626", "Transversal"),
        ]),
        ProofStep(2, "Convergence on Same Side", "Postulate 5: Produced indefinitely, L1 and L2 meet at P.", [
            GeometricPrimitive("segment", (p1.real, p1.imag, inter.real, inter.imag), "#059669", "", True),
            GeometricPrimitive("segment", (q1.real, q1.imag, inter.real, inter.imag), "#059669", "", True),
            GeometricPrimitive("point", (inter.real, inter.imag), "#DC2626", "P (Intersection)"),
        ]),
    ]


def _build_common_notions(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    solver = HeatEquation1DSolver(alpha=0.1, length=1.0, num_points=5)
    eq_state = solver.step([0.0, 1.0, 1.0, 1.0, 0.0], 0.01)
    bar_len = a.distance_to(b) * eq_state[2]
    return [
        ProofStep(1, "Common Notions (1–5)", "Things equal to the same thing are equal to one another; whole > part.", [
            GeometricPrimitive("segment", (a.real, a.imag - 25, a.real + bar_len, a.imag - 25), "#2563EB", "A = C"),
            GeometricPrimitive("segment", (a.real, a.imag + 25, a.real + bar_len, a.imag + 25), "#059669", "B = C => A = B"),
        ]),
    ]


def _build_prop_1_1(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    r = a.distance_to(b)
    c_top, _ = circle_intersections(a, r, b, r)
    return [
        ProofStep(1, "Given Segment AB", "Given finite straight line AB (Postulate 1).", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
        ]),
        ProofStep(2, "First Circle (Center A)", "With center A and radius AB, describe circle BCD (Postulate 3).", [
            GeometricPrimitive("circle", (a.real, a.imag, r), "#3B82F6", "", True),
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
        ]),
        ProofStep(3, "Second Circle (Center B)", "With center B and radius BA, describe circle ACE (Postulate 3).", [
            GeometricPrimitive("circle", (a.real, a.imag, r), "#3B82F6", "", True),
            GeometricPrimitive("circle", (b.real, b.imag, r), "#10B981", "", True),
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("point", (c_top.real, c_top.imag), "#D97706", "C"),
        ]),
        ProofStep(4, "Equilateral Triangle ABC", "Join CA and CB (Post. 1). Since AC=AB and BC=AB, AC=BC (CN 1).", [
            GeometricPrimitive("circle", (a.real, a.imag, r), "#CBD5E1", "", True),
            GeometricPrimitive("circle", (b.real, b.imag, r), "#CBD5E1", "", True),
            GeometricPrimitive("polygon", (a.real, a.imag, b.real, b.imag, c_top.real, c_top.imag), "#2563EB", "△ABC"),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
            GeometricPrimitive("point", (c_top.real, c_top.imag), "#D97706", "C"),
        ]),
    ]


def _build_prop_1_2(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    p = Complex2D(a.real - 55.0, a.imag + 40.0)
    r_ab = a.distance_to(b)
    _, d = circle_intersections(p, p.distance_to(a), a, p.distance_to(a))
    dir_da = (a - d) * (1.0 / d.distance_to(a))
    g = a + dir_da * r_ab
    dir_db = (b - d) * (1.0 / d.distance_to(b))
    l_pt = p + dir_db * r_ab
    return [
        ProofStep(1, "Point P and Segment AB", "Place straight line equal to AB at given point P.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("point", (p.real, p.imag), "#DC2626", "P"),
        ]),
        ProofStep(2, "Equilateral Triangle PAD", "Join PA and construct equilateral △PAD using Proposition I.1.", [
            GeometricPrimitive("polygon", (p.real, p.imag, a.real, a.imag, d.real, d.imag), "#64748B", "△PAD", True),
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("circle", (a.real, a.imag, r_ab), "#3B82F6", "", True),
            GeometricPrimitive("point", (g.real, g.imag), "#059669", "G"),
        ]),
        ProofStep(3, "Transferred Segment PL = AB", "Describe circle(D, DG) to cut DP extended at L; PL = AB.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("segment", (p.real, p.imag, l_pt.real, l_pt.imag), "#059669", "PL = AB"),
            GeometricPrimitive("point", (p.real, p.imag), "#DC2626", "P"),
            GeometricPrimitive("point", (l_pt.real, l_pt.imag), "#059669", "L"),
        ]),
    ]


def _build_prop_1_3(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    c_len = a.distance_to(b) * 0.55
    cut_pt = a + (b - a) * (c_len / a.distance_to(b))
    return [
        ProofStep(1, "Two Unequal Lines", "Given greater line AB and lesser length c.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("segment", (a.real, a.imag - 45, a.real + c_len, a.imag - 45), "#D97706", "c"),
        ]),
        ProofStep(2, "Cut Off AE = c", "Place AD = c at A (Prop. I.2) and describe circle(A, AD) cutting AB at E.", [
            GeometricPrimitive("circle", (a.real, a.imag, c_len), "#3B82F6", "", True),
            GeometricPrimitive("segment", (a.real, a.imag, cut_pt.real, cut_pt.imag), "#059669", "AE = c"),
            GeometricPrimitive("segment", (cut_pt.real, cut_pt.imag, b.real, b.imag), "#94A3B8", "EB"),
            GeometricPrimitive("point", (cut_pt.real, cut_pt.imag), "#DC2626", "E"),
        ]),
    ]


def _build_prop_1_9(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    apex = Complex2D(a.real - 30.0, a.imag)
    ray1 = apex + (b - apex).rotate(-0.42)
    ray2 = apex + (b - apex).rotate(0.42)
    d = apex + (ray1 - apex) * 0.55
    e = apex + (ray2 - apex) * 0.55
    r_de = d.distance_to(e)
    f_pt, _ = circle_intersections(d, r_de, e, r_de)
    return [
        ProofStep(1, "Given Rectilinear Angle BAC", "Cut off equal lengths AD = AE on the sides (Prop. I.3).", [
            GeometricPrimitive("segment", (apex.real, apex.imag, ray1.real, ray1.imag), "#1E293B", "AB"),
            GeometricPrimitive("segment", (apex.real, apex.imag, ray2.real, ray2.imag), "#1E293B", "AC"),
            GeometricPrimitive("point", (d.real, d.imag), "#DC2626", "D"),
            GeometricPrimitive("point", (e.real, e.imag), "#DC2626", "E"),
        ]),
        ProofStep(2, "Equilateral Triangle DEF", "Join DE and construct equilateral △DEF using Proposition I.1.", [
            GeometricPrimitive("segment", (apex.real, apex.imag, ray1.real, ray1.imag), "#1E293B", ""),
            GeometricPrimitive("segment", (apex.real, apex.imag, ray2.real, ray2.imag), "#1E293B", ""),
            GeometricPrimitive("polygon", (d.real, d.imag, e.real, e.imag, f_pt.real, f_pt.imag), "#3B82F6", "△DEF", True),
            GeometricPrimitive("point", (f_pt.real, f_pt.imag), "#D97706", "F"),
        ]),
        ProofStep(3, "Angle Bisector AF", "Join AF. By SSS congruence, ∠BAF = ∠CAF.", [
            GeometricPrimitive("segment", (apex.real, apex.imag, ray1.real, ray1.imag), "#1E293B", ""),
            GeometricPrimitive("segment", (apex.real, apex.imag, ray2.real, ray2.imag), "#1E293B", ""),
            GeometricPrimitive("segment", (apex.real, apex.imag, f_pt.real, f_pt.imag), "#059669", "Bisector AF"),
            GeometricPrimitive("point", (apex.real, apex.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (f_pt.real, f_pt.imag), "#059669", "F"),
        ]),
    ]


def _build_prop_1_10(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    r = a.distance_to(b)
    c_top, _ = circle_intersections(a, r, b, r)
    mid = (a + b) * 0.5
    return [
        ProofStep(1, "Equilateral Triangle ABC", "Construct equilateral △ABC on given segment AB (Prop. I.1).", [
            GeometricPrimitive("polygon", (a.real, a.imag, b.real, b.imag, c_top.real, c_top.imag), "#3B82F6", "△ABC", True),
            GeometricPrimitive("point", (a.real, a.imag), "#DC2626", "A"),
            GeometricPrimitive("point", (b.real, b.imag), "#DC2626", "B"),
            GeometricPrimitive("point", (c_top.real, c_top.imag), "#D97706", "C"),
        ]),
        ProofStep(2, "Bisect ∠ACB at D", "Bisect angle ACB by CD (Prop. I.9); CD cuts AB at midpoint D (AD = DB).", [
            GeometricPrimitive("polygon", (a.real, a.imag, b.real, b.imag, c_top.real, c_top.imag), "#94A3B8", "", True),
            GeometricPrimitive("segment", (c_top.real, c_top.imag, mid.real, mid.imag), "#059669", "Bisector CD"),
            GeometricPrimitive("point", (mid.real, mid.imag), "#DC2626", "D (Midpoint)"),
        ]),
    ]


def _build_prop_1_11(a: Complex2D, b: Complex2D) -> list[ProofStep]:
    mid = (a + b) * 0.5
    d = mid + (a - mid) * 0.55
    e = mid + (b - mid) * 0.55
    r_de = d.distance_to(e)
    f_pt, _ = circle_intersections(d, r_de, e, r_de)
    return [
        ProofStep(1, "Point C on Straight Line AB", "Choose equal distances CD = CE on either side of C (Prop. I.3).", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("point", (mid.real, mid.imag), "#DC2626", "C"),
            GeometricPrimitive("point", (d.real, d.imag), "#2563EB", "D"),
            GeometricPrimitive("point", (e.real, e.imag), "#2563EB", "E"),
        ]),
        ProofStep(2, "Perpendicular CF ⊥ AB", "Construct equilateral △FDE (Prop. I.1) and join FC; ∠ACF = ∠BCF = 90°.", [
            GeometricPrimitive("segment", (a.real, a.imag, b.real, b.imag), "#1E293B", "AB"),
            GeometricPrimitive("polygon", (d.real, d.imag, e.real, e.imag, f_pt.real, f_pt.imag), "#94A3B8", "", True),
            GeometricPrimitive("segment", (mid.real, mid.imag, f_pt.real, f_pt.imag), "#059669", "CF ⊥ AB"),
            GeometricPrimitive("point", (f_pt.real, f_pt.imag), "#059669", "F"),
        ]),
    ]


def build_euclid_book_1() -> EuclidDependencyTree:
    """Instantiate and populate the dependency tree for Euclid's Elements Book I."""
    tree = EuclidDependencyTree()
    nodes = [
        ProofNode("Post.1", "Postulate", "Postulate 1: Straight Line",
                  "To draw a straight line from any point to any point.", [], _build_postulate_1),
        ProofNode("Post.2", "Postulate", "Postulate 2: Extend Line",
                  "To produce a finite straight line continuously in a straight line.", ["Post.1"], _build_postulate_2),
        ProofNode("Post.3", "Postulate", "Postulate 3: Describe Circle",
                  "To describe a circle with any center and distance.", [], _build_postulate_3),
        ProofNode("Post.4", "Postulate", "Postulate 4: Right Angles",
                  "That all right angles are equal to one another.", [], _build_postulate_4),
        ProofNode("Post.5", "Postulate", "Postulate 5: Parallel Postulate",
                  "If interior angles on same side < two right angles, lines meet.", ["Post.2", "Post.4"], _build_postulate_5),
        ProofNode("CN.1-5", "Common Notion", "Common Notions (Axioms)",
                  "Things equal to the same thing are equal to one another.", [], _build_common_notions),
        ProofNode("Prop.I.1", "Proposition", "Prop. I.1: Equilateral Triangle",
                  "On a given finite straight line to construct an equilateral triangle.",
                  ["Post.1", "Post.3", "CN.1-5"], _build_prop_1_1),
        ProofNode("Prop.I.2", "Proposition", "Prop. I.2: Transfer Segment",
                  "To place at a given point a straight line equal to a given straight line.",
                  ["Post.1", "Post.2", "Post.3", "CN.1-5", "Prop.I.1"], _build_prop_1_2),
        ProofNode("Prop.I.3", "Proposition", "Prop. I.3: Cut Off Equal Segment",
                  "Given two unequal straight lines, to cut off from the greater a line equal to the less.",
                  ["Post.3", "CN.1-5", "Prop.I.2"], _build_prop_1_3),
        ProofNode("Prop.I.9", "Proposition", "Prop. I.9: Bisect Rectilinear Angle",
                  "To bisect a given rectilineal angle.",
                  ["Post.1", "CN.1-5", "Prop.I.1", "Prop.I.3"], _build_prop_1_9),
        ProofNode("Prop.I.10", "Proposition", "Prop. I.10: Bisect Finite Line",
                  "To bisect a given finite straight line.",
                  ["CN.1-5", "Prop.I.1", "Prop.I.9"], _build_prop_1_10),
        ProofNode("Prop.I.11", "Proposition", "Prop. I.11: Perpendicular at Point",
                  "To draw a straight line at right angles to a given straight line from a given point on it.",
                  ["Post.1", "CN.1-5", "Prop.I.1", "Prop.I.3"], _build_prop_1_11),
    ]
    default_a = Complex2D(160.0, 210.0)
    default_b = Complex2D(320.0, 210.0)
    for node in nodes:
        node.build_steps(default_a, default_b)
        tree.add_node(node)
    return tree