# backend

Python API and scraper. The package is `src/qcrooms/`.

## Commands

Run these from `backend/`. The only prerequisite is [uv](https://docs.astral.sh/uv/getting-started/installation/).

| Command | What it does |
|---|---|
| `uv sync` | install Python and all dependencies |
| `uv run poe check` | lint, type-check, and run the unit tests |
| `uv run poe lint` | check lint rules and formatting |
| `uv run poe format` | apply lint fixes and formatting |
| `uv run poe typecheck` | run pyright in strict mode |
| `uv run poe test` | run the unit tests with coverage |
| `uv run poe test-integration` | run the integration tests (none until #32) |
| `uv run poe dev` | serve the API (not available until #27) |
| `uv run poe db-up` | start local Postgres and wait until it's healthy (needs Docker) |
| `uv run poe db-down` | stop local Postgres and keep its data |
| `uv run poe db-reset` | delete all local Postgres data and start fresh |

## Git hooks

Install them once per clone with `uv run pre-commit install --hook-type pre-commit --hook-type commit-msg`. To run the
file checks on the whole repo, use `uv run pre-commit run --all-files`. The hooks are configured in
`../.pre-commit-config.yaml`, and the commit message hook is `tools/strip_claude_trailer.py`.

## Test data

`tests/fixtures/` holds the Fall 2026 schedule CSV export used as test data (trimmed in #12).
