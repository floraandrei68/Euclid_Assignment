import os
import pydoc

os.makedirs("docs/api", exist_ok=True)
modules = [
    "math_engine",
    "math_engine.complex_math",
    "math_engine.linalg",
    "math_engine.pde_solver",
    "math_engine.exceptions",
    "domain",
    "domain.graph_model",
    "domain.proofs_catalog",
    "domain.validators",
    "ui",
    "ui.app_window",
]
for mod in modules:
    pydoc.writedoc(mod)
    html_file = f"{mod}.html"
    if os.path.exists(html_file):
        os.replace(html_file, os.path.join("docs", "api", html_file))

print("Documentatia API a fost generata in docs/api/!")