# QC Classroom Bot

Find Queens College classrooms that have no class scheduled right now.

> **Data disclaimer:** A room listed as free has *no scheduled class* at that time. That doesn't mean it's empty or open.
> Events, exams, club bookings, and locked labs aren't in the source data. Check before you settle in.

## Problem

Students looking for a quiet place to study between classes have no good way to find an unused room.
The data comes from the college's schedule export, a CSV of ~3,300 course sections with day, time, and location,
and it can't be searched by "which rooms are free now?". This project turns that export into a fast, queryable
index of free rooms.

## Planned features

- **Free rooms now, or at a time you pick**, filterable by building
- **Room schedule:** the full weekly schedule for any room
- **Automatic data refresh:** the schedule data is refreshed weekly so results track the current term
- **REST API**
  - `GET /v1/rooms/free`
  - `GET /v1/rooms/{room_id}/schedule`
  - `GET /v1/buildings`
  - `GET /v1/meta`
- **Web UI** on top of the API
- **Discord bot:** slash commands like `/free` and `/room` to check rooms without leaving Discord

## Architecture

> The architecture diagram will be added from the system design doc (`docs/design.md`, #9).

The system has two paths:

- **Write path (batch, weekly):** download schedule CSV → parse and normalize sections → load into Postgres via staging tables and an atomic swap, with a validation circuit breaker so a bad scrape never replaces good data.
- **Read path (live):** FastAPI service → in-memory room index (hot-reloaded after each load) → JSON responses.

## Repository layout

```
.
├── backend/          # Python scraper, domain logic, and API
│   ├── src/qcrooms/  # The Python package
│   └── tests/
│       └── fixtures/ # Sample schedule CSV exports
├── web/              # Web frontend (placeholder)
├── docs/
│   ├── adr/          # Architecture Decision Records
│   ├── devlog/       # Development log entries
│   └── spikes/       # Time-boxed investigation write-ups
└── .github/          # CI workflows, issue and PR templates
```

## Local setup

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python 3.12 and every dev tool for you.

```
cd backend
uv sync
uv run poe check
```

`check` runs the linter, type checker, and unit tests. See [backend/README.md](backend/README.md) for the other tasks.

Then install the Git hooks, once per clone:

```
uv run pre-commit install --hook-type pre-commit --hook-type commit-msg
```

On each commit they fix formatting and lint problems and remove Claude attribution lines from the message. If a hook
changes a file, the commit stops: `git add` the fix and commit again.

### Local Postgres

You need [Docker Desktop](https://docs.docker.com/desktop/), or Docker Engine with the Compose plugin. From `backend/`:

```
uv run poe db-up
```

This starts Postgres 16 on `127.0.0.1:5432` and waits until it's ready. The connection string is in
[.env.example](.env.example); copy it to `.env` in the repo root if you want to change the defaults. For a SQL shell:

```
docker compose exec db psql -U qcrooms
```

`uv run poe db-down` stops Postgres and keeps its data. `uv run poe db-reset` deletes the data and starts fresh.

## CI

[GitHub Actions](.github/workflows/ci.yml) runs `poe check`, the pre-commit hooks, and a Postgres 16 job for integration
tests on every pull request and every push to `main`. You can also start it by hand from the Actions tab. When
`poe check` passes, the coverage report is attached to the run as the `coverage-report` artifact.

## License

[MIT](LICENSE)
