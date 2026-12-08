# Fresher hiring in India: is it solvable, and what is worth building?

Research note, 8 Dec 2026. Focus: Indian graduates and freshers (0–2 years), mainly tech and white-collar. Every number has a link; where a source is a company selling into this market, it says so. Numbers from nightly itself come from PROGRESS.md.

## 1. Short answer

Both, and the line between them matters.

- **The total shortage is structural.** India adds about 5 million graduates to the workforce a year, and only about 2.8 million of them find work ([State of Working India 2026, Azim Premji University, via Careers360](https://news.careers360.com/unemployment-rate-40-pc-graduate-no-jobs-salary-employment-state-of-working-india-2026-report-mbbs-btech-fees-women-education-iti/amp)). Only about 55,000 jobs a year pay a new graduate ₹6 lakh or more, against a graduating cohort of 7.78 million ([Avanti Fellows analysis of PLFS and NIRF](https://docs.avantifellows.org/analyses/nirf-college-employability/one_pager/)). IT services fresher hiring fell from about 600,000 in FY22 to about 120,000 in FY25 ([Xpheno via Business Today, Mar 2026](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21)). No app creates those missing jobs, and AI is pushing the same way (section 2.4).
- **Inside that shortage, matching is badly broken, and that part is solvable.** Applicants per job in India have more than doubled since 2022, yet 74% of recruiters say finding qualified people got harder, and more than half of them blame AI-written applications ([LinkedIn via People Matters, Jan 2026](https://www.peoplematters.in/news/recruiting-and-onboarding/applicants-per-job-double-in-india-intensifying-job-search-pressure-linkedin-47949); [Storyboard18](https://www.storyboard18.com/digital/ai-generated-job-applications-add-to-hiring-challenges-in-india-report-88724.htm)). Too many applicants and too few hireable ones at the same time means employers cannot see who is good. That is a signal problem, and employers pay to solve it.

So a startup should not promise to "fix fresher unemployment". It can sell **cheaper, more trusted ways for employers to find the hireable share of graduates**, especially outside the top colleges and outside IT services, where hiring is still growing.

## 2. The data

### 2.1 Supply: graduates

| Measure | Number | Source |
| --- | --- | --- |
| Graduates entering the workforce per year (2004-05 to 2023) | ~5 million; ~2.8 million find work | [SWI 2026 via Careers360](https://news.careers360.com/unemployment-rate-40-pc-graduate-no-jobs-salary-employment-state-of-working-india-2026-report-mbbs-btech-fees-women-education-iti/amp) |
| Unemployed graduates aged 20–29 (2023) | 11 million of 63 million | same |
| Unemployment, graduates aged 15–25 / 25–29 | ~40% / ~20% | same |
| Graduate unemployment, all ages (PLFS 2025) | 11%, vs 3.1% national; 85% of unemployed graduates are under 30 | [Data for India](https://www.dataforindia.com/graduate-employment/) |
| Engineering graduates per year | ~1.5 million (TeamLease estimate); ~785,000 by Avanti's count | [ThePrint, Mar 2025](https://theprint.in/india/education/indias-engineering-courses-are-losing-their-sheen-low-enrolment-placement-rates-present-grim-picture/2538476); [Avanti](https://docs.avantifellows.org/analyses/nirf-college-employability/one_pager/) |
| AICTE UG engineering placements, 2019-20 to 2022-23 | 1.64 of 3.43 million placed (47.7%) | [ThePrint](https://theprint.in/india/education/indias-engineering-courses-are-losing-their-sheen-low-enrolment-placement-rates-present-grim-picture/2538476) |

### 2.2 Demand: entry-level openings

| Measure | Number | Source |
| --- | --- | --- |
| IT services fresher hiring | ~600,000 (FY22) → ~120,000 (FY25), −80% | [Xpheno via Business Today](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21) |
| Wipro FY26 fresher guidance | cut to 7,500–8,000 from 10,000; Infosys holds 20,000 | same |
| Graduate jobs paying ≥ ₹6 lakh a year | ~55,108 nationally; ranked colleges claim 83,764 (1.5×) | [Avanti](https://docs.avantifellows.org/analyses/nirf-college-employability/one_pager/) |
| Engineering grads earning ≥ ₹6 lakh | 4.42% | same |
| Naukri fresher hiring, Oct 2026 | +15% year on year; growth led by non-IT (BPO +17%, BFSI +16%, auto +36%); IT +5% | [Naukri JobSpeak Oct 2026](https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-14-in-october-manufacturing-roles-lead/) |
| Indeed software postings | −12.3% over three months to May 2026 | [People Matters, Jun 2026](https://www.peoplematters.in/news/recruiting-and-onboarding/software-job-postings-fall-123percent-as-ai-reshapes-tech-hiring-in-india-indeed-50486) |
| Campus hiring budgets | +19% (257 organisations, 505 campuses) | [Deloitte Campus Workforce Trends 2026](https://deloitte.com/in/en/about/press-room/india-s-campus-talent-landscape-pivots-to-skill-based-hiring-as-86-percent-of-employers-adopt-ai-in-recruitment--deloitte-india.html) |

Read together: fresher demand is shifting, not only shrinking. IT services is the part that collapsed; BFSI, insurance, GCCs, manufacturing and AI roles are where entry hiring grows.

### 2.3 Employability and signal

| Measure | Number | Source |
| --- | --- | --- |
| Graduates rated employable (Mercer Mettl, 1M+ students, 2,700 campuses) | 42.6% (2024), down from 44.3%; Tier 1 48.4%, Tier 2 46.1%, Tier 3 43.4% | [ThePrint, Feb 2025](https://theprint.in/india/only-42-6-indian-graduates-are-employable-non-technical-skills-creativity-low-mercer-report/2502332) |
| India Skills Report 2026 (Wheebox; 1 lakh test-takers, 1,000+ employers) | 56.35% overall; CS 80%, IT 78%, MBA 72.8%, arts 55.6% | [Careers360](https://news.careers360.com/india-skills-report-2026-cs-computer-science-it-engineer-top-jobs-mba-employment-decline-ai-ml-bfsi-fmcg-pharma-women-hiring) |
| Recruiters who say qualified talent is harder to find | 74%; over half of them blame AI-generated applications | [LinkedIn via People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/applicants-per-job-double-in-india-intensifying-job-search-pressure-linkedin-47949); [Storyboard18](https://www.storyboard18.com/digital/ai-generated-job-applications-add-to-hiring-challenges-in-india-report-88724.htm) |
| Employers fully skills-first / still screening on CGPA | 21% / 51% | [Unstop Talent Report 2026](https://unstop.com/blog/state-of-campus-hiring-india-report) (Unstop sells campus hiring) |
| Employers using AI to screen resumes | 72% | [Deloitte 2026](https://deloitte.com/in/en/about/press-room/india-s-campus-talent-landscape-pivots-to-skill-based-hiring-as-86-percent-of-employers-adopt-ai-in-recruitment--deloitte-india.html) |
| Tier-3 share among tech/finance professionals (Blind, 1,602 people) | 25% overall; ~34% at product companies; 59% of Tier-3 say college name carried little weight | [People Matters, Oct 2025](https://www.peoplematters.in/amp/news/workforce-planning/one-in-three-engineers-at-top-tech-firms-come-from-tier-iii-indian-colleges-46944) |
| NIRF self-reported engineering placement vs PLFS formal work | 70.8% claimed vs 52.6% in formal work (ages 21–34) | [Avanti Fellows](https://docs.avantifellows.org/analyses/employability/) |

The employability scores only differ by ~5 points between Tier 1 and Tier 3, while median B.Tech pay is ₹18.7 lakh at top-10 institutes and ₹5.75 lakh at Tier 3 ([Deloitte 2026](https://deloitte.com/in/en/about/press-room/india-s-campus-talent-landscape-pivots-to-skill-based-hiring-as-86-percent-of-employers-adopt-ai-in-recruitment--deloitte-india.html)). Skill gaps are similar; access and brand are not. That gap is the opening for a better signal.

### 2.4 AI's effect on entry roles

- US payroll data (ADP): employment of 22–25-year-olds in the most AI-exposed jobs is about 19% below where it would be had it tracked less-exposed peers; experienced workers show no such gap; the gap widened through June 2026 ([Stanford Digital Economy Lab, "Canaries in the Coal Mine", rev. Aug 2026](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/)).
- In India, early AI deployments are expected to hit testing, support and basic programming first, which are the classic fresher roles in IT services ([Business Today, Mar 2026](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21)).
- At the same time AI/ML postings grew 32% in Oct 2026 ([Naukri JobSpeak](https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-14-in-october-manufacturing-roles-lead/)).

Meaning: waiting will not fix the IT-services fresher pipeline. The old model (hire thousands, train them, bench them) is shrinking for good.

### 2.5 Trust

- 93% of Indian job seekers met suspicious or fraudulent job offers; 51% cannot tell a real recruiter from a scammer; people with 0–2 years of experience and Gen Z meet more scams, and 46% of Gen Z say they lost money ([Indeed via Business Today, Jul 2026](https://www.businesstoday.in/jobs/story/more-than-9-in-10-job-seekers-encounter-fake-job-offers-542006-2026-07-09)).
- Colleges inflate placement claims: ranked colleges claim 1.5–1.8× the ₹6 lakh jobs that exist nationally ([Avanti](https://docs.avantifellows.org/analyses/nirf-college-employability/one_pager/)).

### 2.6 What nightly's own data adds

- Of 2,068 active jobs from 120 Greenhouse/Lever/Ashby boards, only 71 state a fresher-fitting level and 32 a student level (PROGRESS.md, 28 Nov).
- Name-guessed Indian startups almost never use these boards: 1 hit in 215 slugs (`scripts/probe_boards.py`).
- Meaning: public ATS boards are a thin source of Indian fresher jobs. Discovery on this data alone will not reach most fresher openings.

## 3. Sub-problems: which a product can solve, and who pays

| Sub-problem | Evidence | Solvable by a product? | Who pays | Verdict |
| --- | --- | --- | --- | --- |
| Too few good entry jobs | 55K jobs ≥ ₹6L vs 7.78M grads; IT fresher hiring −80% | No | — | Structural. Do not build for it |
| Employers cannot tell who is good (signal) | Applicants ×2, 74% of recruiters struggle, AI-written resumes, 51% still use CGPA | Yes: work-sample tests, verified projects, reusable scores | Employers (Unstop averages > ₹20 lakh a year per enterprise) | **Strongest** |
| Recruiter screening cost | 72% already use AI resume screening; half say fakes slow hiring | Yes, but crowded (ATS vendors, Mettl, HirePro) | Employers | Real pain; compete on signal, not on another ATS |
| Tier-2/3 access | Tier-3 employability close to Tier 1, pay a third; recruiters visit few small campuses; Infosys adding regional drives | Yes: pooled virtual drives, shared assessment across many colleges | Colleges (placement % feeds NIRF and admissions) and employers per hire | **Strong** |
| Skills gap | 42.6–56% employable | Partly: training works for some | Students or employers | Crowded edtech; pay-after-placement broke in the hiring freeze (Masai) |
| Scams and fake jobs | 93% met scams; 0–2 years hit most | Yes: verified recruiters and jobs | Hard: students will not pay; employers might pay for a badge | Good feature and trust wedge, weak business alone |
| Ghost or stale listings | nightly: median active job is 63 days old and still listed | Partly: show age and status | Nobody pays directly | Feature, not a company |
| Discovery (finding real openings) | nightly: few fresher jobs on public ATS boards | Partly | Students do not pay; employers pay for reach | Commodity; Naukri has 75% of traffic |
| Inflated college placement data | 1.5–1.8× over-claims; NIRF figures unaudited | Yes: verified outcomes | Parents and students choosing colleges, or regulators | Interesting, slow to sell |

## 4. Existing players

| Player | Model, who pays | Numbers | Why it works or struggles |
| --- | --- | --- | --- |
| Naukri (Info Edge) | Employers pay for database access and postings | Recruitment revenue ₹608 cr in Q4 FY26, +12%; >75% traffic share ([YourStory, May 2026](https://yourstory.com/2026/05/info-edges-investment-bets-power-profit-surge-core-recruitment-business-holds-firm)) | Network effect on the employer side. Built for experienced hires; freshers are one more resume in the pile |
| LinkedIn | Employers (recruiter seats, job slots) and premium users | Applicants per job in India ×2 since 2022 | Reach without signal: easy apply plus AI resumes flood recruiters |
| Internshala | Employers and paid student trainings | ~₹44 cr revenue FY25, +19.5% ([Inc42](https://inc42.com/company/internshala/)) | Owns internships, the first rung. Revenue is small next to its reach |
| Unstop | B2B SaaS: enterprises pay per year or per candidate; students free | ~28M users, ~₹30 cr FY25, 150+ enterprise customers, average ticket > ₹20 lakh ([YourStory](https://yourstory.com/2025/12/unstopai-is-building-indias-largest-early-talent-hiring-engine)) | Competitions and hackathons give employers a signal and employer branding. Closest to problem 1 below |
| Apna | Employers, mostly blue-collar | Revenue ₹122 cr FY25 (−4%), loss ₹50 cr; about half the revenue is software services to its holding company ([Inc42, Oct 2025](https://inc42.com/?p=535991)) | Huge seeker base (5.9 cr claimed) but hard to monetise; unicorn in 2021 |
| Instahyre | Employers subscribe; candidates free | ₹18.9 cr FY25, profitable ([Indian Startup Times](https://www.indianstartuptimes.com/startup-deep-dive/instahyre-deep-dive/)) | Small, profitable, curated; focused on experienced tech hires, not freshers |
| Wellfound (AngelList Talent) | Startups post; recruiting fees | No India numbers found | Startup-only; few Indian fresher roles |
| Masai School | Was pay-after-placement; now prepaid courses and tiered placement fees | ~₹100 cr FY25; FY24 loss ₹42 cr; "nearly 80% of the core placement business flatlined" in the hiring freeze ([Inc42, Aug 2025](https://inc42.com/startups/masai-school-tactical-shift-trebles-topline-100-crore-revenue)) | Shows the risk of revenue tied to placement during a freeze |
| Superset | Colleges pay for placement-cell software; employers recruit through it | No numbers found | Sells to placement cells; proves colleges buy software |
| Handshake (US analogue) | Universities ~$8K a year, employers $15K+ a year, students free | Core recruiting revenue $180M (2023) → $190M (2024), then a pivot to AI-training data near $1B gross ([Sacra](https://sacra.com/research/handshake)) | Three-sided model worked, but growth stalled; the student network turned out to be worth more as labour for AI labs |
| Hirect | Chat-first startup hiring | Laid off 40% in 2022 ([Inc42](https://inc42.com/?p=370142)) | Another job board without a moat |

Pattern: platforms that charge **employers** for **signal or reach** make money (Naukri, Unstop, Instahyre). Platforms that try to earn from **job seekers** or from **placement outcomes** struggle (Apna, Masai's pay-after-placement).

## 5. The strongest startup problem statements

### A. Employers cannot find the hireable freshers in a flood of AI-written applications

- **Problem:** Applicants per job doubled since 2022, 74% of recruiters find hiring harder, over half blame AI-generated applications, and 51% still screen on CGPA. Mettl rates 42.6% of graduates employable, so roughly half of applicants are hireable but look the same on paper.
- **Product:** role-specific work samples (a short task for an SDE, analyst, support or sales role), proctored and scored, giving a verified profile the student reuses across employers. Employers get a ranked shortlist instead of 500 resumes.
- **Who pays:** employers, per shortlist or per hire, or a yearly subscription. Students free.
- **Proof people pay:** Unstop averages above ₹20 lakh a year per enterprise customer; Naukri earns ₹600 cr a quarter from employers.
- **Wedge:** the roles where fresher hiring is growing and campus drives are rare: BFSI, insurance, GCCs, AI/ML, and startups with no campus team.
- **Risk:** Unstop, Mettl, HackerEarth and TCS NQT already sell tests. The edge must be a reusable, cross-employer score plus better shortlists, not a test library.

### B. Good students at Tier-2/3 colleges never meet the employers who would hire them

- **Problem:** Tier-3 employability (43.4%) is close to Tier 1 (48.4%), yet median B.Tech pay is ₹5.75 lakh versus ₹18.7 lakh. A quarter of tech and finance professionals in the Blind survey came from Tier-3 colleges, about a third at product companies, so they can do the work once they get in. Employers send campus teams to few small colleges; each visit has a fixed cost (no public figure found).
- **Product:** pooled virtual hiring drives across many small colleges, with the same assessment as A, so one employer reaches 50 colleges in one drive.
- **Who pays:** colleges (a yearly fee; placement rates drive NIRF rank and admissions) and employers (per hire).
- **Proof people pay:** Handshake charges US universities about $8K a year; Superset sells placement software to Indian colleges.
- **Risk:** college sales cycles are slow, and some colleges inflate numbers rather than improve them.

### C. Freshers cannot trust what they see: scams, fake recruiters, stale and ghost jobs

- **Problem:** 93% of job seekers met fraudulent offers; 0–2-year candidates meet the most; 46% of Gen Z say they lost money. nightly sees long-open listings (median 63 days).
- **Product:** verified recruiters and employers, job status and age, scam reporting.
- **Who pays:** weak. Students will not pay; employers might pay for a verified badge. Best as the trust layer of A or B, or as the student-facing hook that brings users to them.

**Ranking:** A first (clear payer, large pain, evidence from both sides), B second (clear payers, slower sales, strong social story), C as a feature.

## 6. Pitch-ready summary

> India produces about 5 million graduates a year, and fewer than 3 million find work. We cannot create jobs, but we can fix how the jobs that exist get filled. Since 2022, applications per job in India have doubled, and 74% of recruiters say finding qualified people got harder, and over half of them blame AI-written applications that all look the same. Meanwhile Tier-3 graduates score almost as well as Tier-1 graduates on employability tests, yet their median starting pay is under a third of what top-10 institute graduates get.
>
> We give employers a verified, role-specific skill score for every fresher, earned once and reused across employers, and pooled hiring drives that reach hundreds of small colleges at once. Students use it free. Employers pay per shortlist or per hire, and colleges pay a yearly fee to get their students in front of them. Employers already pay for this kind of signal: Unstop averages over ₹20 lakh a year per enterprise customer, and Naukri earns ₹600 crore a quarter from recruiters. We start with the roles where fresher hiring is growing (BFSI, insurance, GCCs, AI) rather than IT services, where it fell 80%.

Say plainly in any pitch: the aggregate shortage is structural; this business makes hiring cheaper and fairer within it.

## 7. Where nightly fits

- nightly today solves discovery, which section 3 rates the hardest to charge for, and its source (public ATS boards) holds few Indian fresher jobs.
- It is still useful as the student-facing front end: it gathers resumes, preferences and like/dislike signals that problem A needs.
- Before building toward A or B, validate with people, not more desk research (tasks in `docs/plan.md`).

## 8. Gaps in this research

- No reliable public figure for applications per fresher role in India, recruiter cost per fresher hire, or campus visit cost.
- No India numbers for Wellfound or Superset.
- LinkedIn's "applicants per job doubled" gives no sample or method.
- Several sources sell into this market (Unstop, Mettl, Wheebox, FACE Prep); treat their numbers as directional.
