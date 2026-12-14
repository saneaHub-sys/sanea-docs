---
id: SANEA-MASTER
title: "SANEA master document"
version: 1.1.0
status: approved
owner: Alaa
updated: 2026-12-14
live_doc: https://claude.ai/artifact/83LC5ZQA477JiArjsHUDED
---

# SANEA master document

SANEA | صانع teaches Egyptians aged 10–19 to build real technology in live groups, and proves each skill with evidence in the Maker Record.

## 1. Identity

| Item | Statement |
| --- | --- |
| Name | SANEA \| صانع |
| Tagline | Learn by Building \| نتعلم لنصنع |
| Vision | Every Egyptian aged 10–19 can build real technology. |
| Mission | Turn learners into builders through projects, engineering habits and proof of skill. |
| Parent promise | Every month your child ships a working project, and you see the evidence. |
| Who pays | The parent. Student and parent choose together. |
| Where | Online across Egypt; in person or hybrid in Greater Cairo and Monufia |
| Colours | Navy #022D6D, orange #FE7C15 |

**Values**: build first · proof over claims · honest guidance · safe by default.

## 2. Program pathway

Workshops open two doors: Discover for ages 10–13 and Fundamentals for ages 14–19. Fundamentals leads to one of three tracks.

```mermaid
flowchart LR
  T[Free tasters, 90 min] --> C["Mini Maker Camp (10-13, holiday)"]
  T --> F["Fundamentals (14-19, JavaScript)"]
  C --> D["SANEA Discover (10-13): L1 Scratch, L2 Advanced Scratch, L3 AI models, L4 Mobile + AI, L5 Web + AI, L6 Robotics + AI"]
  D -- at 14 --> F
  F --> W["Web (Node.js) S1-S3"]
  F --> E["Embedded and IoT S1-S3"]
  F --> A["AI (Nile AI Builders) S1-S3"]
  W --> O["Maker Record + certificates, Demo Day each module"]
  E --> O
  A --> O
```

Discover graduates join at 14 through Fundamentals, or go straight into Embedded & IoT S1 after a placement test.

## 3. Programs

| Program | Age | Format | Students build | Price (EGP) |
| --- | --- | --- | --- | --- |
| Discover L1 Scratch Foundations | 10–13 | 12 × 2 h | Games and stories | 600 / month |
| Discover L2 Advanced Scratch | 10–13 | 12 × 2 h | Larger games with logic | 650 / month |
| Discover L3 AI Model Explorer | 10–13 | 12 × 2 h | Trained image and sound models | 750 / month |
| Discover L4 Mobile + AI | 10–13 | 12 × 2 h | Phone apps with AI | 800 / month |
| Discover L5 Web + AI | 10–13 | 12 × 2 h | No-code websites with AI | 800 / month |
| Discover L6 Robotics + AI + Mobile | 10–13 | 12 × 2 h | AI Waste Classifier robot | 950 / month |
| Software Engineering Fundamentals | 14–19 | 8 × 3 h | A small JavaScript product on GitHub | 2,400–3,000 total (suggested) |
| Embedded & IoT S1 / S2 / S3 | 14–19 | 12 weeks each | Circuits, embedded devices, IoT products | 1,000 / 1,200 / 1,300 per month |
| Web (Node.js) S1–S3 | 14–19 | 12 weeks each | Full-stack web apps | To set |
| AI (Nile AI Builders) S1–S3 | 14–19 | 12 weeks each | To design | To set |

Groups: 10–12 students. Kits are owned by the student and not included in the price.

## 4. Workshop types

Workshops are the entry door: a short, finished build that leads into a program.

