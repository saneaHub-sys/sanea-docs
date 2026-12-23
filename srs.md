# SANEA Platform: software requirements specification (SRS) v1.1

Dec 13, 2026 · @Sane3

This SRS replaces "SANA3 MVP Functional Requirements & Frontend Implementation Specification v0.1". It keeps that spec's hierarchy, roles and server-authoritative rules, and adapts them to SANEA's live-group model, the Maker Record and child-data protection.

## 1. Purpose, scope and changes

The MVP (delivery end of December 2026) supports live classes for students aged 10–19: enrollment, manual payment, groups and sessions, lessons, tasks, the Maker Record, quizzes, certificates, parent reports, two-week camps, placement and gamification (XP, levels, streak). Requirement IDs below are binding; items marked Phase 2 are designed for but not built.

**Changes from spec v0.1**

| # | v0.1 rule | v1.0 rule | Reason |
| --- | --- | --- | --- |
| C1 | Product name SANA3 | SANEA \| صانع | Single brand |
| C2 | Video lessons, Zoom optional | Live group sessions are the core; lessons belong to a group's session | SANEA teaches live |
| C3 | No group entity | Group (cohort) with mode, location, schedule, instructor, capacity 12 | Groups of 10–12 |
| C4 | Quiz pass unlocks next lesson | Tech Explorer and camps: lessons unlock by schedule; quiz counts for progress only. Software Maker, IoT Maker, Web Maker: v0.1 rule kept | Fits younger learners and camps |
| C5 | No evidence record | Maker Record entry on each approved feature | Maker Score |
| C6 | Parent data only, no consent | Recorded parent consent at registration; media consent separate | PDPL, Law 151/2020 |
| C7 | Module price = base − discount | Kept; base = 3 × monthly price; monthly instalments allowed | Current price list |
| C8 | Backend not chosen | Node.js, PostgreSQL | Team stack |
| C9 | No reports | Weekly parent report (WhatsApp / email) | Parent promise |
| C10 | One product type | Module kind: program (12 × 2 h) or camp (6 × 2 h over 2 weeks) | Camps lead into programs |
| C11 | Lesson = video + tasks | Lesson follows the feature cycle: Feature → Analyse → Learn → Build → Test → Present | SANEA method |
| C12 | Entry test optional | Placement result required for 14–19 programs | Entry by placement |
| C13 | No gamification | XP, levels, weekly streak from approved Maker Record entries | Motivation from proof, not attendance |

**Definitions**: Program, Semester, Module, Lesson as in v0.1. Group = one cohort taking one module together. Session = one scheduled live meeting of a group, linked to one lesson. Maker Record entry = one piece of verified evidence.

## 2. Roles and access

Every staff action checks role and assigned scope on the server (v0.1 section 3 kept).

| Capability | Student | Instructor | Co-Instructor | Program Lead | Operations | Admin |
| --- | --- | --- | --- | --- | --- | --- |
| Own profile, enrollments, certificates | Yes | — | — | — | — | Yes |
| Edit lessons and tasks | — | Assigned | Assigned, no publish | Assigned programs | — | Yes |
| Review tasks, create Maker Record entries | — | Assigned | Assigned | Assigned programs | — | Yes |
| Grant extra quiz attempts | — | Assigned | — | Assigned programs | — | Yes |
| Create groups, assign instructors | — | — | — | Assigned programs | — | Yes |
| Take attendance | — | Own groups | Own groups | Assigned programs | — | Yes |
| Approve payments and enrollments | — | — | — | — | Yes | Yes |
| See parent contact data | — | Own groups | — | Assigned programs | Yes | Yes |
| Users, roles, settings, audit | — | — | — | — | — | Yes |

## 3. System context

*Diagram: One Node.js API serves every screen and owns every rule (architecture · 3 clients, 1 API, 5 services)*

The dashed box is designed for, not built, in the MVP.

### Platform journey

