# Incident: Worker went silent when the database stopped

**Date:** 2026-12-05
**Environment:** local development

## Summary
While the worker was running, I stopped the Postgres container. I expected an error line every round. Instead the worker stopped printing completely and never logged an error. It did not exit either.

## How I found it
A deliberate failure test: I stopped the database on purpose and watched the worker's terminal.

## What caused it
- `psycopg.connect()` was called with no connection timeout. When the database stopped answering, the connection attempt waited instead of failing.
- My `try/except` never ran, because nothing was raised, so the worker sat there silently.
- I believe this is the cause because adding a timeout fixed it. I did not capture a traceback while it was stuck.
- In production this would be the worst kind of failure: a monitoring service that looks alive but has stopped checking anything.

## How I fixed it
- Set `connect_timeout=5` in `get_connection()` in `app/db.py`, so a dead database fails after 5 seconds and the existing error handling logs it.
- Added a "Checking N monitors" line at the start of every round, so a quiet worker is never ambiguous.
- Reran the test: errors appeared every round while the database was down, and the worker recovered by itself after `docker compose start db`.

## What I changed so it doesn't happen again
- Alert when several rounds in a row fail.
- Add a healthcheck for the worker container.
- Retry the database connection with a short backoff.
- A missing timeout turns an error into a silent hang, which is harder to notice than a crash.