| Type | Age | Length | Mode | Ends with | Leads into | Price |
| --- | --- | --- | --- | --- | --- | --- |
| Mini Maker Camp (holiday) | 10–13 | 8 × 2.5 h | Online; in person in Greater Cairo, Monufia | Scratch game with an AI feature, shown to parents | Discover L1 | 1,500–1,800 (suggested) |
| Fundamentals (holiday) | 14–19 | 8 × 3 h | Online; hybrid in Greater Cairo, Monufia | Product on GitHub + path recommendation | Web, Embedded & IoT, AI | 2,400–3,000 (suggested) |
| Free taster: first website with Node.js | 14–19 | 90 min | Online | A page running on the student's laptop | Web | Free |
| Free taster: Arduino in 90 minutes (Wokwi) | 12–19 | 90 min | Online | A smart light reacting to a sensor | Embedded & IoT | Free |
| Free taster: teach a computer to see | 10–13 + parent | 90 min | Online | A trained image model | Discover | Free |
| Free taster: from idea to ISEF project | 14–19 | 90 min | Online | One-page project plan | Fundamentals | Free |
| Build day (hybrid groups) | 10–19 | One day | In person | Kit build finished in class | Current module | Included |
| Demo Day | All | End of each module | Online and in person | Student presentation to parents | Next module | Included |

## 5. Student and parent journey

The parent pays and watches progress; the student builds and earns evidence. Both see the same six stages.

```mermaid
flowchart TB
  subgraph Parent
    direction TB
    P1[Sees a build video or alumni story] --> P2[Messages WhatsApp: program word] --> P3[Gives consent, uploads payment] --> P4[Gets the weekly progress report] --> P5[Watches Demo Day, sees evidence] --> P6[Renews; holiday fee is credited]
  end
  subgraph Student
    direction TB
    S1[Joins a free 90-minute taster] --> S2["Placement chat (14+: short test)"] --> S3[Gets an account and a group] --> S4[Builds live, submits, is reviewed] --> S5[Earns Maker Record entries] --> S6[Starts the next level or track]
    S6 -- next module --> S4
  end
```

The loop on the right repeats for every module.

## 6. How we teach

Every 2-hour session follows one loop: Challenge → Build v1 → Curiosity → Just-in-time knowledge → Build v2 → Engineering reflection → Present. About 70% of the time is building.

**Maker Record | سجل الصانع** holds each student's verified evidence. Each entry has one domain, four scores (Function, Understanding, Iteration, Communication, 1–4) and a guidance level (Fully guided, Prompted, Coached, Independent).

| Domain | Question |
| --- | --- |
| Problem Solving | Can the student break down a problem? |
| Design | Can the student design a reasonable solution? |
| Building | Can the student turn ideas into working features? |
| Debugging & Testing | Can the student find and verify fixes? |
| Technical Decision-Making | Can the student choose and defend an approach? |
| Product Thinking | Can the student think about users and value? |
| Communication & Collaboration | Can the student explain and work with others? |

**Maker Score | مؤشر الصانع** is SANEA's main measure: approved Maker Record entries per active student per month.

## 7. Business flow

Marketing brings a lead to WhatsApp; an approved payment puts the student in a group; each module ends in a renewal and in clips and referrals that bring the next lead.

```mermaid
flowchart LR
  M["Marketing: videos, tasters, groups"] --> L["WhatsApp lead: one word per program"] --> R["Register: parent consent"] --> P["Payment approved: review within 24 h"]
  P --> G["Learn in a group: 10-12 students, live"] --> W["Weekly report: Maker Score to parent"] --> D["Demo Day: certificate"] --> N["Renew: next module"]
  N -- next module, same student --> G
  D -. clips + referrals .-> M
```

## 8. Marketing ideas

Videos of real builds reach about 5 times more people than image posts on the صانع page (median 486 vs 100), so video leads every idea.

