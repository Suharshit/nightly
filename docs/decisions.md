# Decisions

Newest first. Add a row when a choice changes behaviour, stack or scope. Numbers come from PROGRESS.md and eval/results.md.

| Date (Nov 2026) | Decision | Why |
| --- | --- | --- |
| 28 | Tests always use the local database (#47) | `DATABASE_URL` points at live data |
| 28 | No 45-day job-age limit; the card states the age (#46) | It would hide 62% of active jobs, including all 3 fresher jobs. Kept in `git stash` |
| 28 | Keep unknown-level jobs, labelled "Level not stated" (#41) | Hiding them cut NDCG@10 on level queries from 0.746 to 0.418 (evidence check applied, rolled back) |
| 27 | No ranking boost for jobs that state a fitting level | Level queries fell from 0.746 to 0.698 with the evidence check applied |
| 27 | Seniority never comes from the LLM; LLM years need evidence in the text (#40) | LLM guesses: seniority accuracy on LLM jobs went 43% to 70% |
| 27 | Typed searches skip freshness and company diversity (#39) | They cost about 0.08 NDCG@10. The feed keeps both |
| 27 | Agent model stays `gpt-oss-120b` | Tool accuracy 86% against 78% for `qwen3.8-27b` |
| 27 | Chat limited to 10 messages per user per rolling 24 hours (#28) | Protects the free Groq quota |
| 27 | API on a ZeroGPU Gradio Space, not Docker | Docker Spaces are paid |
| 27 | Dependabot off; Next 14 advisories left | Owner's choice; the affected features are unused |
| 25 | `gpt-oss` models instead of Llama 3.x | Groq shut the Llama 3.x models down |

The email digest in the BRIEF is not built; "New since yesterday" (#31) replaces it.
