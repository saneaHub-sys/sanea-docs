---
id: SANEA-FND
title: "SANEA Foundation"
version: 1.1.0
status: archived
owner: Alaa
updated: 2026-12-14
live_doc: https://claude.ai/artifact/5bQxVho1fnfmN1ytbo68rF
---

# SANEA Foundation

Replaced by the [SANEA master document](master.md) on 14 December 2026.

SANEA turns Egyptians aged 10–19 into builders: students make real projects in live groups, and each skill is proven by evidence in the Maker Record.

## Identity

| Item | Statement |
| --- | --- |
| Name | SANEA \| صانع (the only name; SANA3, SANE3, Gen Z Coders retired) |
| Tagline | Learn by Building \| نتعلم لنصنع |
| Vision | Every Egyptian aged 10–19 can build real technology. |
| Mission | Turn learners into builders through projects, engineering habits and proof of skill. |
| Promise to parents | Every month your child ships a working project and you see the evidence. |
| Colours | Navy #022D6D, orange #FE7C15 |

**Values**

- Build first: every concept starts from a working project.
- Proof over claims: skills count only with evidence.
- Honest guidance: we record how much help each piece of work needed.
- Safe by default: child data, consent and online conduct are protected.

## Who we serve and who pays

The parent pays; the student and parent choose together. Schools (B2B) are planned for 2028.

| Segment | Age | Need | Entry program |
| --- | --- | --- | --- |
| Young makers | 10–13 | Creative coding, first robots, first AI | SANEA Discover |
| Teen builders | 14–19 | Real engineering skills and a portfolio | Software Engineering Fundamentals |
| Parents (payer) | — | Visible progress, safety, fair price | Weekly WhatsApp report |
| Schools (2028) | — | Programming & AI subject support | Not offered in 2027 |

Reach: online across Egypt; live groups in Greater Cairo and Monufia.

## Programs 2027

Six offers on one path: Discover for ages 10–13; Fundamentals as the common start at 14, then one of three tracks.

| Program | Age | Length | Structure | Price (EGP / month) |
| --- | --- | --- | --- | --- |
| SANEA Discover | 10–13 | 18 months | 6 levels × 12 sessions | 600 → 950 by level |
| Software Engineering Fundamentals (JavaScript) | 14–19 | 8 sessions × 3 h | 1 block | To set |
| SANEA Embedded & IoT | 14–19 | 9 months | 3 semesters × 12 weeks | 1,000 / 1,200 / 1,300 |
| SANEA Web (Node.js) | 14–19 | 9 months | 3 semesters × 12 weeks | To set |
| SANEA AI (Nile AI Builders) | 14–19 | To design | 3 semesters × 12 weeks | To set |
| Mini Maker Camp (holiday) | 10–13 | 8 sessions × 2.5 h | 1 block | To set |

- Session: 2 hours, groups of 10–12.
- Entry at 14+: Fundamentals or a placement test.
- Kits: student-owned, from a partner supplier on a SANEA list; not in tuition.
- Retired: Baccalaureate program, WebCraft, Smart Systems, Young Builders.

## How we teach

Students build first and learn the theory when the build needs it; every finished build becomes evidence.

```mermaid
flowchart LR
  A[Challenge] --> B[Build v1] --> C[Curiosity] --> D[Just-in-time knowledge]
  D --> E[Build v2] --> F[Engineering reflection] --> G[Present]
  G -- next mission --> A
  G -. evidence .-> MR[(Maker Record)]
```

**Maker Record | سجل الصانع** is the student's verified evidence of skill. Each entry links to a build, is scored on Function, Understanding, Iteration and Communication, and carries a guidance level: Fully guided, Prompted, Coached or Independent.

| Domain | Core question |
| --- | --- |
| Problem Solving | Can the student break down a problem? |
| Design | Can the student design a reasonable solution? |
| Building | Can the student turn ideas into working features? |
| Debugging & Testing | Can the student find problems and verify fixes? |
| Technical Decision-Making | Can the student choose and defend an approach? |
| Product Thinking | Can the student think about users and value? |
| Communication & Collaboration | Can the student explain, present and work with others? |

