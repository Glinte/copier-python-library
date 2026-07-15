# copier-python-library

An opinionated Copier template for typed Python libraries managed with `uv`.
It was extracted from the reusable project infrastructure in
[`metapathology`](https://github.com/Glinte/metapathology).

Generated projects include:

- a `src` package layout with `py.typed`;
- `uv_build` packaging and `uv` dependency groups;
- Ruff, basedpyright, pyrefly, pytest, coverage, and prek configuration;
- CI across the supported Python range and major operating systems;
- isolated wheel and source-distribution checks;
- trusted publishing workflows for TestPyPI and PyPI;
- optional CLI and Zensical documentation.

## Create a project

```shell
uvx copier copy gh:Glinte/copier-python-library path/to/new-project
```

Then create the lock file and run the checks:

```shell
cd path/to/new-project
uv lock
uv run ruff check .
uv run ruff format --check .
uv run basedpyright --level warning
uv run pyrefly check
uv run pytest
uv build
```

The template is intended for one-time project creation. Generated projects do
not include a Copier answers file or rely on Copier at runtime.

