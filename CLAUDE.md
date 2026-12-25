# CLAUDE.md

## Project

QC Classroom Bot finds Queens College classrooms with no class scheduled at a given time. Data comes from the
college's schedule CSV export (~3,300 sections). A "free" room only has *no scheduled class*; it is not guaranteed
empty (events, exams, and locked labs aren't in the data). See [README.md](README.md).

## Stack

- **Backend:** Python 3.12+, uv, poethepoet (task runner), Pydantic, FastAPI
- **Quality:** ruff (lint + format), pyright in strict mode, pytest + pytest-cov + hypothesis, Testcontainers for integration tests
- **Data:** Postgres 16, Alembic migrations, Docker Compose for local dev
- **Bot:** Discord, via the interactions endpoint (not a gateway bot)
- **CI:** GitHub Actions

## Repo layout

```
backend/
  src/qcrooms/
    domain/           # pure models and logic: NO I/O
    scraper/          # download + parse the schedule CSV
    db/               # Postgres access, migrations, loader
    api/              # FastAPI app
  tests/
    unit/             # fast tests, no network or database
    integration/      # tests against real Postgres (#32)
    fixtures/         # sample schedule CSV exports
  tools/              # dev scripts (the commit-msg hook)
web/                  # web frontend (placeholder)
docs/
  adr/                # Architecture Decision Records
  devlog/             # devlog entries (docs/devlog/YYYY-MM-DD.md)
  spikes/             # time-boxed investigation write-ups
.github/              # CI workflows, issue/PR templates
```

## Environment and commands

- The dev machine is **Windows**. The user's shell is PowerShell; Claude Code runs commands through Git Bash.
  Write commands and scripts that work there (no make, no Unix-only tools in project tooling).
- Tasks are poethepoet tasks defined in `backend/pyproject.toml`. Run `uv run poe <task>` from `backend/`, or
  `uv run --directory backend poe <task>` from the repo root. uv installs everything else on first run.

  | Task | What it does |
  |---|---|
  | `check` | `lint`, `typecheck`, then `test`; stops at the first failure. Run it before every push. |
  | `lint` | ruff lint rules and format check (changes nothing) |
  | `format` | apply ruff lint fixes and formatting |
  | `typecheck` | pyright in strict mode |
  | `test` | unit tests (`tests/unit`) with line and branch coverage |
  | `test-integration` | integration tests (`tests/integration`); exits 5 until #32 adds some |
  | `dev` | placeholder that exits 1 until the API exists (#27) |
  | `db-up` | start local Postgres and wait until it's healthy |
  | `db-down` | stop local Postgres, keep its data |
  | `db-reset` | **delete all local Postgres data** and start fresh |

- Poe runs one task per call: `poe lint test` does not run both. Add new tasks to `pyproject.toml`, not to scripts.
- Add dependencies with `uv add <pkg>` (or `uv add --dev <pkg>`) from `backend/`, and commit `uv.lock`.
- CI (`.github/workflows/ci.yml`) has three jobs: `check`, `pre-commit`, and `integration`. Don't rename them:
  they are required status checks, so a rename blocks every merge until the ruleset is updated.
- Local Postgres 16 runs with Docker Compose (`docker-compose.yml`, `poe db-up`). Defaults work without a `.env`;
  `.env.example` lists what can be overridden and the `DATABASE_URL`. `psql` isn't installed on the dev machine: use
  `docker compose exec db psql -U qcrooms`.

## Workflow

- The "Protect main" ruleset covers `main` with no bypass, even for the owner: changes need a PR (0 approvals), the
  three CI checks must pass, only squash merges are allowed, and force pushes and deletion are blocked. Never edit or
  disable the ruleset without asking.
- Issues are tracked on the [QC Classroom Bot board](https://github.com/users/hmin6/projects/6): Backlog → Ready →
  In Progress → In Review → Done. Closing an issue moves its card to Done.
- For each issue: read it with `gh issue view <n>`, propose a plan, and **wait for approval before writing code**.
- Branch names: `<type>/<issue>-<slug>`, e.g. `docs/2-claude-md`. When there's no issue, use `<type>/<slug>`,
  e.g. `docs/claude-md-review-rule`.
- PR and commit titles use Conventional Commits with **no issue number** (GitHub's squash merge adds the PR
  number). Link the issue only in the PR body with `Closes #N`.
- Before opening each PR, update today's devlog (`docs/devlog/YYYY-MM-DD.md`, created from `TEMPLATE.md` if
  missing) with what this PR shipped plus anything that broke, was decided, or was learned during the work.
  Include it in the same PR. Keep entries short and first person.
- After opening a PR, don't merge yet. Have a fresh sub-agent review it: it reads the issue (`gh issue view`), or
  the PR description (`gh pr view`) when there's no issue, and the diff (`gh pr diff`), checks the acceptance
  criteria and the rules in this file, and reports problems. Fix real problems it finds (note nits but don't act
  on them) and push. Then give the user a short summary (what changed, review findings, anything uncertain) and
  ask whether to merge. **Merge only after the user says so.**
- Merge PRs with `gh pr merge <n> --squash --delete-branch`. If CI is still running, add `--auto` to queue the merge
  until the checks pass. Queuing counts as merging, so it needs the user's go-ahead too. Never use `--force` or
  `--admin`.
- After merging: `git checkout main`, `git pull`.
- Never add `Co-authored-by` trailers or "Generated with Claude Code" lines to commits or PRs.

## Code rules

- Layered backend: `domain/` has no I/O (no network, database, or filesystem). `scraper`, `db`, and `api` depend
  on `domain`, never the reverse.
- Every change to `domain/` needs tests.
- Unit tests never hit the network.
- Never hit the live schedule source from tests; use the files in `backend/tests/fixtures/`.
