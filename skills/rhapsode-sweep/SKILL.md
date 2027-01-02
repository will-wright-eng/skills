---
name: rhapsode-sweep
description: Review local Git checkouts for commits missing from the Rhapsode project ledger and record inferred status changes. Use when the user asks to sweep, review or catch up Rhapsode projects.
compatibility: Requires Git and the rhap CLI with a running Rhapsode server.
metadata:
  author: will-wright-eng
  category: Auditing
  short-description: Catch the project ledger up with Git
---

# Rhapsode sweep

Run `rhap instructions sweep` and follow its output for the checkouts the user named, or the current checkout if none were named.

If `rhap` is missing or the server is unreachable, say so and stop.
