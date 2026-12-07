"""Execute the analysis notebook end-to-end and export it to HTML.

    python scripts/run_notebook.py            # execute + HTML
    python scripts/run_notebook.py --no-html  # execute only

The notebook is executed in place (outputs are stored in the .ipynb) with the
notebooks/ folder as working directory, exactly as when run interactively.
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "GSE68086_TEP_DE_ML_analysis.ipynb"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notebook", default=str(NOTEBOOK))
    ap.add_argument("--timeout", type=int, default=3600, help="per-cell timeout in seconds")
    ap.add_argument("--no-html", action="store_true")
    args = ap.parse_args()

    nb_path = Path(args.notebook)
    nb = nbformat.read(nb_path, as_version=4)
    t0 = time.time()
    client = NotebookClient(nb, timeout=args.timeout, kernel_name="python3",
                            resources={"metadata": {"path": str(nb_path.parent)}})
    client.execute()
    nbformat.write(nb, nb_path)
    print(f"executed in {(time.time() - t0) / 60:.1f} min -> {nb_path}")

    if not args.no_html:
        body, _ = HTMLExporter(template_name="lab").from_notebook_node(nb)
        out = nb_path.with_suffix(".html")
        out.write_text(body, encoding="utf-8")
        print(f"html -> {out}")


if __name__ == "__main__":
    main()
