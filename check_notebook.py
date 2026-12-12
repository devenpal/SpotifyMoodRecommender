"""Validate the GitHub preview and execute every cell with the bundled sample."""
import os
import sys
os.environ.setdefault("SPARK_LOCAL_IP", "127.0.0.1")
os.environ.setdefault("PYSPARK_PYTHON", sys.executable)
import nbformat
from nbconvert import HTMLExporter
from IPython.core.interactiveshell import InteractiveShell

notebook = nbformat.read("dcsi551.ipynb", as_version=4)
nbformat.validate(notebook)
assert "Spotify Mood Recommender" in HTMLExporter().from_notebook_node(notebook)[0]
shell = InteractiveShell.instance()
try:
    for cell in notebook.cells:
        if cell.cell_type == "code":
            shell.run_cell(cell.source).raise_error()
            if "DEMO_ONLY = False" in cell.source:
                shell.user_ns["DEMO_ONLY"] = True
    results = shell.user_ns["results"]
    assert len(results) == 4
    assert all(item["id"] != shell.user_ns["seed"]["id"] for item in results)
    print("Notebook rendered and returned four neighbors.")
finally:
    if "spark" in shell.user_ns:
        shell.user_ns["spark"].stop()
