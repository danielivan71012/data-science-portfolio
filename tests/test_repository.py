"""Checks that apply to every project, without running the analyses again."""

import re
from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS = sorted(ROOT.glob("*/*/notebook.ipynb"))
READMES = sorted(p for p in ROOT.rglob("README.md") if ".venv" not in p.parts)


def name(path):
    return path.parent.name


def test_finds_the_projects():
    assert len(NOTEBOOKS) == 15


@pytest.mark.parametrize("path", NOTEBOOKS, ids=name)
def test_notebook_was_run_from_top_to_bottom(path):
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    code = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert [cell.execution_count for cell in code] == list(range(1, len(code) + 1))
    assert not [output for cell in code for output in cell.outputs if output.output_type == "error"]


@pytest.mark.parametrize("path", NOTEBOOKS, ids=name)
def test_notebook_has_no_paths_of_one_computer(path):
    assert not re.search(r"[A-Z]:\\+Users|/home/\w+/|/Users/\w+/", path.read_text(encoding="utf-8"))


@pytest.mark.parametrize("path", READMES, ids=name)
def test_readme_links_lead_somewhere(path):
    links = re.findall(r"\]\(([^)#]+)", path.read_text(encoding="utf-8"))
    broken = [link for link in links if not link.startswith("http") and not (path.parent / link).exists()]
    assert broken == []
