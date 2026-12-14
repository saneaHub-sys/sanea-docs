---
id: SANEA-PLN-MVP
title: "MVP and content delivery plan, 14-31 December 2026"
version: 1.0.0
status: draft
owner: Alaa
updated: 2026-12-13
---

# MVP and content delivery plan, 14-31 December 2026

The platform MVP (SRS v1.0, Must items) and the content for the holiday programs and the first Round 1 modules are delivered on 31 December 2026. Should items (quizzes, weekly parent report) may move to 20 January 2027 without blocking the holiday programs on 23 January.

## Timeline

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  title MVP and content, 14-31 Dec 2026
  section Decisions
  Builder, product owner, open SRS items :crit, d1, 2026-12-14, 2d
  section Platform
  S0 Repo, API contract, CI, staging    :p0, 2026-12-14, 3d
  S1 RTL shell, accounts, consent       :p1, 2026-12-16, 4d
  S2 Catalog, groups, sessions          :p2, 2026-12-19, 3d
  S3 Enrollment, quote, payment review  :p3, 2026-12-21, 4d
  S4 Lessons, tasks, review, Maker Record :p4, 2026-12-24, 4d
  S5 Certificates, verification         :p5, 2026-12-27, 2d
  S6 Acceptance tests, fixes, release   :crit, p6, 2026-12-29, 3d
  section Content
  Fundamentals 8 lessons                :c1, 2026-12-14, 8d
  Mini Maker Camp 8 sessions            :c2, 2026-12-17, 8d
  Discover L1 12 lessons                :c3, 2026-12-20, 10d
  Load content into the platform        :crit, c4, 2026-12-29, 3d
  section Marketing
  Registration opens                    :milestone, m1, 2026-12-20, 0d
  MVP delivered                         :milestone, m2, 2026-12-31, 0d
```

## Platform slices (SRS requirement IDs)

| Slice | Dates | Scope | Done when |
| --- | --- | --- | --- |
| S0 | 14-16 Dec | Repo, OpenAPI contract for S1-S3, CI, staging server, PostgreSQL | Staging URL works; CI green |
| S1 | 16-19 Dec | AUTH-01-04, CONS-01-03, Arabic RTL shell | AC-01, AC-02, AC-19 pass |
| S2 | 19-21 Dec | CAT-01-03, GRP-01-03, SES-01-03 | Groups with sessions visible in catalog |
| S3 | 21-24 Dec | ENR-01-04, PAY-01-04 | AC-03-08, AC-20, AC-26 pass |
| S4 | 24-27 Dec | LES-01-03, TSK-01-03, MR-01-05 | AC-09, AC-10, AC-21-24, AC-27 pass |
| S5 | 27-28 Dec | CRT-01-03 | AC-14, AC-28 pass |
| S6 | 29-31 Dec | ADM-01-03, NTF-01, RPT-02-03, fixes | All Must acceptance scenarios pass on production |
| Later | by 20 Jan | ASM-01-03, PRG-01-03 quizzes, RPT-01 parent report | AC-11, AC-25 pass |

## Content (owner: Aya)

| Program | Scope by 31 Dec | Needed for | Priority |
| --- | --- | --- | --- |
| Software Engineering Fundamentals | 8 lessons, tasks, rubrics | Holiday, 23 Jan | Must |
| Mini Maker Camp | 8 sessions, kit list | Holiday, 23 Jan | Must |
| SANEA Discover L1 Scratch Foundations | 12 lessons | Round 1, 6 Feb | Must |
| Embedded & IoT S1 | Lessons 1-4 (rest by 31 Jan) | Round 1, 6 Feb | Should |
| Web S1 | Lessons 1-4 (rest by 31 Jan) | Round 1, 6 Feb | Should |

Every lesson is written with the `sanea-curriculum-builder` skill, saved under `content/`, and merged as a revision.

## Risks

| Risk | Response |
| --- | --- |
| 18 days for 6 slices | Must items only; one developer per slice; daily demo on staging |
| No named builder yet | Decide 14-15 Dec; without one, S3-S6 move to January |
| Content volume (28 lessons) | Fundamentals and Camp first; Discover L1 lessons reuse one template |
| Arabic PDF certificates | Test Cairo font in S5 on day one |
