# 0004: Normalise URLs when a monitor is added

**Date:** 2026-11-13
**Status:** Accepted

## Context
The API once saved a URL without `https://`, and the checker refused it, producing failed checks with `MissingSchema`.

## Options considered
Reject anything that isn't a full URL, or accept common formats and clean them up.

## Decision
Clean every URL on input: add `https://` if missing, repair typos like `https:www...`, lowercase the host, and remove a trailing slash. Reject anything that is not a valid address.

## Consequences
- Bad data never reaches the database, and the same site is not stored twice in different forms.
- `google.com` and `www.google.com` stay separate monitors, because they are different hostnames and merging them would be guessing.
- Trade-off: a site that only works over plain `http` must be entered as `http://...`.
