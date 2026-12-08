---
name: repo-teardown
description: Break down a GitHub repository before you fork, run or build on it — what it does, architecture, how to run it, quality and activity, license, security smells, and exactly how it would plug into your stack. Use when you find or fork an interesting repo, or before adopting an open-source tool.
---

# Repo teardown

## 1. Snapshot
Clone shallow (`git clone --depth 1`) into a scratch folder you control. Record: URL, commit, stars, last commit date, open issues/PRs, contributors, release cadence, license.

## 2. Read in this order
README → docs folder → package manifests (package.json, pyproject, Cargo.toml, go.mod) → entry points (main, cli, server) → config/env examples → tests → CI workflows. Note the language, framework, dependencies (count, notable ones), and external services it calls.

## 3. Architecture
A short diagram in text: components, data flow, storage, external APIs, where the AI/agent parts are (prompts, tools, MCP servers). Name the 5 files that matter most.

## 4. Run it (sandboxed)
Follow the README in a container or VM, not on your main machine. Use test keys only. Record exactly what worked, what broke, and the fix. Never paste real secrets into a repo you're testing.

## 5. Judge
- **License**: can you use, modify, sell, or keep changes private? (MIT/Apache permissive; GPL/AGPL copyleft; no license = no rights)
- **Health**: activity, maintainers, issue response time, tests and CI
- **Security smells**: install scripts that download and run code, hard-coded keys, broad permissions, telemetry, unpinned dependencies; run a secrets scan (gitleaks) and a dependency audit (`npm audit` / `pip-audit`)
- **Fit**: what problem it solves for you, what it replaces, the cost to keep it updated

## 6. Integration plan
Adopt as is · fork and patch · borrow the idea only · skip. If adopting: where it runs, how it connects (MCP, API, CLI), what skills or routines it enables (skill-mining), and how you will pull upstream updates (a scheduled fork sync).

## Output
`teardowns/repos/<owner>-<repo>.md` with the sections above and the verdict. Receipt.
