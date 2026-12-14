---
id: SANEA-AIT
title: "SANEA AI Tutor: coach, game layer and curriculum studio"
version: 0.9.0
status: draft
owner: Aya
updated: 2026-12-13
live_doc: https://claude.ai/artifact/HPKJ1L2eqFu6gzrEhqP2qt
---

# SANEA AI Tutor: coach, game layer and curriculum studio

The SANEA AI Tutor is a coach that sits beside every Mission, helps students get unstuck by asking and hinting rather than answering, turns progress into a game that rewards independence, and helps the content team build missions mapped to recognised curriculum standards. A first version can run in the mid-year holiday (23 January 2027) for Software Engineering Fundamentals.

## The build coach

The coach never builds for the student: it moves them one step at a time and records how much help they needed, so independence becomes measurable. It lives beside each Mission and knows the Mission's challenge, the knowledge it pulls in, the common mistakes from the instructor guide, and what this student has already done.

**The hint ladder.** The student always asks first; the coach starts at the lowest rung and climbs only if they are still stuck. Each rung used is saved as the guidance level on that piece of evidence in the Student Passport.

| Rung | What the coach does | Example (student's lamp won't dim) | Guidance level recorded |
| --- | --- | --- | --- |
| 1. Question | Asks what they expected and what happened | "كنت متوقع اللمبة تعمل إيه؟ واللي حصل إيه؟" | Independent |
| 2. Point | Names where to look, not what is wrong | "Look at how the pin is set up before analogWrite." | Prompted |
| 3. Concept | Gives the 2-minute "unlock" the Mission card defines | A short explanation of PWM with a picture | Coached |
| 4. Similar example | Shows a worked example on a different problem | Dimming a buzzer's volume | Coached |
| 5. Outline | Gives the steps in pseudocode, never the final code | Read sensor → map value → write to pin | Guided |
| 6. Call the instructor | Flags the student on the instructor's screen | — | Guided |

**What else it does while they build:**

- Reads an error message or a pasted snippet and asks the student to explain the line it points to.
- Turns a photo of a breadboard or a Scratch screenshot into a question about one connection or block.
- At the end of a Mission, runs the Reflect step: what did you learn, why this solution, where else could you use it. The answers go into the Passport.
- Before Demo Day, plays a judge and asks the questions an ISEF panel would ask.

**How it talks:** Egyptian Arabic by default, English terms for code, short messages, one question at a time. For 10–13 it is warmer and more visual; for 14–19 it is more like an engineer reviewing their work.

## Gamification

Points go to what SANEA wants more of: shipped builds, honest testing and needing less help. Points never go to time spent or messages sent to the coach, so a student can't farm them by chatting.

| Element | How it works | What it rewards |
| --- | --- | --- |
| Maker XP | Earned for each Mission shipped, each passing test case, each v2 that improves on v1 | Building and iterating |
| Independence bonus | Extra XP when a Mission is shipped at rung 1–2 of the hint ladder | Needing less help over time |
| Capability badges | One badge per Passport domain (Problem Solving, Design, Building, Debugging & Testing, Technical Decisions, Product Thinking, Communication), each with bronze, silver and gold earned from evidence | Real skills, not attendance |
| Maker Map | Each program drawn as a map: weeks are stations, capstones are landmarks, the next module is visible on the horizon | Progression to the next module |
| Team quests | Class goals such as "every team ships its v2 this week" | Helping each other |
| Bug Hunter | Finding and logging a real bug in your own or a teammate's project | Debugging honesty |
| Demo Day medals | Voted by parents and a guest judge | Presenting and defending decisions |
| Build streak | Weeks in a row with a shipped build (not days), with one free skip per module | Consistency without pressure |

