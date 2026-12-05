# 0001: Use FastAPI and PostgreSQL

**Date:** 2026-11-13
**Status:** Accepted

## Context
I need a small app to deploy, and my time is limited. I have only written Python automation scripts before, so I want to spend my hours on the DevOps side, not on learning a new framework.

## Options considered
FastAPI or Flask for the API; PostgreSQL or SQLite for storage.

## Decision
FastAPI with PostgreSQL.

## Consequences
- FastAPI needs very little code to get a working API, validates input automatically, and generates interactive docs.
- Postgres matches what I'll run on AWS RDS later, and gives me real things to operate and break (backups, restores, connection limits).
- Trade-off: Postgres needs a running container locally, where SQLite would have been simpler.
