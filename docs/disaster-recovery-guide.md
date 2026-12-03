# Disaster Recovery Plan Lite — Guide

A starter guide for building and practising a small disaster-recovery plan.
All examples are sample data only.

## 1. Prepare

- List every system your office depends on (file server, email, ERP,
  printers, internet link, backups).
- For each system, note: who owns it, where its backup lives, and its RTO
  and RPO targets.
- Keep one printed copy of the plan off-site (or in a place that survives
  the incident you are planning for).
- Test every backup by restoring it — a backup you have never restored is
  only a hope.

## 2. Detect

- Confirm the incident before declaring a recovery. A slow network is not
  always a disaster; a failed server with no spare often is.
- Declare the recovery, start the clock, and notify the people on the
  contact list in priority order.
- Write down the time, the symptoms, and who was told. Memory fades fast
  during an incident.

## 3. Recover

- Restore systems in the priority order in the checklist — highest
  priority first.
- Verify each system before moving to the next one: can a user log in, can
  a file be opened, does the application start?
- If a step fails, note it and move to the workaround, not to panic.
  Workarounds are part of the plan, not a failure of it.

## 4. Review

- Within a week, hold a short review: what worked, what was slow, what
  was missing.
- Update the checklist, the contacts, and the RTO/RPO targets.
- Schedule the next practice run. Twice a year is a sensible minimum.

## Priority levels

| Priority | Meaning |
| --- | --- |
| High | Business stops without it — recover first |
| Medium | Painful to lose, but work can continue for a day |
| Low | Can wait until the core systems are back |

## Contact list (template)

Keep names, roles, and phone numbers in a separate, access-controlled
place — never in a public repo. The CSV in this repo uses placeholder
roles only (for example, "IT Manager"), never real people.

## Practice drills

A tabletop drill (talk through a scenario for one hour) costs almost
nothing and finds most of the gaps. A full restore drill costs a day and
finds the rest. Do the tabletop drill first, then the restore drill.

## Sample / Demo

All rows, systems, and times in this repo are invented examples for
learning. Nothing here describes a real organisation.
