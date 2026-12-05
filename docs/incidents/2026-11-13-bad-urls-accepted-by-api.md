# Incident: API accepted URLs the checker couldn't use

**Date:** 2026-11-13
**Environment:** local development

## Summary
The history endpoint showed failed checks with `MissingSchema` and response times of about 0.01s.

## How I found it
The history output looked wrong: every check failed almost instantly with `MissingSchema`.

## What caused it
- A monitor had been saved with a URL that had no `https://`. The checker (correctly) refused it before making any network call, which is why it failed so quickly.
- The real problem was that the API let bad input into the database.

## How I fixed it
- Added a `normalize_url()` function that adds `https://` when it's missing, repairs `https:www...`, lowercases the host and removes a trailing slash.
- Invalid addresses now get a 422 and are never saved.
- Deleted the bad row, and added parametrized tests for the common URL formats.

## What I changed so it doesn't happen again
- Validate input at the boundary, so bad data never reaches the database.
- A very fast failure is a clue that no network call was made.