Main measure: **Maker Score | مؤشر الصانع**, the number of approved Maker Record entries per active student per month.

## Delivery and locations

Every class is live; the platform carries the material, tasks and evidence between sessions.

| Mode | Where | Hardware approach |
| --- | --- | --- |
| Online live | All Egypt (Zoom) | Wokwi simulator, own kit later |
| In person | Greater Cairo, Monufia | Kits in class |
| Hybrid | Greater Cairo, Monufia | Online theory, monthly in-person build day |
| Workshops | Greater Cairo, Monufia, online | Single-day builds, holiday camps |

The online price is about 15% below in person.

## Pricing and business model

Revenue is tuition, sold by module and paid in monthly instalments.

- Module price = 3 × monthly price. A semester = the sum of its modules. A whole program may carry a discount.
- Upgrades credit what was already paid; no student pays twice for the same module.
- Payment: InstaPay, Vodafone Cash or bank transfer; proof uploaded and approved by Operations. A card gateway comes in phase 2.
- Other revenue: holiday camps and workshops; a kit referral margin from the partner supplier.
- Main cost: instructor pay. Rate and model (per session, per student or salary) are open.

## Team and roles

Three founders run SANEA; instructors are hired per group.

| Person | Company role | Equity | Platform role |
| --- | --- | --- | --- |
| Alaa | Founder & CEO; teaching operations, safety | 50% | Admin, Operations Manager |
| Aya | Educational content and practical experience design | 25% (12-month vesting) | Program Lead |
| Salah | Marketing, sales, PR | 25% (12-month vesting) | None (CRM and WhatsApp side) |
| Instructors | Teach groups, review evidence | — | Instructor, Co-Instructor |

Open: who builds the platform and who owns product decisions; instructor recruitment and certification.

## Platform

The SANEA platform supports live classes; it is not a video library. The MVP and the first module content are delivered on 31 December 2026; the holiday programs (23 January – 4 February) run on the platform, and Round 1 starts 6 February 2027.

| Release | Scope |
| --- | --- |
| MVP (31 Dec 2026) | Registration with parent consent, catalog, module enrollment, manual payment review, lessons and sessions, tasks and reviews, Maker Record evidence, quizzes, certificates with verification, Zoom links, Arabic RTL |
| Phase 2 | AI Build Coach, XP and badges, parent portal, card payments, embedded Zoom |
| Phase 3 | Curriculum Studio (standards-mapped authoring), school accounts |

Stack: React + Vite; Node.js backend (Express or NestJS), PostgreSQL, S3-compatible storage, Bunny or Vimeo for recordings. Details are in the Product Brief and SRS.

## 2027 targets and KPIs

Target: 300 paying students by 30 June 2027.

| KPI | Definition | Target by June 2027 |
| --- | --- | --- |
| Maker Score \| مؤشر الصانع | Approved Maker Record evidence per active student per month | ≥ 2 |
| Paying students | Students with an approved enrollment that month | 300 |
| Module completion | Students who finish the module they started | ≥ 80% |
| Renewal | Students who enroll in the next module | ≥ 70% |
| Lead to paid | WhatsApp leads that pay within 30 days | ≥ 20% |
| Parent satisfaction | Survey score at module end | ≥ 4.5 / 5 |
| Payment review time | Proof upload to decision | ≤ 24 h |

## Decisions and open items

Decided on 13 December 2026: the name SANEA, the Maker Record (replacing the Student Passport), JavaScript for Fundamentals, Nile AI Builders as the AI track, live-first platform, module pricing, manual payment, AI coach in phase 2.

**Open**

- [ ] Legal entity: status and registered name
- [ ] Instructor pay model and rate
- [ ] Prices for Fundamentals, Web, AI track and Mini Maker Camp
- [ ] Funding: amount and use, or bootstrapped
- [ ] Platform builder and product owner
- [ ] Kit partner supplier
- [ ] Hybrid format: frequency of in-person days
- [ ] AI track curriculum (14–19)
