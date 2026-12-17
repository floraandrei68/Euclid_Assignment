# Euclid's Elements — Interactive Dependency Tree & Proof Animator

An interactive Master/Detail desktop application visualizing Euclid's *Elements* (Book I) as a Directed Acyclic Graph (dependency tree) from foundational Postulates & Common Notions down to geometric Propositions, paired with step-by-step algorithmic animations.

## Architecture (3-Tier Layered Architecture)
1. **`math_engine/`**: From-scratch mathematical framework implementing Complex Numbers (`Complex2D`), Linear Algebra (`Matrix2x2`, line/circle intersections), and a 1D Partial Differential Equation solver (`HeatEquation1DSolver`).
2. **`domain/`**: Business logic, DAG dependency tree (`EuclidDependencyTree`), Book I proof algorithms, and strict input validators.
3. **`ui/`**: Tkinter Master/Detail interface strictly separated from business logic.

## Installation & Setup (Reproducibility)
Requires **Python 3.10+** (includes `tkinter` in standard library).

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd euclid-elements-visualizer

# 2. Create and activate a virtual environment
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# 3. Install test coverage dependency
pip install -r requirements.txt