**Rules that keep it healthy:** no public leaderboard for ages 10–13 (progress is shown against the student's own past and the class goal); for 14–19 a team leaderboard only. Parents see badges and the Maker Map in their monthly report. Badges go into the Passport and can be shared as an image with the student's first name only.

## Curriculum Studio

The Studio is the content team's tool: it maps every SANEA Mission to recognised standards, shows the gaps, and drafts new Mission cards in the SANEA format for Aya to review. The AI drafts; a person always approves before anything reaches students.

**Standards to map against:**

| Standard | Covers | Fits |
| --- | --- | --- |
| [2026 CSTA PK–12 Computer Science Standards](https://csteachers.org/pk12standards/) | Algorithms, programming, data, networks, AI and impacts of computing, by grade band | All software and AI missions |
| Egypt's Programming & AI subject, first year of general secondary since 2025/26 ([Presidency](https://www.presidency.eg/EN/%D9%82%D8%B3%D9%85-%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1-%D8%B1%D8%A6%D8%A7%D8%B3%D9%8A%D8%A9/news6122025-1/)) | What Egyptian students meet in school | Showing parents how SANEA goes beyond school |
| AI4K12 Five Big Ideas in AI | Perception, representation, learning, interaction, societal impact | Discover Level 3 and the AI path |
| UNESCO AI competency framework for students | Human-centred use, ethics, AI techniques, system design | AI path, responsible-AI weeks |
| NGSS engineering design (HS-ETS1) | Define problems, design and test solutions, trade-offs | Embedded & IoT, capstones |

The CSTA standards are licensed CC BY-NC-SA 4.0, which restricts commercial use ([CSTA](https://csteachers.org/2026-csta-pk-12-computer-science-standards/)). SANEA should reference them by code and describe them in its own words, and get legal advice before copying their text into paid materials.

**How a Mission gets built in the Studio:**

1. Choose the program, level and age band, and the standard sets to map against.
2. The Studio maps every existing week card to standard codes and draws a coverage grid: weeks down, standards across.
3. It lists gaps (a standard nothing covers) and overloads (one week trying to cover too much).
4. For each gap, it drafts a Mission card in the SANEA format: challenge, product, engineering problem, knowledge pulled in, v2, stretch, presentation, portfolio artifact, rubric and the coach's hint ladder.
5. Aya edits and approves; the instructor guide and kit list are generated from the approved card.
6. The approved card goes into the library the coach reads, so the coach always knows the current version.

## Safety, privacy and the instructor's role

The coach supports the instructor; it never replaces them. Most students are minors, so these rules are built in from the first version:

- **Instructor in the loop.** The instructor sees every student's coach conversations, hint levels and flags in one screen, and can step in or pause the coach for a student.
- **On-topic only.** The coach talks only about the Mission, the program and learning. Anything personal, unsafe or off-topic gets a short, kind redirect, and anything worrying is flagged to the instructor.
- **No answers handed over.** The coach will not write the full solution, even if asked repeatedly. Requests for the answer count toward the hint ladder, not around it.
- **Minimal data.** It stores the first name, age band, program and work only. It never asks for phone numbers, addresses, school names or photos of faces. Circuit photos are checked for faces before they are kept.
- **Parents know.** Parents agree to the coach at registration, can see their child's conversations, and can turn it off.
- **Law.** Data handling follows Egypt's Personal Data Protection Law (Law No. 151 of 2020). Student conversations are not used to train any AI model.
- **Honest about AI.** The coach says it is an AI, can be wrong, and tells the student to test its suggestions.

## How it is built

One SANEA app holds the three parts, and every answer the coach gives is assembled from the approved Mission card, the student's history and the hint-ladder rules before it goes to the AI model.

```mermaid
flowchart LR
  ST[Student] --> BC[Build Coach]
  IN[Instructor] --> BC
  CU[Curriculum team] --> CS[Curriculum Studio]
  BC --> GL[Game layer]
  BC --> LLM[AI model]
  CS --> LLM
  BC --> DB[(SANEA data: Missions, history)]
  CS --> STD[(Standards library)]
  DB -. monthly report .-> PA[Parent]
```

Summary of the drawn diagram; see the live doc for the full version.

Parents only receive the monthly report; they don't use the coach. The AI model never sees a student's full name or contact details, only the Mission, the student's work and their hint history.

## Rollout

Start small: a coach for one program in the holiday, then widen it as the evidence comes in.

| Phase | When | What ships | For whom |
| --- | --- | --- | --- |
| 1. Holiday MVP | 23 Jan 2027 | Build coach with the hint ladder, instructor view, Maker XP and the independence bonus | Software Engineering Fundamentals only |
| 2. Round 1 | From 6 Feb 2027 | Coach for the three entry modules, capability badges, team quests, the monthly parent report | Discover L1, Embedded & IoT S1, Web S1 |
| 3. Curriculum Studio | During Round 1 | Standards mapping, coverage grid, Mission card drafts, guidance levels written into the Passport | Aya and the instructors |
| 4. Full journey | Round 2 onward | Maker Map for every program, Demo Day judge mode, photo and screenshot help, mobile view | All programs |

The MVP is a small web app on the same stack the Web program teaches: Node.js and Express on the server, React in the browser, PostgreSQL for students, Missions and hint logs, and an AI model reached through its API. Every Mission card becomes the coach's instructions for that Mission. Advanced Web students could later help improve it as a real project.

## How we know it works

The coach works if students need less help over time and still ship, and if instructors get time back for the students who need them most.

- **Independence:** the average hint rung per shipped Mission falls across a module.
- **Ship rate:** the share of Missions shipped stays the same or rises with the coach on.
- **Time to unblock:** minutes from "stuck" to the next working step.
- **Escalations:** the share of stuck moments the coach resolves without calling the instructor, checked against the instructor's review of a sample.
- **Instructor time:** hours a week instructors spend on repeated basic questions, before and after.
- **Content speed:** hours to produce one approved Mission card with its instructor guide, before and after the Studio.
- **Students and parents:** a two-question check at the end of each module: did the coach help you think, and did it ever just give you the answer.

## Decisions needed

- [ ] Build it in-house on an AI model's API, or adapt an existing platform such as the uni-fied one (send screenshots so it can be compared)
- [ ] Which AI model and provider, and the monthly AI budget per student
- [ ] Who builds the MVP by 23 January, and who reviews coach conversations each week
- [ ] Whether 10–13 students use the coach directly or only through the instructor's screen
- [ ] Which two standard sets to map first (suggested: CSTA 2026 and Egypt's Programming & AI subject)
- [ ] A name for the coach that students will use
- [ ] The parent consent wording for the coach, reviewed by a lawyer

Sources: [CSTA 2026 PK–12 Standards](https://csteachers.org/pk12standards/); [CSTA standards licence](https://csteachers.org/2026-csta-pk-12-computer-science-standards/); [Presidency of Egypt, Programming & AI subject](https://www.presidency.eg/EN/%D9%82%D8%B3%D9%85-%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1-%D8%B1%D8%A6%D8%A7%D8%B3%D9%8A%D8%A9/news6122025-1/).
