# CLAUDE.md

## Project

QC Classroom Bot finds Queens College classrooms with no class scheduled at a given time. Data comes from the
college's schedule CSV export (~3,300 sections). A "free" room only has *no scheduled class*; it is not guaranteed
empty (events, exams, and locked labs aren't in the data). See [README.md](README.md).

## Stack

- **Backend:** Python 3.12+, uv, Pydantic, FastAPI
- **Quality:** ruff (lint + format), pyright in strict mode, pytest + pytest-cov + hypothesis, Testcontainers for integration tests
- **Data:** Postgres 16, Alembic migrations, Docker Compose for local dev
- **Bot:** Discord, via the interactions endpoint (not a gateway bot)
- **CI:** GitHub Actions

## Repo layout

```
backend/
  src/qcrooms/        # (planned in #4)
    domain/           # pure models and logic: NO I/O
    scraper/          # download + parse the schedule CSV
    db/               # Postgres access, migrations, loader
    api/              # FastAPI app
  tests/
    unit/             # (planned in #4)
    integration/      # (planned in #4)
    fixtures/         # sample schedule CSV exports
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
- The task runner and the dev/test/lint/typecheck commands are defined in #4. #4 must pick something that works
  on Windows (e.g. `just` or `uv run`), **not make**. Until #4 lands there are no project commands.
- Local Postgres runs with Docker Compose (`docker compose up`, set up in #6).

## Workflow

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
- Merge PRs with `gh pr merge <n> --squash --delete-branch`. Never use `--force` or `--admin`.
- After merging: `git checkout main`, `git pull`.
- Never add `Co-authored-by` trailers or "Generated with Claude Code" lines to commits or PRs.

## Code rules

- Layered backend: `domain/` has no I/O (no network, database, or filesystem). `scraper`, `db`, and `api` depend
  on `domain`, never the reverse.
- Every change to `domain/` needs tests.
- Unit tests never hit the network.
- Never hit the live schedule source from tests; use the files in `backend/tests/fixtures/`.