*Diagram: From a link in a reel to a certificate, on one platform (platform journey · 8 steps, 5 lanes)*

Each step is covered by the requirements in sections 6–8; the highlighted step is where evidence, XP and the parent report are created.

## 4. Domain model

The v0.1 catalog stays; v1.0 adds Group, Session, Attendance, Consent, Maker Record entry, Placement result and XP event. A Module is either a program module or a camp.

*Diagram: Every certificate traces back through reviewed evidence to a lesson (domain model · 15 entities in 3 areas)*

Each arrow is one-to-many. A Student owns Enrollments and Submissions; a Payment proof belongs to one Enrollment and stores the price snapshot.

## 5. Program mapping

One program Module = 12 sessions × 2 h sold as one unit; one camp = 6 sessions × 2 h over 2 weeks. One Lesson = one session; one feature takes one lesson or several.

| Program | Semester = | Module = | Lessons per module | Entry | Gate mode |
| --- | --- | --- | --- | --- | --- |
| SANEA Tech Explorer (10–13) | Stage: L1–2, L3–4, L5–6 | One level, 3 months | 12 | L1 open; later levels by placement task | Schedule |
| Software Maker (14–19, C++ or Python track) | None | M1 Fundamentals; M2 OOP and Data Structures; M3 Real-world software (JSON, HTTP, tests, AI API) | 12 | M1 by direct registration; M2, M3 after previous or placement build; track chosen at registration | Mastery |
| SANEA IoT Maker (14–19) | Semester 1–3 | The whole 12-week semester | 12 | S1 by placement; S2, S3 after previous or placement build | Mastery |
| SANEA Web Maker (14–19) | Semester 1–3 | The whole 12-week semester | 12 | S1 by placement; S2, S3 after previous or placement build | Mastery |
| Camps: Mini Maker, IoT Maker Camp, Web Maker Camp | None | One camp | 6 | Open to the age group | Schedule |

For the 14–19 programs a semester holds one module, so the semester capstone is the module's capstone. Each camp links to the program module it leads into; its fee is credited there (CAMP-03).

## 6. Requirements: accounts, catalog, enrollment, payment

v0.1 rules AUTH-01–06 and ENR-01–08 stand unless changed here.

| ID | Requirement | Release |
| --- | --- | --- |
| AUTH-01 | Student registers with email and password; names in Arabic and English; date of birth; governorate. | MVP |
| AUTH-02 | Parent name (AR/EN), WhatsApp phone and email required; one parent may link to several students. | MVP |
| AUTH-03 | Student phone optional at 15 or younger; required and different from the parent's above 15. | MVP |
| AUTH-04 | Allowed age at registration: 9–19 (9 for students turning 10 during the module). | MVP |
| CONS-01 | Parent consent (data processing, terms) recorded with timestamp and version before any enrollment. | MVP |
| CONS-02 | Separate media consent (photos, videos on social media); default off. | MVP |
| CONS-03 | Consent is captured through a one-time link sent to the parent's WhatsApp or email. | MVP |
| CAT-01 | Catalog shows programs, semesters, modules, prices, age range and prerequisites. | MVP |
| CAT-02 | Each module lists open groups: mode (online, in person, hybrid), location, days, time, seats left. | MVP |
| CAT-03 | Catalog filters by age, program and mode; ages outside a program's range are not offered. | MVP |
| ENR-01 | Student picks a module plus a group; or a semester or whole program (v0.1 ENR-01–04). | MVP |
| ENR-02 | A seat is held for 48 h after the application is submitted; then released if no proof. | MVP |
| ENR-03 | Server quote: base price, discounts, credit, amount due; plan = full or monthly instalments. | MVP |
| ENR-04 | Upgrade credit and no double charge (v0.1 ENR-06). | MVP |
| PAY-01 | Proof upload: image or PDF ≤ 10 MB; method (InstaPay, Vodafone Cash, bank); reference number; paid amount. | MVP |
| PAY-02 | Operations approves or rejects with a reason; rejection allows re-upload. | MVP |
| PAY-03 | Duplicate check on reference number and image hash. | MVP |
| PAY-04 | Instalment schedule: next due date shown; overdue > 7 days flags the student to Operations (no auto lock). | MVP |
| PAY-05 | Card / wallet gateway (Paymob). | Phase 2 |

