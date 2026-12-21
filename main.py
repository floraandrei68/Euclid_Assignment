"""Application entry point wiring Domain and UI layers."""

import tkinter as tk
from domain.proofs_catalog import build_euclid_book_1
from ui.app_window import EuclidElementsApp


def main() -> None:
    """Launch the Euclid's Elements interactive desktop application."""
    root = tk.Tk()
    tree = build_euclid_book_1()
    EuclidElementsApp(root, tree)
    root.mainloop()


if __name__ == "__main__":
    main()
