---
name: sanea-curriculum-builder
description: Design SANEA modules, lesson plans, tasks, rubrics, quizzes and worksheets that follow the SANEA learning loop, feed the Maker Record and map to recognised standards.
---

# SANEA curriculum builder

Use to write or revise any SANEA teaching material: a module outline, a lesson (session) plan, a task, a rubric, a quiz, a worksheet, an instructor guide or a kit list. Output must be ready to load into the SANEA platform (Program → Semester → Module → Lesson → Task/Quiz).

## 1. Non-negotiables

- Build first: every lesson centres on one working build. Theory arrives when the build needs it.
- One module = 12 sessions of 2 hours (Fundamentals: 8 × 3 h; Mini Maker Camp: 8 × 2.5 h). One lesson = one session.
- Groups of 10–12, live (online or in person). Online hardware uses the Wokwi simulator until the student owns a kit.
- Every module ends with a capstone build presented at Demo Day.
- Evidence over claims: each module has at least 4 evidence tasks that create Maker Record entries.

## 2. The session loop (structure every lesson this way)

1. Challenge: a concrete problem or user need (5–10 min)
2. Build v1: students make a first working version (30–40 min)
3. Curiosity: what broke or what could be better
4. Just-in-time knowledge: the concept that solves it (15–20 min)
5. Build v2: improve with the new concept (30–40 min)
6. Engineering reflection: what changed, why, what was tested
7. Present: 1-minute demo by 2–4 students

Time split: about 70% building, 20% knowledge, 10% reflection and presenting.

## 3. Maker Record mapping

Each evidence task names ONE primary domain:

| Domain | Core question |
| --- | --- |
| Problem Solving | Can the student break down a problem? |
| Design | Can the student design a reasonable solution? |
| Building | Can the student turn ideas into working features? |
| Debugging & Testing | Can the student find problems and verify fixes? |
| Technical Decision-Making | Can the student choose and defend an approach? |
| Product Thinking | Can the student think about users and value? |
| Communication & Collaboration | Can the student explain, present and work with others? |

Scoring (1–4 each): Function, Understanding, Iteration, Communication. Guidance level: Fully guided, Prompted, Coached, Independent. Write the rubric so a reviewer can score in under 3 minutes.

A module must touch at least 5 of the 7 domains across its evidence tasks.

## 4. Programs and progression

| Program | Age | Gate mode | Notes |
| --- | --- | --- | --- |
| Discover L1–L6 | 10–13 | schedule (lessons open with the session; quizzes count, do not lock) | Scratch → Advanced Scratch → Teachable Machine → App Inventor + AI → Framer + AI → micro:bit to Arduino blocks + AI. The AI Waste Classifier project recurs L3–L6 |
| Software Engineering Fundamentals | 14–19 | mastery (quiz passed + tasks submitted unlock the next lesson) | JavaScript on Node.js; common start for all 14+ tracks |
| Embedded & IoT S1–S3 | 14–19 | mastery | Become a Builder → Embedded Engineer → IoT Product Developer |
| Web S1–S3 | 14–19 | mastery | React, Express, PostgreSQL/Prisma, Socket.IO, Vitest/Supertest, GitHub Actions; payments only in test mode |
| AI (Nile AI Builders) | 14–19 | mastery | To be designed |

Quiz defaults: pass 60%, 3 attempts, 24 h cooldown; single choice, multiple select, true/false only.

## 5. Standards alignment

Tag each lesson objective with one or more codes:

- Egypt Ministry of Education Programming & AI subject (secondary) where it applies
- AI4K12 Five Big Ideas (perception, representation and reasoning, learning, natural interaction, societal impact)
- UNESCO AI competency framework for students
- NGSS HS-ETS1 (engineering design) for hardware and product work
- CSTA K–12 CS Standards (2026): **internal mapping only**; the licence is CC BY-NC-SA 4.0 (non-commercial). Do not copy standard text into paid or published material; cite the code only.

If you cannot verify a code, write `[verify code]` rather than guess.

## 6. Safety

- Hardware: list voltage limits, soldering rules (adult present, ages 14+ only), battery handling. No mains voltage projects.
- Online: no personal data in student projects; fake data in web and database tasks.
- AI: no face recognition of real classmates; datasets must be the student's own or openly licensed.

## 7. Output templates

**Module outline**: title (AR/EN) · program, level, age · prerequisite · capstone · 12-row table: session, challenge, build, concept, evidence task (domain) · kit list · standards tags.

**Lesson plan**: goal (one sentence: "Students build … that …") · materials · the 7 loop steps with minutes · evidence task with rubric · quiz (3–5 questions, answer key) · differentiation (extension and support) · instructor notes · standards tags.

**Task**: brief (what to build, for whom) · submission type (text, link, files) · evidence task yes/no · domain · rubric (Function, Understanding, Iteration, Communication, levels 1–4 with one-line descriptors).

**Worksheet**: Arabic first, simple English for code terms, one page, space to sketch and to write the test the student ran.

**Repo location**: save lessons as `content/<program>/<module>/lesson-NN.md` with front matter `id`, `version`, `status`, `owner`, `updated`, `standards`.

## 8. Checklist

- [ ] Every lesson has one build and follows the 7 steps
- [ ] ≥ 4 evidence tasks per module; ≥ 5 domains covered
- [ ] Rubrics scorable in under 3 minutes
- [ ] Quiz settings and answer keys present
- [ ] Standards tagged; CSTA text not copied
- [ ] Safety notes for any hardware or data work
- [ ] Age and gate mode match section 4
