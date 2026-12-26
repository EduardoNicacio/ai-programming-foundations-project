"""Single entry point for the reproducible data workflow.

Executes ``data_workflow.ipynb`` from top to bottom in a fresh kernel, then
runs the data checks in ``tests/``. The script exits with a non-zero status
code if either step fails.
"""

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
NOTEBOOK = "data_workflow.ipynb"


def run_command(command):
    """Run a command from the repository root and return its exit code."""
    print(f"\n>>> {' '.join(command)}", flush=True)
    completed = subprocess.run(command, cwd=REPO_ROOT)
    return completed.returncode


def main():
    """Execute the notebook, then run pytest; return a non-zero exit code on failure."""
    notebook_command = [
        sys.executable,
        "-m",
        "nbconvert",
        "--to",
        "notebook",
        "--execute",
        "--inplace",
        NOTEBOOK,
    ]
    notebook_status = run_command(notebook_command)
    if notebook_status != 0:
        print(f"Notebook execution failed with exit code {notebook_status}.")
        return notebook_status

    tests_command = [sys.executable, "-m", "pytest", "tests", "-v"]
    tests_status = run_command(tests_command)
    if tests_status != 0:
        print(f"Data checks failed with exit code {tests_status}.")
        return tests_status

    print("\nWorkflow completed: notebook executed and all data checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
