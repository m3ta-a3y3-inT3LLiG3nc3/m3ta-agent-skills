---
name: fleet-health-check
description: Check one machine (local ports, scheduled jobs, logs) against a registry file and report what is down. Read-only. Use for "is everything running?", before a build or demo, or on a nightly schedule.
---

# Fleet health check

Use when someone asks "is everything running?", before a build or demo, or on a nightly schedule.

1. First run only: copy `registry.example.json` to `registry.json` and list what should run on this machine (ports, launchd/cron scripts, logs). Keep one registry per machine.
2. Run `python3 scripts/fleet_health.py` (or `--registry PATH` for another machine's file; `--json` for machine output; `--skip-ports` from a sandbox).
3. Read the output. `FAIL job` means a launchd or cron entry runs a script that no longer exists. `FAIL log` shows the last failure line. `FAIL port` means nothing is listening.
4. Report one line per failing check plus the exact command to inspect it. Do not restart, unload or edit anything: fixes need a human yes.
5. If a port, job or log is missing from the registry, propose adding it to the registry rather than editing the machine.

The exit code is 1 when anything fails, so a scheduler can alert on it.
