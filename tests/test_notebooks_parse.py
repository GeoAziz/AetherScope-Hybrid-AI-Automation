import pytest
nbformat = pytest.importorskip("nbformat")
from pathlib import Path


def test_all_notebooks_parse():
    """Ensure all notebooks in /notebooks are valid JSON and parseable by nbformat."""
    root = Path(__file__).resolve().parents[1]
    nb_dir = root / "notebooks"
    assert nb_dir.exists(), "notebooks/ directory not found"
    notebooks = list(nb_dir.rglob("*.ipynb"))
    assert notebooks, "No notebooks found in notebooks/"
    for nb in notebooks:
        # nbformat.read will raise if invalid
        nbformat.read(str(nb), as_version=4)