## 7. Requirements: groups, sessions, lessons, tasks, Maker Record

| ID | Requirement | Release |
| --- | --- | --- |
| GRP-01 | Program Lead creates a group: module, mode, location, capacity (default 12), start date, weekly slots, instructor(s). | MVP |
| GRP-02 | The system generates the group's sessions from the slots and links each session to the module's lessons in order. | MVP |
| GRP-03 | Instructor can move or cancel a session; students and parents are notified. | MVP |
| SES-01 | Each session holds a Zoom link (online and hybrid) shown only to enrolled students, 30 min before start. | MVP |
| SES-02 | Instructor records attendance: present, late, absent, excused. | MVP |
| SES-03 | Recording link added after the session; visible to the group only. | MVP |
| LES-01 | Lesson page: the feature cycle in order: Feature brief with done-when criteria, Analyse (knowledge list), Learn (knowledge cards), Build steps, Test cases, Present prompts; resources (links, files, simulator link, videos); tasks; quiz. | MVP |
| LES-02 | Lesson content is authored once per module and reused by every group. | MVP |
| LES-03 | A lesson opens for a group when its session starts; earlier lessons stay open. | MVP |
| TSK-01 | Task submission: text, link, files (≤ 50 MB each); versions kept. | MVP |
| TSK-02 | Review: approve, needs revision (with feedback), reject (with reason). | MVP |
| TSK-03 | Review target: within 72 h; the queue shows overdue reviews. | MVP |
| MR-01 | On approval the reviewer may create a Maker Record entry: domain (one of 7), scores 1–4 on Function, Understanding, Iteration, Communication, guidance level (Fully guided, Prompted, Coached, Independent), note. | MVP |
| MR-02 | Tasks marked "evidence task" require a Maker Record entry before approval completes. | MVP |
| MR-03 | Student sees their Maker Record: entries by domain, guidance trend, linked builds. | MVP |
| MR-04 | Shareable Maker Record page: off by default; for students under 18 it switches on only with parent approval; shows first name only, no contact data. | MVP |
| MR-05 | Maker Score = approved entries per active student per month, on the Admin dashboard. | MVP |

**Camps and placement**

| ID | Requirement | Release |
| --- | --- | --- |
| CAMP-01 | A camp is a module of kind camp: 6 sessions × 2 h within 2 weeks; mid-year holiday or on-demand dates set by Operations. | MVP |
| CAMP-02 | Camps are open to their age group: no placement, no prerequisites. | MVP |
| CAMP-03 | The paid camp fee is stored as credit and applied to the first program module the student enrolls in. | MVP |
| CAMP-04 | Camp completion = attendance ≥ 5 of 6 and final product presented; it creates Maker Record entries and no certificate. | MVP |
| CAMP-05 | Hardware camps show a simulator link for online groups and a kit list for in-person groups. | MVP |
| PLC-01 | A 14–19 program module can be applied for only with a placement result for that program. | MVP |
| PLC-02 | Placement result: task or build reviewed by an instructor; outcome = module allowed; valid 6 months. | MVP |
| PLC-03 | Completing a module or semester counts as placement for the next one. | MVP |

## 8. Requirements: quizzes, progression, certificates, reports, admin

