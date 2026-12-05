# 0006: One endpoint for adding single or multiple monitors

**Date:** 2026-12-05
**Status:** Accepted

## Context
I wanted to add several URLs in one request.

## Options considered
A separate bulk endpoint, or let `POST /monitors` accept either `url` or `urls`.

## Decision
Extend `POST /monitors` so the body has either `url` or `urls`. Sending both or neither is rejected.

## Consequences
- One endpoint is simpler, and existing calls and tests keep working.
- A list is all-or-nothing: if one URL is invalid, nothing is saved.
- Trade-off: the response is an object for `url` and a list for `urls`.