| # | Idea | Channel | Goal |
| --- | --- | --- | --- |
| 1 | 30-second build videos: a challenge, the build working | Facebook, Instagram Reels, TikTok | Reach |
| 2 | Alumni stories: «البداية واحدة… والطرق كتير» | Reels, Stories | Trust |
| 3 | Free 90-minute taster workshops | Online | Leads |
| 4 | WhatsApp click-to-chat link with one keyword per program | All posts | Count leads by program |
| 5 | Invite people who reacted to follow; move the audience of the old page Gen Z Coders (1,449 followers) to the صانع page | Facebook | Followers |
| 6 | Demo Day clips, with parent media consent | Reels | Proof |
| 7 | Parent evening at the last holiday session, with a path recommendation | Live | Enrollment |
| 8 | Holiday fee credited toward the first module | Offer | Conversion |
| 9 | Founding-cohort benefit for early families, in return for feedback | Offer | Early sign-ups |
| 10 | Posts in parent groups in Greater Cairo, Monufia and national groups | Facebook groups | Leads |
| 11 | One boosted video with a Send Message button on registration day | Meta ads | Leads |
| 12 | Refer-a-friend credit for both families | WhatsApp | Low-cost leads |
| 13 | Competition prep content (ISEF): project ideas, judging tips | Facebook, YouTube | Authority |

## 9. Pricing and model

Revenue is tuition, sold by module and paid monthly.

- Module price = 3 × monthly price. A semester = sum of its modules. A whole program may carry a discount.
- Upgrades credit what was already paid; no module is paid twice.
- Payment: InstaPay, Vodafone Cash or bank transfer; proof uploaded and approved by Operations.
- Online is about 15% below in person.
- Other revenue: workshops and holiday programs; kit referral margin from a partner supplier.
- Main cost: instructors. Pay model and rate: open.

## 10. Platform and 2027

The platform MVP and first content are delivered at the end of December 2026. Everything else runs in 2027.

| When | What |
| --- | --- |
| End of Dec 2026 | Platform MVP: registration with parent consent, catalog and groups, enrollment, payment review, lessons and sessions, tasks and review, Maker Record, certificates, Arabic RTL. Content: Fundamentals, Mini Maker Camp, Discover L1 |
| Q1 2027 | Mid-year holiday: Mini Maker Camp, Fundamentals, free tasters. Round 1 starts with the second school term: Discover L1, Embedded & IoT S1, Web S1. Quizzes and weekly parent report added |
| Q2–Q3 2027 | Round 1 Demo Days; next modules start |
| Q4 2027 | School pilots; 1,000 students by year end |
| 2027, quarter to confirm | Platform phase 2: AI Build Coach, XP and badges, parent portal, card payments, embedded Zoom. Phase 3: Curriculum Studio, school accounts |

Stack: React + Vite; Node.js; PostgreSQL; object storage; Bunny or Vimeo for recordings. Requirements: SRS v1.0.

## 11. Team

| Person | Role | Equity | Platform role |
| --- | --- | --- | --- |
| Alaa | Founder & CEO; teaching operations, safety | 50% | Admin, Operations |
| Aya | Educational content and practical experience | 25%, 12-month vesting | Program Lead |
| Salah | Marketing, sales, PR | 25%, 12-month vesting | — |
| Instructors | Teach groups, review evidence | — | Instructor, Co-Instructor |

## 12. Targets and measures

Target: 1,000 students by the end of 2027.

| Measure | Definition | Target |
| --- | --- | --- |
| Maker Score | Approved Maker Record entries per active student per month | ≥ 2 |
| Students | Approved enrollments | 1,000 by end of 2027 |
| Module completion | Students who finish the module they started | ≥ 80% |
| Renewal | Students who enroll in the next module | ≥ 70% |
| Lead to paid | WhatsApp leads that pay within 30 days | ≥ 20% |
| Parent satisfaction | Survey at module end | ≥ 4.5 / 5 |
| Payment review time | Proof upload to decision | ≤ 24 h |
| School pilots | Schools running a pilot | Q4 2027, number to set |

## 13. Open decisions

- [ ] Prices: Fundamentals, Mini Maker Camp, Web, AI track
- [ ] Instructor pay model and rate
- [ ] Who builds the platform; product owner
- [ ] Quarters for platform phases 2 and 3
- [ ] AI track curriculum
- [ ] Kit partner supplier
- [ ] Legal entity status and registered name
- [ ] Funding: amount and use, or self-funded
- [ ] 1,000 students: count active at the end of 2027, or total enrolled during 2027?
- [ ] Number of school pilots in Q4 2027
