import os
import subprocess
import tomllib
from pathlib import Path
from typing import Any

import pytest
from copier import run_copy


@pytest.mark.parametrize(
    ("include_cli", "include_docs"),
    [(False, False), (True, True)],
)
def test_template_renders(
    tmp_path: Path, include_cli: bool, include_docs: bool
) -> None:
    destination = tmp_path / "example-project"
    data: dict[str, Any] = {
        "project_name": "example-project",
        "package_name": "example_project",
        "description": "An example project",
        "author_name": "Example Author",
        "author_email": "author@example.com",
        "github_username": "example",
        "minimum_python": "3.12",
        "copyright_year": 2026,
        "include_cli": include_cli,
        "include_docs": include_docs,
    }

    run_copy(".", destination, data=data, defaults=True, unsafe=False)

    with (destination / "pyproject.toml").open("rb") as file:
        metadata = tomllib.load(file)
    assert metadata["project"]["name"] == "example-project"
    assert metadata["project"]["requires-python"] == ">=3.12"
    assert (destination / "src/example_project/py.typed").is_file()
    assert (destination / "src/example_project/__main__.py").is_file() is include_cli
    assert (destination / ".gitattributes").is_file()
    assert (destination / "AGENTS.md").is_symlink()
    assert os.readlink(destination / "AGENTS.md") == "CLAUDE.md"
    assert (destination / "docs/index.md").is_file() is include_docs
    assert (destination / ".github/workflows/docs.yml").is_file() is include_docs
    subprocess.run(["ruff", "check", "."], cwd=destination, check=True)
    subprocess.run(["ruff", "format", "--check", "."], cwd=destination, check=True)
