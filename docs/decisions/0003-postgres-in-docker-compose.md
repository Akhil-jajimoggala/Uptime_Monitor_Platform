# 0003: Run PostgreSQL in Docker Compose, pinned and persistent

**Date:** 2026-11-13
**Status:** Accepted

## Context
The app needs a real database locally that behaves like the one I'll use on AWS.

## Options considered
Install Postgres on the machine, use a hosted database, or run it in a container.

## Decision
Run `postgres:16` in Docker Compose with a named volume. Keep credentials in a git-ignored `.env`, with a committed `.env.example`.

## Consequences
- The pinned version keeps behaviour stable and matches what I plan to run on RDS.
- The named volume keeps data when the container stops. `docker compose down -v` is the way to reset it.
- Keeping secrets in `.env` means nothing sensitive reaches GitHub or the image.
- Trade-off: the tests currently run against my local database. A separate test database is a later improvement.
