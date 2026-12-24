# backend

Python API and scraper. The package is `src/qcrooms/`.

## Commands

Run these from `backend/`. The only prerequisite is [uv](https://docs.astral.sh/uv/getting-started/installation/).

| Command | What it does |
|---|---|
| `uv sync` | install Python and all dependencies |
| `uv run poe check` | lint, type-check, and test |
| `uv run poe lint` | check lint rules and formatting |
| `uv run poe format` | apply lint fixes and formatting |
| `uv run poe typecheck` | run pyright in strict mode |
| `uv run poe test` | run the tests with coverage |
| `uv run poe dev` | serve the API (not available until #27) |

## Test data

`tests/fixtures/` holds the Fall 2026 schedule CSV export used as test data (trimmed in #12).
