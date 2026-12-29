"""Runs whole notebooks again and compares the new results with the saved ones, number by number."""

import os
import re
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

PROJECTS = Path(__file__).resolve().parent.parent / "projects"


def printed(notebook):
    """Text results of each cell, without what changes on every run or computer: images and execution times."""
    results = []
    for cell in notebook.cells:
        text = ""
        for output in cell.get("outputs", []):
            if output.output_type == "stream" and output.name == "stdout":
                text += output.text
            elif output.output_type in ("execute_result", "display_data") and "text/html" in output.data:
                html = output.data["text/html"]
                text += "" if "(s)</th>" in html else html  # tables with a column of seconds
        # pandas gives every styled table a new random name.
        text = re.sub(r"T_[0-9a-f]{5}", "T_", text)
        results.append(re.sub(r"\d+(\.\d+)? s\b", "# s", text))
    return results


@pytest.mark.slow
@pytest.mark.parametrize("project", os.environ.get("PROJECTS", "").split(",") if os.environ.get("PROJECTS") else [
    path.parent.name for path in sorted(PROJECTS.glob("*/notebook.ipynb"))
])
def test_same_results(project):
    path = PROJECTS / project / "notebook.ipynb"
    if not (path.parent / "data").exists():
        pytest.skip("the course data is not in the repository")
    saved = nbformat.read(path, as_version=4)
    again = NotebookClient(nbformat.read(path, as_version=4), timeout=1800, kernel_name="python3",
                           resources={"metadata": {"path": str(path.parent)}}).execute()
    assert printed(again) == printed(saved)
