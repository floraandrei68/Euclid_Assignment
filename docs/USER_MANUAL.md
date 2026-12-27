# Step-by-Step User Manual — Euclid's Elements Visualizer

> **Note:** Capture the 4 screenshots while running `python main.py` and save them inside `docs/screenshots/` using the filenames below.

## 1. Overview of the Interface
- **Main Header (Top):** Displays the application title (`EUCLID'S ELEMENTS — BOOK I DEPENDENCY TREE & ALGORITHMIC PROOFS`).
- **Left Panel (Master View):** Interactive scrollable tree showing Postulates (`Post.1` – `Post.5`), Common Notions (`CN.1-5`), and dependent Propositions (`Prop.I.1` – `Prop.I.11`) along with their type and dependency depth.
- **Right Panel (Detail View):** Interactive geometric canvas on top, scrollable proposition statement & algorithmic step explanation in the middle, and playback/coordinate controls in the sub-footer.
- **Main Footer (Bottom):** Shows current application status and architecture layer summary.

![Main Interface Overview](screenshots/01_overview.png)

## 2. Exploring the Dependency Hierarchy
1. Click any node in the left **Dependency Hierarchy** tree (for example, `Prop.I.1 — Equilateral Triangle`).
2. Observe the **Dependency Graph Relations** section in the right panel showing exact prerequisites (`Post.1`, `Post.3`, `CN.1-5`) and dependent theorems (`Prop.I.2`, `Prop.I.9`, `Prop.I.10`, `Prop.I.11`).

![Selecting Proposition I.1](screenshots/02_prop_1_1.png)

## 3. Stepping Through & Animating a Proof
1. Use **`|< First`**, **`< Prev`**, and **`Next >`** in the bottom-right sub-footer to inspect each geometric construction step individually.
2. Click **`Play Animation`** to automatically step through the compass-and-straightedge algorithm. Click **`Pause`** at any time to stop.

![Animation Playback](screenshots/03_animation.png)

## 4. Customizing Base Coordinates & Input Validation
1. Enter custom X-coordinates in **`Ax`** and **`Bx`** (for example, `Ax = 150`, `Bx = 380`) and click **`Recalculate`**.
2. All proofs in the dependency tree are immediately recomputed for the new base segment.
3. If invalid data is entered (such as `Ax = Bx` or non-numeric text), the validation layer safely displays a warning dialog (`Invalid Input`) without crashing the application.

![Input Validation Warning](screenshots/04_validation.png)