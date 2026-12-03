# Disaster Recovery Plan Lite

A lightweight, starter disaster-recovery (DR) plan template for a small IT
environment. It covers the essentials — what to recover first, who does what,
and how to practise — without the weight of an enterprise DR framework.

> **Sample / Demo only.** Every entry in this repo is placeholder example
> data. It is a learning template, not a production plan. Adapt it to your
> real systems, test it, and never put real server names, IP addresses, or
> credentials in it.

## What's inside

| File | What it is |
| --- | --- |
| `disaster-recovery-plan-lite.csv` | Recovery checklist template (sample rows) |
| `docs/disaster-recovery-guide.md` | How to use the plan, step by step |
| `docs/diagram.png` | Sample recovery-flow diagram (demo) |
| `scripts/dr-summary.py` | Starter script: summarise the checklist |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `disaster-recovery-plan-lite.csv` and fill in your own systems,
   recovery targets, and owners. Keep the sample rows as a format reference
   or delete them.
2. Read `docs/disaster-recovery-guide.md` and work through the four phases:
   prepare, detect, recover, review.
3. Run the summary script to see the state of your plan at a glance:

   ```bash
   python3 scripts/dr-summary.py disaster-recovery-plan-lite.csv
   python3 scripts/dr-summary.py disaster-recovery-plan-lite.csv --as-of 2026-12-03
   ```

4. Practise the plan at least twice a year. A plan that has never been
   tested is a guess, not a plan.

## The four phases (in brief)

1. **Prepare** — list critical systems, set RTO/RPO targets, keep backups
   that are actually tested.
2. **Detect** — confirm the incident, declare the recovery, notify people.
3. **Recover** — restore in priority order, verify each system before
   moving on.
4. **Review** — record what worked, what did not, and update the plan.

## RTO and RPO, plainly

- **RTO (Recovery Time Objective):** how long you can afford to be down.
  Example: "email back within 4 hours".
- **RPO (Recovery Point Objective):** how much data you can afford to lose.
  Example: "no more than 1 hour of data".

Set both per system, not one number for everything. A file server and a
payroll system rarely deserve the same target.

## License

MIT — see `LICENSE`.
