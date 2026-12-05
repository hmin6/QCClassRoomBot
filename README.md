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

Coming soon: see [#4](../../issues/4) (Python backend tooling) and [#6](../../issues/6) (Docker Compose for local Postgres).

## License

[MIT](LICENSE)
