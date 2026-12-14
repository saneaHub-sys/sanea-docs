---
id: SANEA-BRF
title: "SANEA Platform: product brief"
version: 1.1.0
status: draft
owner: Alaa
updated: 2026-12-14
live_doc: https://claude.ai/artifact/S4q2dePmSUhjZJSmE5cn2q
---

# SANEA Platform: product brief

The SANEA platform runs the work around live classes: enrollment and payment, lessons and tasks, verified evidence in the Maker Record, and certificates. The MVP and its first content are delivered by the end of December 2026, ready for the mid-year holiday programs in Q1 2027.

## Problem and users

Today enrollment runs through Messenger and WhatsApp, payments are checked by hand, and a student's progress lives in the instructor's head. Parents cannot see proof of skill, and SANEA cannot measure its Maker Score.

| User | Job on the platform |
| --- | --- |
| Student (10–19) | Enroll, follow lessons, submit builds, see progress and certificates |
| Parent | Give consent, pay, receive the weekly report (no login in MVP) |
| Instructor / Co-Instructor | Prepare lessons, run sessions, review tasks, record Maker Record evidence |
| Program Lead | Set up programs, assign instructors, watch delivery |
| Operations Manager | Approve payments and enrollments |
| Admin | Users, roles, settings, audit |

## Goals and non-goals

**Goals for the MVP**

1. A paid, approved enrollment in under 24 hours from proof upload.
2. Every session has its lesson page, tasks and recording link in one place.
3. Every reviewed task can create a Maker Record entry with domain, score and guidance level.
4. Parents get consent at registration and a weekly progress message.
5. Certificates are issued automatically and verified by a public link.

**Non-goals for the MVP**

- Self-paced video courses or watch-time tracking
- AI Build Coach, XP and badges (phase 2)
- Parent login, card payments, embedded Zoom (phase 2)
- Curriculum Studio and school accounts (phase 3)

## Core journey

One flow serves every program: the student pays once per module, then each reviewed build adds evidence until the module certificate.

```mermaid
flowchart LR
  R[Register + parent consent] --> C[Choose module and group] --> U[Upload payment proof] --> Q{Approved?}
  Q -- "no: reason sent" --> U
  Q -- yes --> E[Enrolled in the group] --> S[Live session + lesson page] --> B[Submit build] --> V[Instructor review]
  V -- needs revision --> B
  V --> M[Maker Record entry] --> CT[Module certificate]
  M -. weekly .-> P[Parent report]
```

Operations owns the decision at "Approved?"; the instructor owns review and the Maker Record entry.

## MVP scope and releases

The MVP has 11 feature areas; the AI Build Coach and gamification follow in phase 2.

| Area | MVP content | Priority |
| --- | --- | --- |
| Accounts | Student registration, parent details, consent, login, password reset | Must |
| Catalog | Programs, semesters, modules, prices, mode (online / in person / hybrid), location | Must |
| Enrollment | Module, semester or program; consecutive modules; upgrade credit | Must |
| Payment | Proof upload (InstaPay, Vodafone Cash, bank); Operations review | Must |
| Groups and sessions | Cohort, schedule, instructor, Zoom link, recording link, attendance | Must |
| Lessons | Session page: goal, materials, resources, tasks | Must |
| Tasks and review | Text, link, file submissions; review, revision, approval | Must |
| Maker Record | Evidence entries: domain, four scores, guidance level | Must |
| Quizzes | Lesson quizzes and module assessments, attempts and cooldown | Should |
| Certificates | Module, semester, program PDF; public verification | Must |
| Parent report | Weekly WhatsApp / email summary generated per student | Should |

| Release | Date | Adds |
| --- | --- | --- |
| MVP | End of Dec 2026 | The table above |
| Phase 2 | 2027, quarter to confirm | AI Build Coach, XP and badges, parent portal, card payments, embedded Zoom |
| Phase 3 | 2027, quarter to confirm | Curriculum Studio, school accounts |

## Success measures

| Measure | Target, first 3 months after launch |
| --- | --- |
| Proof upload to approved enrollment | ≤ 24 h, 90% of cases |
| Students with ≥ 2 approved Maker Record entries a month | ≥ 70% |
| Tasks reviewed within 72 h | ≥ 90% |
| Parents receiving the weekly report | 100% of active students |
| Certificates verified by public link | 100% resolve |
| Enrollment questions handled outside the platform | ≤ 20% |

## Constraints and risks

| Item | Detail | Response |
| --- | --- | --- |
| Time | MVP due end of Dec 2026 | Must items only; Should items (quizzes, parent report) may slip to Q1 2027; every change goes through the docs repo |
| Child data | Students under 18; Egypt PDPL, Law 151/2020 | Parent consent at registration; minimum data; staff access by assignment |
| Arabic RTL | Arabic-first interface and certificates | RTL from day one; test Arabic PDF fonts |
| Manual payments | Fake or duplicate proofs | Reference field, duplicate check, audit log |
| Zoom | Embedded SDK needs licence and review | MVP uses links released only to enrolled students |
| Team | Builder and product owner not named | Decide first |
