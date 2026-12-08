# Research

Findings that shape planning. Each entry: date, finding, source, what it means.

Full write-up of the 8 Dec market research: [fresher-hiring-market.md](fresher-hiring-market.md).

## 8 Dec: the total fresher job shortage is structural

- Evidence: ~5M graduates enter the workforce a year, ~2.8M find work; ~55K graduate jobs a year pay ≥ ₹6 lakh; IT services fresher hiring fell from ~600K (FY22) to ~120K (FY25).
- Source: [SWI 2026 via Careers360](https://news.careers360.com/unemployment-rate-40-pc-graduate-no-jobs-salary-employment-state-of-working-india-2026-report-mbbs-btech-fees-women-education-iti/amp), [Avanti Fellows](https://docs.avantifellows.org/analyses/nirf-college-employability/one_pager/), [Xpheno via Business Today](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21).
- Meaning: no product creates these jobs; do not pitch "fixing fresher unemployment".

## 8 Dec: matching and signal are broken, and employers pay to fix them

- Evidence: applicants per job in India ×2 since 2022; 74% of recruiters find hiring harder, over half blame AI-written applications; 42.6% of graduates rated employable; 51% of employers still screen on CGPA.
- Source: [LinkedIn via People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/applicants-per-job-double-in-india-intensifying-job-search-pressure-linkedin-47949), [Storyboard18](https://www.storyboard18.com/digital/ai-generated-job-applications-add-to-hiring-challenges-in-india-report-88724.htm), [Mercer Mettl via ThePrint](https://theprint.in/india/only-42-6-indian-graduates-are-employable-non-technical-skills-creativity-low-mercer-report/2502332), [Unstop Talent Report 2026](https://unstop.com/blog/state-of-campus-hiring-india-report).
- Meaning: the strongest business is a verified skill signal sold to employers (problem A in the write-up).

## 8 Dec: Tier-3 skill is close to Tier-1; access and pay are not

- Evidence: employability Tier 1 48.4% vs Tier 3 43.4%; median B.Tech pay ₹18.7L at top-10 institutes vs ₹5.75L at Tier 3; ~34% of product-company staff in a Blind survey came from Tier-3 colleges.
- Source: [ThePrint](https://theprint.in/india/only-42-6-indian-graduates-are-employable-non-technical-skills-creativity-low-mercer-report/2502332), [Deloitte 2026](https://deloitte.com/in/en/about/press-room/india-s-campus-talent-landscape-pivots-to-skill-based-hiring-as-86-percent-of-employers-adopt-ai-in-recruitment--deloitte-india.html), [People Matters](https://www.peoplematters.in/amp/news/workforce-planning/one-in-three-engineers-at-top-tech-firms-come-from-tier-iii-indian-colleges-46944).
- Meaning: pooled drives for small colleges, paid by colleges and employers (problem B).

## 8 Dec: fresher hiring is moving out of IT services, and AI hits entry roles first

- Evidence: Naukri fresher hiring +15% in Oct 2026, led by non-IT; IT +5%. US payroll data: 22–25-year-olds in AI-exposed jobs ~19% below trend.
- Source: [Naukri JobSpeak Oct 2026](https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-14-in-october-manufacturing-roles-lead/), [Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/).
- Meaning: aim at BFSI, insurance, GCC and AI roles, not IT services volume hiring.

## 8 Dec: scams are near-universal for freshers, but trust alone is hard to charge for

- Evidence: 93% of job seekers met fraudulent offers; 0–2-year candidates meet the most; 46% of Gen Z lost money.
- Source: [Indeed via Business Today](https://www.businesstoday.in/jobs/story/more-than-9-in-10-job-seekers-encounter-fake-job-offers-542006-2026-07-09).
- Meaning: build verification as a feature and student hook, not as the business.

## 8 Dec: who makes money in this market

- Evidence: employer-paid platforms earn (Naukri ₹608 cr in Q4 FY26; Unstop ~₹30 cr FY25 with > ₹20L average enterprise ticket; Instahyre profitable). Seeker- or outcome-paid ones struggle (Apna ₹50 cr loss FY25; Masai's pay-after-placement "flatlined" in the hiring freeze).
- Source: see section 4 of the write-up.
- Meaning: charge employers and colleges; keep students free. nightly's discovery feed is the least chargeable part.

## 28 Nov: few Indian startups use these three job boards

- 274 slugs probed; 12 had India jobs. Name-guessed slugs hit 1 in 215, slugs from real postings 9 in 59.
- Source: `scripts/probe_boards.py`, `data/board_candidates.csv`, PROGRESS.md.
- Meaning: find new boards through real job postings.

## 28 Nov: fresher-level supply is thin

- After adding 12 boards, jobs stating a fitting level: student 32, fresher 71, junior 148. 129 active jobs state no level.
- Source: PROGRESS.md.
- Meaning: adding boards helps less than the job count suggests.

## 28 Nov: open jobs are often old

- Median age 63 days; 62% of active jobs older than 45 days, all still on their boards.
- Source: PROGRESS.md.
- Meaning: age alone does not show that a job is closed.

## 27 Nov: where search quality comes from

- NDCG@10: keyword 0.566, vector 0.574, hybrid 0.640, hybrid + rerank 0.690.
- Source: eval/results.md.

## Open questions

- Which sign-up source brings users who return?
- What do users give as 👎 reasons?
- How slow is a signed-in feed on the live API?
- Would recruiters pay for a reusable fresher skill score, and how much per shortlist or hire?
- Would Tier-2/3 placement cells pay a yearly fee for pooled drives?
- How many applications does a fresher role in India get, and what does a fresher hire cost? (No public figure found.)

## Entry template

### DD Mon: finding in one line

- Evidence:
- Source:
- Meaning:
