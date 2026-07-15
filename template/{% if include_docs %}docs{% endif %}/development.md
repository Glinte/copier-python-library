# Development

Create the locked environment and run all checks:

```shell
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked basedpyright --level warning
uv run --locked pyrefly check
uv run --locked pytest
uv build
```

