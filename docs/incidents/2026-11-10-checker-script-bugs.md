# Incident: Checker script bugs found in review

**Date:** 2026-11-10
**Environment:** local development

## Summary
Several bugs in the first version of `checker.py` and `main()`, found while reviewing the code.

## How I found it
Found in code review and by reading the output, before anything was deployed. No outage.

## What caused it
- `main()` called `check_url()` twice per URL, once for the status and once for the time. That doubled the traffic, and the two values came from different requests.
- The HTTP error branch returned `{status_code, error_name}`, a set. A set has no order, so the output could change between runs.
- An earlier version returned only the name `HTTPError`, so a 404 and a 503 looked identical.
- After moving the timing into `main()`, `check_url()` no longer returned the time, which would have forced the worker to repeat the timing code later.

## How I fixed it
- Call `check_url()` once and unpack the result.
- Return just the status code for HTTP errors, and the exception name for network failures.
- Do the timing inside `check_url()` with a single `return`, so every caller gets the same values.

## What I changed so it doesn't happen again
- Read the output of every function call as one result, not several.
- Put timing in the function that does the work.
- Test a good URL, a 404 and a broken domain every time.
