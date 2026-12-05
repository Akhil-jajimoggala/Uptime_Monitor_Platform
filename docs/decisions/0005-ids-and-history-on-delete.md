# 0005: Don't reuse ids, and delete history with the monitor

**Date:** 2026-11-13
**Status:** Accepted

## Context
After deleting a monitor, the remaining ids don't shift, and I needed to decide what happens to its check history.

## Options considered
Reuse or renumber ids, keep orphaned history, or delete the history together with the monitor.

## Decision
Use Postgres `SERIAL` ids, which only count up. The `checks` table references `monitors` with `ON DELETE CASCADE`, so deleting a monitor removes its history.

## Consequences
- Not reusing ids stops old history being attached to a different site.
- Cascade delete keeps the database consistent, with no orphaned rows.
- Trade-off: deleting a monitor permanently loses its history.