| ID | Requirement | Release |
| --- | --- | --- |
| ASM-01 | Lesson quizzes and module assessments: single choice, multiple select, true/false; auto-graded. | MVP |
| ASM-02 | Settings: pass mark (default 60%), attempts (default 3), cooldown (default 24 h), time limit, shuffle. | MVP |
| ASM-03 | Instructor grants extra attempts after exhaustion (v0.1 ASM-03). | MVP |
| PRG-01 | Gate mode per program: *schedule* (Tech Explorer and camps) or *mastery* (Software Maker, IoT Maker, Web Maker). See section 9. | MVP |
| PRG-02 | Module complete = all evidence tasks approved with Function ≥ 2 + module assessment passed + attendance ≥ 75%. | MVP |
| PRG-03 | The server returns every lock with its reason; the frontend never calculates locks. | MVP |
| PRG-04 | A program can have tracks (Software Maker: C++ or Python). The student picks one at registration; a track has the same features and tasks with its own code templates and checks. | MVP |
| CRT-01 | Module, semester, program certificates as Arabic/English PDF with unique code and QR to a public verification page. Camps issue no certificate. | MVP |
| CRT-02 | The certificate lists the module's Maker Record domains reached. | MVP |
| CRT-03 | Correction re-issues with a new version; the old code shows "replaced". | MVP |
| RPT-01 | Weekly parent report per student: attendance, tasks done, new Maker Record entries, next session; sent Thursday by WhatsApp link or email. | MVP |
| RPT-02 | Instructor dashboard: group attendance, overdue reviews, students at risk (2 absences or 2 missed tasks). | MVP |
| RPT-03 | Admin dashboard: paying students, revenue due and received, Maker Score, completion, renewal. | MVP |
| NTF-01 | Notifications by email and WhatsApp link: application status, payment decision, session change, review result. | MVP |
| ADM-01 | Users, roles and scoped assignments; disable account. | MVP |
| ADM-02 | Audit log: payment decisions, grade changes, role changes, certificate issue and correction, consent changes. | MVP |
| ADM-03 | Data export and deletion on parent request within 30 days. | MVP |

## 9. Progression rules

Each program has a gate mode (PRG-01): Tech Explorer and all camps use *schedule*; Software Maker, IoT Maker and Web Maker use *mastery*.

*Diagram: Tech Explorer and camps move with the class; 14–19 programs move by mastery (lesson and module states · 2 gate modes)*

Enrollment is checked before every state change: a student can be academically eligible and still locked for an unpaid module (v0.1 section 2.3 kept).

### Gamification

Built in-house on the event log. XP comes only from approved Maker Record entries, so it measures proof of building, not attendance.

| Element | Rule | Phase |
| --- | --- | --- |
| XP | Approved feature = 10 XP × guidance level: Fully guided 1, Prompted 1.5, Coached 2, Independent 3 | MVP |
| Levels | صانع مبتدئ → صانع → صانع محترف → صانع خبير, by XP thresholds | MVP |
| Streak | Weeks in a row with ≥ 1 approved feature; exam weeks set by operations do not break it | MVP |
| Badges | One per evidence domain at rubric level 3 | Q1 2027 |
| Leaderboard | Inside the group only, XP gained this month | Q1 2027 |
| Quests | Camp and Demo Day challenges | Q1 2027 |
| Live group quiz | 3-minute game on the session's Learn step | Later in 2027 |

| ID | Requirement |
| --- | --- |
| GM-1 | Approving a Maker Record entry writes an XP event once; reverting the approval reverses it |
| GM-2 | Student dashboard shows XP, level, progress to next level and streak |
| GM-3 | Parent weekly report shows level and streak |
| GM-4 | XP rules and level thresholds live in one config, editable by Admin |

Tables: `xp_events` (student, entry, points, reason, created), `levels` (name, min XP), `streaks` (student, current, best, last week), `exam_weeks` (week).

## 10. Enrollment and payment states

Payment review and enrollment are separate records (v0.1 5.6 kept); this diagram shows the enrollment a student sees.

*Diagram: Only an approved proof turns an application into a seat (enrollment states · 8 states)*

Operations owns every move out of "Under review"; the system owns release, activation and completion.

## 11. Non-functional requirements

