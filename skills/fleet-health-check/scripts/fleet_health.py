#!/usr/bin/env python3
"""Read-only health probe for one machine.

Checks, using registry.json:
  - each registered loopback port: is something listening (TCP connect)?
  - each registered launchd/cron job: does the script it runs exist?
  - each registered log: does its tail show a recent failure (rc!=0, Errno, No such file)?

Prints a summary and exits 0 when healthy, 1 when any check fails.
It never starts, stops or restarts anything.

Usage: fleet_health.py [--registry PATH] [--home DIR] [--json] [--skip-ports]
"""
import argparse
import json
import os
import re
import socket
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REGISTRY = os.path.join(HERE, "..", "registry.json")
FAIL_PAT = re.compile(r"rc=(?!0\b)\d+|Errno|No such file|Traceback|command not found", re.I)


def port_open(host, port, timeout=0.5):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def expand(path, home):
    if home and path.startswith("~/"):
        return os.path.join(home, path[2:])
    return os.path.expanduser(path)


def tail(path, n=20):
    try:
        with open(path, "rb") as fh:
            fh.seek(0, 2)
            size = fh.tell()
            fh.seek(max(0, size - 8192))
            return fh.read().decode("utf-8", "replace").splitlines()[-n:]
    except OSError:
        return None


def run(registry, home=None, skip_ports=False):
    checks = []
    if not skip_ports:
        for svc in registry.get("ports", []):
            ok = port_open(svc.get("host", "127.0.0.1"), int(svc["port"]))
            checks.append({"kind": "port", "name": f"{svc['name']} :{svc['port']}", "ok": ok,
                           "detail": "listening" if ok else "nothing listening"})
    for job in registry.get("jobs", []):
        script = expand(job["script"], home)
        ok = os.path.exists(script)
        checks.append({"kind": "job", "name": job["name"], "ok": ok,
                       "detail": "script present" if ok else "script missing: " + job["script"]})
    for log in registry.get("logs", []):
        lines = tail(expand(log["path"], home))
        if lines is None:
            checks.append({"kind": "log", "name": log["name"], "ok": True, "detail": "no log file"})
            continue
        bad = [l for l in lines if FAIL_PAT.search(l)]
        checks.append({"kind": "log", "name": log["name"], "ok": not bad,
                       "detail": (bad[-1][:160] if bad else "no recent failures")})
    return checks


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--registry", default=DEFAULT_REGISTRY)
    ap.add_argument("--home", default=None, help="Home dir to resolve ~ (default: current user)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--skip-ports", action="store_true", help="Skip port probes (e.g. from a sandbox)")
    a = ap.parse_args(argv)
    with open(a.registry, encoding="utf-8") as fh:
        registry = json.load(fh)
    checks = run(registry, a.home, a.skip_ports)
    failed = [c for c in checks if not c["ok"]]
    if a.json:
        json.dump({"box": registry.get("box"), "checks": checks, "failed": len(failed)}, sys.stdout, indent=2)
        print()
    else:
        for c in checks:
            print(f"[{'ok' if c['ok'] else 'FAIL'}] {c['kind']:<4} {c['name']}: {c['detail']}")
        print(f"\n{len(checks)} checks, {len(failed)} failing")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
