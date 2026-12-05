# Incident: Duplicate class silently overrode the new model

**Date:** 2026-12-05
**Environment:** local development

## Summary
After adding support for multiple URLs, two tests failed and the model didn't have the new field.

## How I found it
`pytest` showed 2 failures (a 422 where 200 was expected, and a 200 where 422 was expected). `MonitorCreate.model_fields` printed only `['url']`.

## What caused it
- `main.py` contained two `class MonitorCreate` definitions, at lines 13 and 54. Python uses the last definition, so the old class silently replaced the new one.

## How I fixed it
- Used `grep -n "class MonitorCreate" main.py` to find both, deleted the old one, and removed its unused imports.
- Rechecked `model_fields`, which then printed `['url', 'urls']`, and reran `pytest` until it passed.

## What I changed so it doesn't happen again
- After a big edit, search the file for duplicate definitions.
- Tests that exercise old and new behaviour caught this before it shipped.
