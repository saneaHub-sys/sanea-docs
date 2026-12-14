---
id: SANEA-PLN-MVP
title: "MVP and content delivery plan, December 2026"
version: 1.1.0
status: draft
owner: Alaa
updated: 2026-12-14
---

# MVP and content delivery plan, December 2026

The platform MVP (SRS v1.1, Must items) and the content for the holiday programs and the first Round 1 modules are delivered by the end of December 2026. Should items (quizzes, weekly parent report) may move to Q1 2027.

## Order of work

All slices finish by the end of December 2026. Exact days are set by the builder.

```mermaid
flowchart LR
  D[Decide builder and product owner] --> S0[S0 Repo, API contract, staging]
  S0 --> S1[S1 RTL shell, accounts, consent] --> S2[S2 Catalog, groups, sessions] --> S3[S3 Enrollment, payment review]
  S3 --> S4[S4 Lessons, tasks, Maker Record] --> S5[S5 Certificates] --> S6[S6 Acceptance tests, release]
  C1[Content: Fundamentals, Mini Maker Camp, Discover L1] --> L[Load content] --> S6
```

## Platform slices (SRS requirement IDs)

| Slice | Scope | Done when |
| --- | --- | --- |
| S0 | Repo, OpenAPI contract for S1-S3, CI, staging server, PostgreSQL | Staging URL works; CI green |
| S1 | AUTH-01-04, CONS-01-03, Arabic RTL shell | AC-01, AC-02, AC-19 pass |
| S2 | CAT-01-03, GRP-01-03, SES-01-03 | Groups with sessions visible in catalog |
| S3 | ENR-01-04, PAY-01-04 | AC-03-08, AC-20, AC-26 pass |
| S4 | LES-01-03, TSK-01-03, MR-01-05 | AC-09, AC-10, AC-21-24, AC-27 pass |
| S5 | CRT-01-03 | AC-14, AC-28 pass |
| S6 | ADM-01-03, NTF-01, RPT-02-03, fixes | All Must acceptance scenarios pass on production |
| Q1 2027 | ASM-01-03, PRG-01-03 quizzes, RPT-01 parent report | AC-11, AC-25 pass |

## Content (owner: Aya)

| Program | Scope by end of Dec 2026 | Needed for | Priority |
| --- | --- | --- | --- |
| Software Engineering Fundamentals | 8 lessons, tasks, rubrics | Mid-year holiday, Q1 2027 | Must |
| Mini Maker Camp | 8 sessions, kit list | Mid-year holiday, Q1 2027 | Must |
| SANEA Discover L1 Scratch Foundations | 12 lessons | Round 1, Q1 2027 | Must |
| Embedded & IoT S1 | Lessons 1-4 (rest in Q1 2027) | Round 1, Q1 2027 | Should |
| Web S1 | Lessons 1-4 (rest in Q1 2027) | Round 1, Q1 2027 | Should |

Every lesson is written with the `sanea-curriculum-builder` skill, saved under `content/`, and merged as a revision.

## Risks

| Risk | Response |
| --- | --- |
| Short time for 6 slices | Must items only; one developer per slice; daily demo on staging |
| No named builder yet | Decide first; without one, S3-S6 move to Q1 2027 |
| Content volume (28 lessons) | Fundamentals and Camp first; Discover L1 lessons reuse one template |
| Arabic PDF certificates | Test Cairo font in S5 on day one |
