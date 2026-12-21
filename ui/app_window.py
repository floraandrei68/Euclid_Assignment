"""Tkinter Master/Detail GUI implementing the exact wireframe layout from Assignment 1."""

import tkinter as tk
from tkinter import messagebox, ttk
from domain.graph_model import EuclidDependencyTree, GeometricPrimitive, ProofNode
from domain.validators import (
    validate_canvas_bounds,
    validate_node_id,
    validate_proof_step_index,
    validate_segment_points,
)
from math_engine.complex_math import Complex2D
from math_engine.exceptions import MathEngineError


class EuclidElementsApp:
    """Interactive Master/Detail application for Euclid's Elements proofs."""

    def __init__(self, root: tk.Tk, tree: EuclidDependencyTree) -> None:
        self.root = root
        self.tree = tree
        self.root.title("Euclid's Elements — Interactive Dependency Tree & Proof Animator")
        self.root.geometry("1180x760")
        self.root.minsize(920, 620)

        self.current_node: ProofNode = self.tree.get_node("Prop.I.1")
        self.current_step_idx: int = 0
        self.is_playing: bool = False
        self._after_id: str | None = None

        self._build_layout()
        self._populate_tree()
        self._select_node("Prop.I.1")

    def _build_layout(self) -> None:
        """Construct the wireframe layout: Main Header, Master/Detail Columns, Main Footer."""
        # 1. Main header, always on top of viewport
        main_header = tk.Frame(self.root, bg="#0F172A", height=48)
        main_header.pack(side=tk.TOP, fill=tk.X)
        main_header.pack_propagate(False)
        tk.Label(
            main_header,
            text="EUCLID'S ELEMENTS — BOOK I DEPENDENCY TREE & ALGORITHMIC PROOFS",
            bg="#0F172A",
            fg="#F8FAFC",
            font=("Segoe UI", 12, "bold"),
        ).pack(side=tk.LEFT, padx=16)

        # 2. Main footer, always on bottom of viewport
        main_footer = tk.Frame(self.root, bg="#0F172A", height=32)
        main_footer.pack(side=tk.BOTTOM, fill=tk.X)
        main_footer.pack_propagate(False)
        self.status_var = tk.StringVar(value="Ready | Layered Architecture: MathEngine -> Domain -> UI")
        tk.Label(
            main_footer,
            textvariable=self.status_var,
            bg="#0F172A",
            fg="#94A3B8",
            font=("Segoe UI", 9),
        ).pack(side=tk.LEFT, padx=16)

        # Central container holding Master (left) and Detail (right) columns
        body = tk.Frame(self.root, bg="#E2E8F0")
        body.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=8, pady=8)
        body.columnconfigure(0, weight=2, minsize=340)
        body.columnconfigure(1, weight=5, minsize=540)
        body.rowconfigure(0, weight=1)

        # ================= LEFT COLUMN: MASTER VIEW =================
        master_col = tk.Frame(body, bg="#FFFFFF", bd=1, relief=tk.SOLID)
        master_col.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

        # Sub-header on top of Master column
        master_sub_header = tk.Frame(master_col, bg="#1E293B", height=36)
        master_sub_header.pack(side=tk.TOP, fill=tk.X)
        master_sub_header.pack_propagate(False)
        tk.Label(
            master_sub_header,
            text="Dependency Hierarchy (Postulates -> Propositions)",
            bg="#1E293B",
            fg="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.LEFT, padx=10)

        # Sub-footer on bottom of Master column
        master_sub_footer = tk.Frame(master_col, bg="#F1F5F9", height=36)
        master_sub_footer.pack(side=tk.BOTTOM, fill=tk.X)
        master_sub_footer.pack_propagate(False)
        self.tree_stats_var = tk.StringVar(value=f"Total Nodes: {len(self.tree.all_nodes())}")
        tk.Label(
            master_sub_footer,
            textvariable=self.tree_stats_var,
            bg="#F1F5F9",
            fg="#334155",
            font=("Segoe UI", 9, "bold"),
        ).pack(side=tk.LEFT, padx=10)

        # Scrollable tree container in Master column
        tree_frame = tk.Frame(master_col, bg="#FFFFFF")
        tree_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        tree_scroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        self.tree_view = ttk.Treeview(
            tree_frame,
            columns=("category", "depth"),
            show="tree headings",
            yscrollcommand=tree_scroll.set,
        )
        tree_scroll.config(command=self.tree_view.yview)
        self.tree_view.heading("#0", text="Proof / Postulate")
        self.tree_view.heading("category", text="Type")
        self.tree_view.heading("depth", text="Depth")
        self.tree_view.column("#0", width=210)
        self.tree_view.column("category", width=95, anchor=tk.CENTER)
        self.tree_view.column("depth", width=55, anchor=tk.CENTER)
        self.tree_view.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_view.bind("<<TreeviewSelect>>", self._on_tree_select)

        # ================= RIGHT COLUMN: DETAIL VIEW =================
        detail_col = tk.Frame(body, bg="#FFFFFF", bd=1, relief=tk.SOLID)
        detail_col.grid(row=0, column=1, sticky="nsew")

        # Sub-header on top of Detail column
        detail_sub_header = tk.Frame(detail_col, bg="#1E293B", height=36)
        detail_sub_header.pack(side=tk.TOP, fill=tk.X)
        detail_sub_header.pack_propagate(False)
        self.detail_title_var = tk.StringVar(value="Select a proof node")
        tk.Label(
            detail_sub_header,
            textvariable=self.detail_title_var,
            bg="#1E293B",
            fg="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.LEFT, padx=10)

        # Sub-footer on bottom of Detail column (Animation controls + coordinate inputs)
        detail_sub_footer = tk.Frame(detail_col, bg="#F1F5F9", height=44)
        detail_sub_footer.pack(side=tk.BOTTOM, fill=tk.X)
        detail_sub_footer.pack_propagate(False)

        ttk.Button(detail_sub_footer, text="|< First", command=self.first_step).pack(side=tk.LEFT, padx=4, pady=6)
        ttk.Button(detail_sub_footer, text="< Prev", command=self.prev_step).pack(side=tk.LEFT, padx=4, pady=6)
        self.play_btn = ttk.Button(detail_sub_footer, text="Play Animation", command=self.toggle_play)
        self.play_btn.pack(side=tk.LEFT, padx=4, pady=6)
        ttk.Button(detail_sub_footer, text="Next >", command=self.next_step).pack(side=tk.LEFT, padx=4, pady=6)

        # Custom base segment A(x,y) -> B(x,y) input with strict validation
        tk.Label(detail_sub_footer, text="Ax:", bg="#F1F5F9").pack(side=tk.LEFT, padx=(12, 2))
        self.ax_entry = ttk.Entry(detail_sub_footer, width=5)
        self.ax_entry.insert(0, "180")
        self.ax_entry.pack(side=tk.LEFT)

        tk.Label(detail_sub_footer, text="Bx:", bg="#F1F5F9").pack(side=tk.LEFT, padx=(6, 2))
        self.bx_entry = ttk.Entry(detail_sub_footer, width=5)
        self.bx_entry.insert(0, "340")
        self.bx_entry.pack(side=tk.LEFT)

        ttk.Button(detail_sub_footer, text="Recalculate", command=self.recalculate_geometry).pack(
            side=tk.LEFT, padx=6
        )

        # Scrollable Detail Area (Canvas + Long Text Explanation)
        detail_body = tk.Frame(detail_col, bg="#FFFFFF")
        detail_body.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(detail_body, bg="#F8FAFC", height=360, highlightthickness=0)
        self.canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=(10, 4))

        text_container = tk.Frame(detail_body, bg="#FFFFFF", height=180)
        text_container.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=(4, 10))
        text_container.pack_propagate(False)

        text_scroll = ttk.Scrollbar(text_container, orient=tk.VERTICAL)
        self.explanation_text = tk.Text(
            text_container,
            wrap=tk.WORD,
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg="#0F172A",
            yscrollcommand=text_scroll.set,
            state=tk.DISABLED,
            padx=10,
            pady=8,
        )
        text_scroll.config(command=self.explanation_text.yview)
        self.explanation_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        text_scroll.pack(side=tk.RIGHT, fill=tk.Y)

    def _populate_tree(self) -> None:
        """Populate Master TreeView showing dependency hierarchy from roots downward."""
        for item in self.tree_view.get_children():
            self.tree_view.delete(item)

        def insert_subtree(parent_iid: str, node: ProofNode) -> None:
            depth = self.tree.get_dependency_depth(node.node_id)
            iid = f"{parent_iid}::{node.node_id}"
            self.tree_view.insert(
                parent_iid,
                tk.END,
                iid=iid,
                text=f"{node.node_id} — {node.title.split(': ')[-1]}",
                values=(node.category, depth),
                open=True,
            )
            for child_id in node.children:
                insert_subtree(iid, self.tree.get_node(child_id))

        for root_node in self.tree.get_roots():
            insert_subtree("", root_node)

    def _on_tree_select(self, _event: tk.Event) -> None:
        selection = self.tree_view.selection()
        if not selection:
            return
        raw_iid = selection[0]
        node_id = raw_iid.split("::")[-1]
        self._select_node(node_id)

    def _select_node(self, node_id: str) -> None:
        try:
            valid_id = validate_node_id(node_id)
            self.current_node = self.tree.get_node(valid_id)
            self.current_step_idx = 0
            self.stop_play()
            self._render_current_step()
        except MathEngineError as exc:
            messagebox.showerror("Validation Error", str(exc))

    def recalculate_geometry(self) -> None:
        """Validate user coordinate inputs and recompute proof geometry dynamically."""
        try:
            ax = float(self.ax_entry.get())
            bx = float(self.bx_entry.get())
            p1, p2 = validate_segment_points(Complex2D(ax, 190.0), Complex2D(bx, 190.0))
            for node in self.tree.all_nodes():
                node.build_steps(p1, p2)
            self.current_step_idx = 0
            self._render_current_step()
            self.status_var.set(f"Recomputed all proofs for A({ax:.1f}, 190) -> B({bx:.1f}, 190)")
        except (ValueError, MathEngineError) as exc:
            messagebox.showwarning("Invalid Input", f"Input rejected safely: {exc}")

    def _render_current_step(self) -> None:
        try:
            validate_canvas_bounds(500.0, 340.0)
            idx = validate_proof_step_index(self.current_node, self.current_step_idx)
        except MathEngineError as exc:
            self.status_var.set(f"Error: {exc}")
            return

        step = self.current_node.steps[idx]
        total_steps = len(self.current_node.steps)
        self.detail_title_var.set(
            f"{self.current_node.title}  |  Step {idx + 1}/{total_steps}: {step.title}"
        )

        self.canvas.delete("all")
        for prim in step.primitives:
            self._draw_primitive(prim)

        prereqs = ", ".join(self.current_node.prerequisites) if self.current_node.prerequisites else "None (Root Axiom)"
        dependents = ", ".join(self.current_node.children) if self.current_node.children else "Leaf Theorem"

        full_text = (
            f"PROPOSITION STATEMENT:\n{self.current_node.statement}\n\n"
            f"DEPENDENCY GRAPH RELATIONS:\n"
            f"  • Prerequisites (Parents): {prereqs}\n"
            f"  • Enables (Children): {dependents}\n\n"
            f"ALGORITHMIC PROOF STEP {idx + 1} OF {total_steps} — {step.title.upper()}:\n"
            f"{step.explanation}\n"
        )
        self.explanation_text.config(state=tk.NORMAL)
        self.explanation_text.delete("1.0", tk.END)
        self.explanation_text.insert(tk.END, full_text)
        self.explanation_text.config(state=tk.DISABLED)

    def _draw_primitive(self, prim: GeometricPrimitive) -> None:
        dash = (5, 4) if prim.dashed else None
        if prim.kind == "point":
            x, y = prim.coords
            self.canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=prim.color, outline="#FFFFFF")
            if prim.label:
                self.canvas.create_text(x + 10, y - 10, text=prim.label, fill=prim.color, font=("Segoe UI", 9, "bold"))
        elif prim.kind == "segment":
            x1, y1, x2, y2 = prim.coords
            self.canvas.create_line(x1, y1, x2, y2, fill=prim.color, width=2, dash=dash)
            if prim.label:
                self.canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2 - 12, text=prim.label, fill=prim.color)
        elif prim.kind == "circle":
            cx, cy, r = prim.coords
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r, outline=prim.color, width=2, dash=dash)
        elif prim.kind == "arc":
            cx, cy, r, start, extent = prim.coords
            self.canvas.create_arc(
                cx - r, cy - r, cx + r, cy + r, start=start, extent=extent,
                outline=prim.color, width=2, style=tk.ARC
            )
        elif prim.kind == "polygon":
            self.canvas.create_polygon(*prim.coords, outline=prim.color, fill="", width=2, dash=dash)

    def first_step(self) -> None:
        self.stop_play()
        self.current_step_idx = 0
        self._render_current_step()

    def prev_step(self) -> None:
        self.stop_play()
        if self.current_step_idx > 0:
            self.current_step_idx -= 1
            self._render_current_step()

    def next_step(self) -> None:
        if self.current_step_idx < len(self.current_node.steps) - 1:
            self.current_step_idx += 1
            self._render_current_step()
        else:
            self.stop_play()

    def toggle_play(self) -> None:
        if self.is_playing:
            self.stop_play()
        else:
            self.is_playing = True
            self.play_btn.config(text="Pause")
            self._animate_tick()

    def stop_play(self) -> None:
        self.is_playing = False
        self.play_btn.config(text="Play Animation")
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None

    def _animate_tick(self) -> None:
        if not self.is_playing:
            return
        if self.current_step_idx < len(self.current_node.steps) - 1:
            self.current_step_idx += 1
            self._render_current_step()
            self._after_id = self.root.after(1100, self._animate_tick)
        else:
            self.stop_play()