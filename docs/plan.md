# Plan

Last updated: Sat 28 Nov 2026. Ship deadline: **Sun 29 Nov 2026, 11:59 pm IST** ([BRIEF](BRIEF.md)).

## Definition of done

Status is taken from README.md, PROGRESS.md and eval/results.md.

| # | Check | Status |
| --- | --- | --- |
| 1 | Public URL works on a phone, whole flow | Live; owner checked feed and chat. A full run by another person is not recorded |
| 2 | At least 1,500 active jobs from 100+ companies, refreshed unattended | 2,068 jobs, 120 boards (28 Nov, manual run). Confirm a scheduled run |
| 3 | Eval table: search, agent, extraction | Done |
| 4 | At least 30 real users with usage logged | Latest recorded count is 0 (Fri 27). Check the stats view |
| 5 | README: architecture, evals, usage numbers, demo video, run steps; public repo | Usage numbers and video missing |

## Next, in order

- [ ] Soft launch to friends with `?ref=wa_group`
- [ ] Check that the 02:00 IST ingest ran on its own
- [ ] Launch posts: WhatsApp groups (`?ref=wa_group`), LinkedIn (`?ref=linkedin`)
- [ ] Fix bugs users report
- [ ] Add usage numbers from the stats view to README
- [ ] Record the 2-minute demo video and link it
- [ ] Fill the resume bullets from eval/results.md and the stats view; update the Elip application

## Known issues

- `docker-compose.yml` does not mount `db/migrations/005_bug_reports.sql`
- README.md has the `user-flow:end` marker twice
- `.claude/launch.json`: `api-supabase` runs a script in a temporary session folder
- Agent: 9 of 36 eval turns miss on tool or arguments (PROGRESS, Fri 27)
- Search p95 was above the 1.5 s target from the laptop; signed-in timing not measured live

## Later

- Email digest (cut from this week)
- WhatsApp or Telegram adapter (BRIEF, stretch goal)
- More board slugs taken from real job postings
