# Incident: Tests broke after moving to Postgres

**Date:** 2026-11-13
**Environment:** local development

## Summary
`pytest` stopped collecting any tests after I replaced the in-memory list with a database.

## How I found it
`pytest` printed `ImportError: cannot import name 'monitors' from 'main'`.

## What caused it
- `test_main.py` still imported the old in-memory `monitors` list, which no longer existed in `main.py`.

## How I fixed it
- Replaced the old cleanup fixture with one that runs `TRUNCATE monitors RESTART IDENTITY CASCADE`, which empties the tables and resets the ids.
- Added `CASCADE` when the `checks` table was added, because Postgres won't truncate a table that another table points at.

## What I changed so it doesn't happen again
- Update the tests in the same commit as the code they cover.
- Run `pytest` before pushing a change that removes something.