| Area | Requirement |
| --- | --- |
| Security | bcrypt or argon2 passwords; JWT in httpOnly cookies; role + scope check on every API; rate limit on login and reset; file type and size checks; virus scan on uploads |
| Child data | Minimum fields; parent contact visible only to assigned staff; data hosted with encryption at rest; deletion on request (ADM-03); no tracking pixels on student pages |
| Localization | Arabic-first, `dir=rtl`; English per item where available; LTR for emails, phones, URLs, code; Cairo font in UI and PDFs |
| Performance | Student pages < 2 s on 4G; lists paginated (25 rows); files via signed URLs from storage |
| Availability | 99.5% monthly; daily database backup kept 30 days; restore tested monthly |
| Devices | Student flows on Android phones (360 px) and desktop; staff flows desktop-first, tablet-usable |
| Accessibility | Keyboard-operable forms; visible focus; status not shown by colour alone |
| Stack | React + Vite + TypeScript; Node.js (NestJS or Express) + TypeScript; PostgreSQL + Prisma; S3-compatible storage; Bunny Stream for recordings; email via a transactional provider |
| Quality | Typed API contract (OpenAPI); unit tests on price and progression rules; end-to-end tests on section 12 |

## 12. Acceptance scenarios

v0.1 scenarios AC-01 to AC-18 stand, with AC-09 changed by AC-21. New scenarios:

| ID | Given / when | Then |
| --- | --- | --- |
| AC-19 | A parent has not given consent | The student cannot submit an enrollment application |
| AC-20 | A group has 12 approved students | The group shows as full; new applicants see the next group |
| AC-21 | A Tech Explorer student (schedule mode) fails a lesson quiz | The next lesson still opens at its session; progress shows the quiz as not passed |
| AC-22 | A Software Maker student (mastery mode) has not submitted all tasks | The next lesson stays locked with the reason shown |
| AC-23 | An instructor approves an evidence task without a Maker Record entry | Approval is refused until the entry is added |
| AC-24 | A student not enrolled in a group opens its session | No Zoom link and no recording are returned |
| AC-25 | Thursday 18:00 Cairo time | Every active student's parent receives the weekly report |
| AC-26 | Two proofs share a reference number | The second is flagged as a possible duplicate |
| AC-27 | A student under 18 turns on the public Maker Record | It stays off until the parent approves |
| AC-28 | A certificate is corrected | The old code shows "replaced" and links to the new one |

| ID | Given / when | Then |
| --- | --- | --- |
| AC-29 | A student completes a camp and enrolls in its program module | The camp fee appears as credit in the module quote |
| AC-30 | A student without a placement result applies to IoT Maker S1 | The application is refused with the reason "placement needed" |
| AC-31 | An instructor approves a Coached feature with a Maker Record entry | 20 XP is written once; re-saving the review writes nothing |
| AC-32 | A student has no approved feature in an exam week set by Operations | The streak is kept |
| AC-33 | A camp ends | Maker Record entries exist; no certificate is issued |

## 13. Phase 2 hooks and decisions

| Phase 2 feature | MVP must store |
| --- | --- |
| AI Build Coach (hint ladder) | Task brief, rubric, submissions with versions, reviewer feedback, guidance level |
| Badges, in-group leaderboard, quests (Q1 2027) | Event log: attendance, submission, approval, Maker Record entry, quiz pass; XP events by evidence domain and group |
| Parent portal | Parent as a separate record linked to students |
| Curriculum Studio | Lesson objectives tagged with a standards code (free text in MVP) |

**Decisions**

| Topic | Decision |
| --- | --- |
| Later-module entrant | Previous module or semester completed, or a placement build (PLC-01–03) |
| Task pass rule | Approval plus Function score ≥ 2 on the rubric |
| Discount | Percent; applied after camp credit; one discount at a time |
| Recording host | Bunny Stream |
| Seat hold | 48 h |
| Attendance for completion | 75% for program modules; 5 of 6 sessions for camps |
| WhatsApp | Links only in the MVP; WhatsApp Business API in phase 2 |
