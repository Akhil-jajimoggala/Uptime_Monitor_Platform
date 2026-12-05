# Incident: CI failed with the wrong Postgres port (deliberate test)

**Date:** 2026-12-05
**Environment:** GitHub Actions (CI on `develop`)

## Summary
To check that the pipeline can really fail, I changed the Postgres port in the workflow from 5432 to 5430 and pushed. The run failed, as expected.

## How I found it
This was a deliberate test, so I knew what to look for. I opened the failed run in the Actions tab, and checked which step went red and what it printed.

Exact error line from the log: *[paste the line from the pytest step here]*

## What caused it
- The tests could not connect to the database, because the app was pointed at port 5430 while the Postgres service was listening on 5432.
- Because the `test` job failed, the `build` job (which needs `test`) was skipped.

## How I fixed it
- Changed the port back to 5432 and pushed.
- Confirmed both jobs went green.

## What I changed so it doesn't happen again
- Nothing needed fixing in the code. The point was to prove two things: a broken database connection turns the pipeline red, and a failed test blocks the image build.
- I keep the database settings in one `env` block at the top of the job, so a port mismatch has one place to be fixed.
