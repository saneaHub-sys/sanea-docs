---
id: SANEA-PRG-WEB
title: "SANEA Web program (Node.js)"
version: 0.3.0
status: review
owner: Aya
updated: 2026-12-14
---

<img src="../../assets/media/SANEA-PRG-WEB/media/e7c3f095413dabb6099e7974000185697dfd1621.png" title="SANEA logo" style="width:1.5625in;height:1.53125in" alt="SANEA | صانع logo (provisional crop)" />

Learn by Building \| <span dir="rtl">نتعلم لنصنع</span>

**PROGRAM DOCUMENT · SANEA WEB**

Full-Stack Web Program with Node.js

A Build-First JavaScript Engineering Program for Ages 14–19

| **Document**         | Program curriculum document (SANEA standard format)                            |
|----------------------|--------------------------------------------------------------------------------|
| **Program**          | Full-Stack Web Program with Node.js — three semesters, 12 weeks each           |
| **Language**         | English                                                                        |
| **Version / status** | v0.2 — revised for release review: Node.js stack                               |
| **Date**             | 13 December 2026                                                               |
| **Source**           | Revision of v0.1 (13 October 2026); Node.js stack added, editor notes resolved |

Contents

**1 [Program Philosophy](#s1)**

**2 [Program Structure at a Glance](#s2)**

**3 [The Egypt Competition Landscape](#s3)**

**4 [Semester 1 — Become a Web Builder](#sem1)**

> [W1 Digital Business Card](#w1_1) · [W2 Style Makeover](#w1_2) · [W3 Responsive Flyer Page](#w1_3) · [W4 Interactive Quiz](#w1_4) · [W5 To-Do List](#w1_5) · [W6 Data Persistence](#w1_6) · [W7 API Weather Widget](#w1_7) · [W8 Portfolio Gallery with Filtering](#w1_8) · [W9 Accessibility & Performance Pass](#w1_9) · [W10 Team Build: Class Website](#w1_10) · [W11 Deploy Day](#w1_11) · [W12 Capstone: Personal Site + Mini Showcase](#w1_12)

**5 [Semester 2 — Become a Front-End Engineer](#sem2)**

> [W1 Multi-Step Form Wizard](#w2_1) · [W2 Weather Dashboard v2](#w2_2) · [W3 Real-Time Chat UI](#w2_3) · [W4 Authentication Flow](#w2_4) · [W5 Drag-and-Drop Kanban Board](#w2_5) · [W6 Data Visualization Dashboard](#w2_6) · [W7 Progressive Web App Basics](#w2_7) · [W8 Testing & Debugging Bootcamp](#w2_8) · [W9 Build Your Own API](#w2_9) · [W10 Team Build: Mini Product Sprint](#w2_10) · [W11 Code Review & Refactor Week](#w2_11) · [W12 Capstone: Interactive Web App Review](#w2_12)

**6 [Semester 3 — Become a Full-Stack Product Developer](#sem3)**

> [W1 Your First Real Backend](#w3_1) · [W2 Connecting a Real Database](#w3_2) · [W3 Full-Stack Connection](#w3_3) · [W4 Real User Authentication](#w3_4) · [W5 Web Security Fundamentals](#w3_5) · [W6 Real-Time Features with WebSockets](#w3_6) · [W7 Payments/Transactions](#w3_7) · [W8 Performance & Scale Basics](#w3_8) · [W9 DevOps & CI Basics](#w3_9) · [W10 Team Build: Full Product Sprint](#w3_10) · [W11 Startup Pitch Sprint](#w3_11) · [W12 Capstone Demo Day](#w3_12)

**7 [What Makes This Beyond a Typical Coding Course](#s7)**

**8 [Portfolio & Assessment Strategy](#s8)**

**9 [Instructor Notes: Running the Curiosity Gap Correctly](#s9)**

> **Reading guide.** Sections 1–3 and 7–8 describe the program as a whole. Sections 4–6 hold one module card per week (36 in total). Section 9 is instructor-facing guidance.

<span id="s1" class="anchor"></span>1. Program Philosophy

**SANEA Web does not teach web development. It builds product engineers.**

The loop that drives every single week:

**Challenge → Build v1 → Curiosity → Just-in-time Knowledge → Build v2 → Engineering Reflection → Present → Next Challenge**

Students never sit through a syntax lecture before they’ve broken something. They open a challenge brief, open a code editor, and have something half-working in the browser within the first hour. The gaps in that half-working page are what create the appetite for a concept — a CSS property, a JS function, a database query. We only teach into an appetite that already exists.

> **Time allocation, as the weekly default:** 70% building · 20% testing/debugging · 10% theory (delivered as a 10–15 minute “unlock,” not a lecture).

The guiding question for every module is never “What are we teaching?” It is always **“What are they building, and what will they be forced to discover?”**

<span id="s2" class="anchor"></span>2. Program Structure at a Glance

| **Semester** | **Theme**                             | **Identity Shift**                           | **Weeks** | **Core Deliverable**                                                  |
|--------------|---------------------------------------|----------------------------------------------|-----------|-----------------------------------------------------------------------|
| **1**        | Become a Web Builder                  | “I can build a real website.”                | 12        | A live personal portfolio site, presented at a mini web showcase      |
| **2**        | Become a Front-End Engineer           | “I can build interactive, data-driven apps.” | 12        | An interactive multi-feature web app, code-reviewed and documented    |
| **3**        | Become a Full-Stack Product Developer | “I can ship a real product.”                 | 12        | A deployed full-stack product with a real database, pitched to judges |

Three semesters = 36 challenges = 36 shipped builds = 36 portfolio artifacts by graduation.

**Who it is for:** ages 14–19, from grade 9 to the first year of university. Semester 1 is open entry. Students who completed SANEA Software Engineering Fundamentals start with the problem-solving habits this program builds on.

**Schedule:** each semester is one 3-month module of 12 weekly sessions, 2 hours each (24 contact hours), in groups of 10–12.

**Mode:** live groups online across Egypt, or in person or hybrid in Greater Cairo and Monufia. Online hardware work starts on the Wokwi simulator.

**Evidence:** reviewed builds become Maker Record | سجل الصانع entries (domain, four scores, guidance level); each module ends with Demo Day and a certificate.

**Progression mode:** mastery; the next lesson opens when the lesson quiz is passed and all tasks are submitted.

**Price:** to set.

**Why Node.js:** students use one language, JavaScript, for the browser, the server, the tests and the tooling. Every week of Semester 1 already runs on Node.js through npm and Vite, Semester 2 builds the first Express API, and Semester 3 grows it into a full product with a real database.

**Entry and progression:** Semester 2 requires Semester 1 or a placement build (a small interactive page that fetches data). Semester 3 requires Semester 2 or a placement build (a React page that reads from an Express route).

**What students need:** a laptop that can run VS Code and Node.js, internet access, and free GitHub, Netlify/Vercel and Render accounts (students under the age a service requires use an account set up with their parent). No hardware kit is needed.

**Payments:** the Semester 3 payment week uses test mode only. No real card or money is ever used.

> **Tool core:** one language, JavaScript, from the browser to the server. VS Code, browser dev tools, Git/GitHub, Node.js (LTS) with npm, Vite as the dev server, React from Semester 2, Express on the server, PostgreSQL through Prisma, Socket.IO, Vitest and Supertest for tests, GitHub Actions for CI, and Render (server) with Netlify or Vercel (front end) for deployment. Figma is used for wireframes.

<span id="s3" class="anchor"></span>3. The Egypt Competition Landscape

Egypt’s competition landscape for teen software/web builders is less centralized than its robotics landscape — there is no single national “web league” — so this program is built to feed into the strongest available paths: research/innovation fairs, a national cybersecurity CTF, and the university-hosted hackathon circuit that increasingly welcomes strong senior high-schoolers.

| **Competition**                                                                                                               | **Format**                                                                           | **Age / Grade**                                                         | **Typical Timing**                                             | **What It Rewards**                                                               |
|-------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------|-----------------------------------------------------------------------------------|
| **ISEF Egypt (run by ASTF)**                                                                                                  | Original research project, individual or teams of up to 3, advances to Intel ISEF    | Ages 14–18, grades 9–12                                                 | Regional exhibitions through the year, national judging ~Q1–Q2 | Original research, real data, methodology, poster/board presentation, judge Q&A   |
| **EISTF (Egyptian Association for Science and Engineering)**                                                                  | One of Egypt’s largest international science & engineering fairs                     | High school & college                                                   | Spring                                                         | Research depth, innovation, cross-category competition                            |
| **Egyptian Youth Cybersecurity Challenge (EYCC)**                                                                             | National Capture-The-Flag (CTF) competition, web-exploitation track included         | High school students, no experience required                            | Held annually                                                  | Finding and understanding real web vulnerabilities                                |
| **IC-SIT (IEEE Egypt AP-S/MTT-S, Alexandria)**                                                                                | Invention/innovation exhibition covering coding, programming, and design development | Secondary through university                                            | ~July, hybrid                                                  | Original invention, exhibition-style presentation, engineering + business framing |
| **Egyptian STEM Schools “Grand Challenge” Capstone**                                                                          | Ministry of Education STEM-school capstone, real-world problem framing               | STEM-school students, grades 10–12                                      | Full academic year, presented at year-end                      | End-to-end engineering design process applied to a real local problem             |
| **University-hosted hackathons (GDG chapter events, TechX Egypt, IEEE student-branch events like Dev Duel/Sudo-i, AISprint)** | Team hackathons, 1–5 members, workshop-supported                                     | Primarily university, increasingly open to strong senior high-schoolers | Scattered through the year (varies by host)                    | Rapid full-stack building, live demo, judged pitch                                |
| **Robotics for Good Youth Challenge Egypt**                                                                                   | Robot/AI/software solution to a themed global social challenge                       | Ages 10–18                                                              | Aligned with the global “AI for Good” calendar                 | Applying software to a real social problem, presenting to an international panel  |

What Each Semester Prepares For

| **Program Phase**                                                | **Length**     | **What Students Walk In With**                                                                                                                                                                                               |
|------------------------------------------------------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Semester 1 — Become a Web Builder**                  | Months 1–3       | A live, deployed personal site — ready groundwork for any fair requiring a public artifact                                                                                                                                   |
| **Semester 2 — Become a Front-End Engineer**           | Months 4–6       | A debugged, interactive app and a personal debugging checklist — the technical depth ISEF/EISTF panels look for, and the dev-tools fluency EYCC’s web track rewards                                                          |
| **Semester 3 — Become a Full-Stack Product Developer** | Months 7–9       | A real deployed product with a database, security hardening, and a rehearsed pitch — ready for ISEF Egypt, EISTF, STEM Schools Capstone, IC-SIT, EYCC’s advanced track, or a university hackathon team |

This alignment is revisited explicitly at the end of every semester in a “Competition Readiness Review”.

<span id="sem1" class="anchor"></span>4. Semester 1 — Become a Web Builder

| **Identity outcome**             | Every student finishes able to say, unprompted, “I can build a real website.”                                                                              |
|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tool core (tools & software)** | HTML, CSS and JavaScript, run from day one with Node.js, npm and Vite as a local dev server; browser dev tools, Git/GitHub, Netlify or Vercel for hosting. |

<span id="w1_1" class="anchor"></span>Week 1 — Digital Business Card

|                           |                                                                                            |
|---------------------------|--------------------------------------------------------------------------------------------|
| **Challenge**             | A friend needs an online presence but has nothing. Build a one-page digital business card. |
| **Product**               | A single-page personal info site (name, bio, contact, links).                              |
| **Engineering Problem**   | How do you structure content with no visual tools — just text and tags?                    |
| **Knowledge Required**    | HTML document structure, semantic tags.                                                    |
| **Programming Concepts**  | Tags, nesting, attributes.                                                                 |
| **Web/Design Concepts**   | Semantic HTML, document structure (head/body).                                             |
| **STEM Concepts**         | Structured information and hierarchy.                                                      |
| **Engineering Skills**    | Reading HTML reference documentation, file organization.                                   |
| **Competition Skills**    | Clear, simple presentation of a finished artifact.                                         |
| **Version 2 Improvement** | Add a profile photo and social links with icons.                                           |
| **Stretch Challenge**     | Add a second linked page (“About Me”).                                                     |
| **Presentation Activity** | 60-second “here’s my card” pitch.                                                          |
| **Portfolio Artifact**    | Screenshot + first Git commit.                                                             |

<span id="w1_2" class="anchor"></span>Week 2 — Style Makeover

|                           |                                                                |
|---------------------------|----------------------------------------------------------------|
| **Challenge**             | Your Week 1 page looks like plain text. Make it look designed. |
| **Product**               | A styled version of the digital business card.                 |
| **Engineering Problem**   | Separating structure from appearance.                          |
| **Knowledge Required**    | CSS selectors, the box model.                                  |
| **Programming Concepts**  | Selectors, classes/IDs, cascading rules.                       |
| **Web/Design Concepts**   | Box model, color/typography basics, external stylesheets.      |
| **STEM Concepts**         | Separation of concerns (structure vs. presentation).           |
| **Engineering Skills**    | Debugging layout with the browser inspector.                   |
| **Competition Skills**    | Visual polish as a judging factor.                             |
| **Version 2 Improvement** | Add hover effects and a consistent color palette.              |
| **Stretch Challenge**     | Add a custom Google Font and favicon.                          |
| **Presentation Activity** | Before/after reveal to the class.                              |
| **Portfolio Artifact**    | Before/after screenshots + the CSS file.                       |

<span id="w1_3" class="anchor"></span>Week 3 — Responsive Flyer Page

|                           |                                                                   |
|---------------------------|-------------------------------------------------------------------|
| **Challenge**             | Your page looks broken on a phone. Fix it so it works everywhere. |
| **Product**               | A responsive single-page site (event flyer or portfolio).         |
| **Engineering Problem**   | One layout, many screen sizes.                                    |
| **Knowledge Required**    | Flexbox/Grid, media queries.                                      |
| **Programming Concepts**  | Flexbox/grid properties, breakpoints.                             |
| **Web/Design Concepts**   | Responsive design, mobile-first thinking.                         |
| **STEM Concepts**         | Constraint-based design.                                          |
| **Engineering Skills**    | Testing across device sizes with the dev tools device toolbar.    |
| **Competition Skills**    | Judges viewing a project on their phone — it must not break.      |
| **Version 2 Improvement** | Add a hamburger menu for mobile.                                  |
| **Stretch Challenge**     | Support three clean breakpoints (mobile/tablet/desktop).          |
| **Presentation Activity** | Live resize demo in front of the class.                           |
| **Portfolio Artifact**    | Screen recordings at three sizes.                                 |

<span id="w1_4" class="anchor"></span>Week 4 — Interactive Quiz

|                           |                                                                   |
|---------------------------|-------------------------------------------------------------------|
| **Challenge**             | Build a quiz that reacts the instant you click an answer.         |
| **Product**               | A multiple-choice quiz webpage with instant feedback.             |
| **Engineering Problem**   | Making the page respond to user action, not just display content. |
| **Knowledge Required**    | JavaScript basics, event listeners.                               |
| **Programming Concepts**  | Variables, event listeners, if/else, DOM selection.               |
| **Web/Design Concepts**   | DOM manipulation — updating text/classes on click.                |
| **STEM Concepts**         | Input → process → output, now live in the browser.                |
| **Engineering Skills**    | Using console.log to trace bugs.                                  |
| **Competition Skills**    | Interactivity as a “wow” factor over static pages.                |
| **Version 2 Improvement** | Add a running score counter.                                      |
| **Stretch Challenge**     | Add a countdown timer per question.                               |
| **Presentation Activity** | Classmates play each other’s quizzes live.                        |
| **Portfolio Artifact**    | Working link + a screen recording of someone else playing it.     |

<span id="w1_5" class="anchor"></span>Week 5 — To-Do List

|                           |                                                             |
|---------------------------|-------------------------------------------------------------|
| **Challenge**             | Build a to-do list you can actually add to and remove from. |
| **Product**               | A functional to-do list app.                                |
| **Engineering Problem**   | Managing a changing list of items on the page.              |
| **Knowledge Required**    | Arrays, dynamic DOM creation.                               |
| **Programming Concepts**  | Arrays, loops, createElement/appendChild, functions.        |
| **Web/Design Concepts**   | Dynamically generated UI, not hardcoded HTML.               |
| **STEM Concepts**         | Data structures representing real, changing lists.          |
| **Engineering Skills**    | Refactoring repeated code into a function.                  |
| **Competition Skills**    | A genuinely useful tool, not a toy — real-utility framing.  |
| **Version 2 Improvement** | Add a “mark complete” strikethrough toggle.                 |
| **Stretch Challenge**     | Add task categories and filtering.                          |
| **Presentation Activity** | Live add/remove demo, explaining one function’s code.       |
| **Portfolio Artifact**    | A 2-minute code walkthrough video.                          |

<span id="w1_6" class="anchor"></span>Week 6 — Data Persistence

|                           |                                                                       |
|---------------------------|-----------------------------------------------------------------------|
| **Challenge**             | Your to-do list forgets everything on refresh. Fix that, permanently. |
| **Product**               | A to-do list that remembers tasks after the browser closes.           |
| **Engineering Problem**   | Making data survive a page reload.                                    |
| **Knowledge Required**    | Browser storage APIs, JSON.                                           |
| **Programming Concepts**  | localStorage get/set, JSON. stringify/parse.                          |
| **Web/Design Concepts**   | Client-side persistence vs. server-side (sets up Semester 3).         |
| **STEM Concepts**         | Data serialization.                                                   |
| **Engineering Skills**    | Debugging “invisible” storage bugs via the dev tools Application tab. |
| **Competition Skills**    | A demo that survives a refresh is a demo judges can actually trust.   |
| **Version 2 Improvement** | Add a “clear all” with a confirmation step.                           |
| **Stretch Challenge**     | Support multiple named lists (e.g. “Home”/“School”).                  |
| **Presentation Activity** | Refresh live on stage, prove nothing is lost.                         |
| **Portfolio Artifact**    | Dev tools screenshot showing stored data.                             |

<span id="w1_7" class="anchor"></span>Week 7 — API Weather Widget

|                           |                                                                   |
|---------------------------|-------------------------------------------------------------------|
| **Challenge**             | Show real, live weather for any city — using someone else’s data. |
| **Product**               | A weather-lookup widget powered by a public API.                  |
| **Engineering Problem**   | Fetching and using data your code didn’t create.                  |
| **Knowledge Required**    | The Fetch API, async basics, JSON responses.                      |
| **Programming Concepts**  | fetch(), async/await (intro), template literals.                  |
| **Web/Design Concepts**   | Working with third-party APIs and API keys.                       |
| **STEM Concepts**         | Client-server communication, real-world data.                     |
| **Engineering Skills**    | Reading API documentation, handling a failed request.             |
| **Competition Skills**    | A real external data source is a strong technical-depth signal.   |
| **Version 2 Improvement** | Add a loading state and an error message for a bad city name.     |
| **Stretch Challenge**     | Show a 3-day forecast, not just current weather.                  |
| **Presentation Activity** | Look up a city live, on request from the audience.                |
| **Portfolio Artifact**    | Screenshots of a successful lookup and a handled error.           |

<span id="w1_8" class="anchor"></span>Week 8 — Portfolio Gallery with Filtering

|                           |                                                                         |
|---------------------------|-------------------------------------------------------------------------|
| **Challenge**             | Show off multiple projects in one gallery, filterable by type.          |
| **Product**               | A filterable project gallery — reusable as the student’s own portfolio. |
| **Engineering Problem**   | Filtering a set of items live, without reloading the page.              |
| **Knowledge Required**    | Array methods (filter/map), reusable markup generated from data.        |
| **Programming Concepts**  | filter(), .map(), rendering functions.                                  |
| **Web/Design Concepts**   | Component-style thinking — cards generated from data, not hand-written. |
| **STEM Concepts**         | Data-driven UI — the interface reflects the data.                       |
| **Engineering Skills**    | Structuring data separately from display logic.                         |
| **Competition Skills**    | A polished gallery becomes a real portfolio asset going forward.        |
| **Version 2 Improvement** | Add a search box alongside the filters.                                 |
| **Stretch Challenge**     | Add smooth CSS transitions when filtering.                              |
| **Presentation Activity** | Live filter demo, explaining the data structure behind it.              |
| **Portfolio Artifact**    | The gallery itself, now part of the growing personal site.              |

<span id="w1_9" class="anchor"></span>Week 9 — Accessibility & Performance Pass

|                           |                                                                                                         |
|---------------------------|---------------------------------------------------------------------------------------------------------|
| **Challenge**             | Make sure everyone — including users with disabilities or slow connections — can use what you’ve built. |
| **Product**               | An accessibility- and performance-audited version of an earlier project.                                |
| **Engineering Problem**   | “Working for me” isn’t the same as “working for everyone.”                                              |
| **Knowledge Required**    | Accessibility basics (alt text, contrast, keyboard nav), performance basics.                            |
| **Programming Concepts**  | ARIA labels (intro), semantic HTML revisited.                                                           |
| **Web/Design Concepts**   | Accessibility (ally) audits.                                                                            |
| **STEM Concepts**         | Designing for a diverse user base.                                                                      |
| **Engineering Skills**    | Using a Lighthouse audit to find and fix real issues.                                                   |
| **Competition Skills**    | Judges increasingly score accessibility explicitly.                                                     |
| **Version 2 Improvement** | Fix every issue flagged by an automated audit.                                                          |
| **Stretch Challenge**     | Navigate the entire site using only a keyboard, fix what breaks.                                        |
| **Presentation Activity** | Live before/after Lighthouse score.                                                                     |
| **Portfolio Artifact**    | Before/after audit score screenshots.                                                                   |

<span id="w1_10" class="anchor"></span>Week 10 — Team Build: Class Website

|                           |                                                                                       |
|---------------------------|---------------------------------------------------------------------------------------|
| **Challenge**             | In teams, build one shared multi-page website for a fictional small business.         |
| **Product**               | A multi-page team site (Home/About/Services/Contact) with a consistent design system. |
| **Engineering Problem**   | Multiple people editing shared code without breaking each other’s work.               |
| **Knowledge Required**    | Git branching basics, shared file conventions.                                        |
| **Programming Concepts**  | Reusable CSS classes across pages, naming conventions.                                |
| **Web/Design Concepts**   | Design systems — shared colors/fonts/components.                                      |
| **STEM Concepts**         | Collaborative engineering, version control as a discipline.                           |
| **Engineering Skills**    | Git branches, and resolving a real merge conflict.                                    |
| **Competition Skills**    | A team-hackathon simulation — most real hackathons are team events.                   |
| **Version 2 Improvement** | Resolve visual inconsistencies found across pages.                                    |
| **Stretch Challenge**     | Add a shared, validated contact form (front-end only).                                |
| **Presentation Activity** | Full site walkthrough by the team.                                                    |
| **Portfolio Artifact**    | Team repository link + individual contribution log.                                   |

<span id="w1_11" class="anchor"></span>Week 11 — Deploy Day

|                           |                                                                         |
|---------------------------|-------------------------------------------------------------------------|
| **Challenge**             | Take something you built this semester and put it on the real internet. |
| **Product**               | A live, publicly accessible deployed website.                           |
| **Engineering Problem**   | Moving from “runs on my laptop” to “runs for anyone, anywhere.”         |
| **Knowledge Required**    | Git/GitHub basics, static hosting deployment.                           |
| **Programming Concepts**  | Git init/add/commit/push, formalized.                                   |
| **Web/Design Concepts**   | Hosting, custom domains (intro), basic build/deploy pipelines.          |
| **STEM Concepts**         | Deployment as the final, essential engineering step.                    |
| **Engineering Skills**    | Troubleshooting a deploy that “worked locally but not live.”            |
| **Competition Skills**    | A live link is dramatically more credible to judges than a local demo.  |
| **Version 2 Improvement** | Add a custom favicon, page title, and meta description.                 |
| **Stretch Challenge**     | Connect a free custom subdomain.                                        |
| **Presentation Activity** | Pull up the live URL on a random classmate’s phone.                     |
| **Portfolio Artifact**    | The live URL — now permanent evidence.                                  |

<span id="w1_12" class="anchor"></span>Week 12 — Semester 1 Capstone: Personal Site + Mini Showcase

|                           |                                                                                |
|---------------------------|--------------------------------------------------------------------------------|
| **Challenge**             | Combine everything into one polished personal website that represents you.     |
| **Product**               | A complete, live, deployed personal portfolio site.                            |
| **Engineering Problem**   | Synthesizing 11 weeks of separate skills into one independent build.           |
| **Knowledge Required**    | Full Semester 1 toolkit, self-directed.                                        |
| **Programming Concepts**  | Student’s choice, integrated.                                                  |
| **Web/Design Concepts**   | A real, owned design process — color, layout, content.                         |
| **STEM Concepts**         | The full engineering design process, applied independently for the first time. |
| **Engineering Skills**    | Self-scoping and self-review.                                                  |
| **Competition Skills**    | A full mock showcase with a judging rubric.                                    |
| **Version 2 Improvement** | Incorporate peer gallery-walk feedback.                                        |
| **Stretch Challenge**     | Add one feature not taught this semester, researched independently.            |
| **Presentation Activity** | Mini Web Showcase — parents and younger students invited.                      |
| **Portfolio Artifact**    | The live personal site + a one-page "how I built this” writeup.                |

> **Semester 1 Competition Readiness Review:** Students can now build, style, and deploy a real, responsive, accessible website independently — the exact baseline needed for a first ISEF Egypt / EISTF submission requiring a public artifact, and a credible starting point for joining a university hackathon team as a front-end contributor once old enough.

<span id="sem2" class="anchor"></span>5. Semester 2 — Become a Front-End Engineer

| **Identity outcome**             | Every student finishes able to say, unprompted, “I can build interactive, data-driven apps.”                                                                               |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tool core (tools & software)** | Everything from Semester 1, plus React (built with Vite), React Developer Tools, the browser debugger, and Node.js with Express for the student’s own first API in Week 9. |

<span id="w2_1" class="anchor"></span>Week 1 — Multi-Step Form Wizard

|                           |                                                                                           |
|---------------------------|-------------------------------------------------------------------------------------------|
| **Challenge**             | Build a signup form that walks the user through steps instead of one long wall of fields. |
| **Product**               | A multi-step form wizard with validation.                                                 |
| **Engineering Problem**   | Tracking what step you’re on and what’s already been entered.                             |
| **Knowledge Required**    | Manual state management, form validation.                                                 |
| **Programming Concepts**  | Object-based state, conditional rendering (show/hide steps).                              |
| **Web/Design Concepts**   | Form UX, validation feedback.                                                             |
| **STEM Concepts**         | State as a formal concept — not just a variable, but “Where the app currently is.”        |
| **Engineering Skills**    | Planning state shape before writing code.                                                 |
| **Competition Skills**    | Good form UX is a common judged-app failure point — doing it well stands out.             |
| **Version 2 Improvement** | Add a progress bar.                                                                       |
| **Stretch Challenge**     | Add a “back” step that doesn’t lose entered data.                                         |
| **Presentation Activity** | Live walkthrough with a deliberately wrong input.                                         |
| **Portfolio Artifact**    | A state diagram (steps + data shape) + demo video.                                        |

<span id="w2_2" class="anchor"></span>Week 2 — Weather Dashboard v2 (Component Thinking)

|                           |                                                                                |
|---------------------------|--------------------------------------------------------------------------------|
| **Challenge**             | Rebuild the Semester 1 weather widget using reusable components.               |
| **Product**               | A component-structured weather dashboard.                                      |
| **Engineering Problem**   | Why does structuring UI as reusable pieces matter as an app grows?             |
| **Knowledge Required**    | React components, props and state, created with Vite.                          |
| **Programming Concepts**  | Functions returning UI, props-like data passing, re-rendering on state change. |
| **Web/Design Concepts**   | Component reuse, separation of concerns at scale.                              |
| **STEM Concepts**         | Abstraction — hiding complexity behind a clean interface.                      |
| **Engineering Skills**    | Refactoring a “flat” app into components.                                      |
| **Competition Skills**    | Framework familiarity matches what real hackathon teams expect.                |
| **Version 2 Improvement** | Add multiple city cards side by side, same component reused.                   |
| **Stretch Challenge**     | Add a dark/light theme toggle affecting all components.                        |
| **Presentation Activity** | Show one component rendering three different cities.                           |
| **Portfolio Artifact**    | A component diagram.                                                           |

<span id="w2_3" class="anchor"></span>Week 3 — Real-Time Chat UI (Simulated)

|                           |                                                                           |
|---------------------------|---------------------------------------------------------------------------|
| **Challenge**             | Build a chat interface that feels alive — messages appear with no reload. |
| **Product**               | A chat UI with simulated real-time messages.                              |
| **Engineering Problem**   | Updating the UI continuously without the user doing anything.             |
| **Knowledge Required**    | Intervals/timers, array state updates.                                    |
| **Programming Concepts**  | setInterval, immutable array updates.                                     |
| **Web/Design Concepts**   | Real-time UI patterns (auto-scroll, message bubbles).                     |
| **STEM Concepts**         | Simulating asynchronous real-world events.                                |
| **Engineering Skills**    | Avoiding memory leaks by clearing intervals.                              |
| **Competition Skills**    | A real-time feel is a strong live-demo differentiator.                    |
| **Version 2 Improvement** | Add a “typing...” indicator.                                              |
| **Stretch Challenge**     | Add message timestamps.                                                   |
| **Presentation Activity** | Two students “chat” live via two open windows.                            |
| **Portfolio Artifact**    | A screen recording of alive exchange.                                     |

<span id="w2_4" class="anchor"></span>Week 4 — Authentication Flow (Mock)

|                           |                                                               |
|---------------------------|---------------------------------------------------------------|
| **Challenge**             | Only logged-in users should see certain pages.                |
| **Product**               | A login/signup flow gating access to protected content.       |
| **Engineering Problem**   | Controlling what a user can see based on who they are.        |
| **Knowledge Required**    | Conditional routing/rendering, basic auth concepts.           |
| **Programming Concepts**  | Conditional rendering based on state, page-gating logic.      |
| **Web/Design Concepts**   | Auth UX — login/signup/logout flow.                           |
| **STEM Concepts**         | Access control, a core security concept.                      |
| **Engineering Skills**    | Thinking through what should not be visible.                  |
| **Competition Skills**    | A real login flow signals a “real product,” not a toy demo.   |
| **Version 2 Improvement** | Add a “remember me” using Semester 1’s localStorage.          |
| **Stretch Challenge**     | Add a password visibility toggle and basic strength feedback. |
| **Presentation Activity** | Demo logged-out vs. logged-in views side by side.             |
| **Portfolio Artifact**    | Two screenshots — locked and unlocked views.                  |

<span id="w2_5" class="anchor"></span>Week 5 — Drag-and-Drop Kanban Board

|                           |                                                                |
|---------------------------|----------------------------------------------------------------|
| **Challenge**             | Build a Trello-style board where tasks drag between columns.   |
| **Product**               | A drag-and-drop task board.                                    |
| **Engineering Problem**   | Tracking what’s being dragged and where it’s dropped.          |
| **Knowledge Required**    | Drag-and-drop events, array manipulation across groups.        |
| **Programming Concepts**  | dragstart/dragover/drop handlers, moving items between arrays. |
| **Web/Design Concepts**   | Direct-manipulation UI patterns.                               |
| **STEM Concepts**         | Event-driven programming, deepened from Semester 1.            |
| **Engineering Skills**    | Handling edge cases like dropping outside a valid zone.        |
| **Competition Skills**    | Tactile, satisfying demos are memorable to judges.             |
| **Version 2 Improvement** | Add an “add new task” button per column.                       |
| **Stretch Challenge**     | Persist board state to localStorage.                           |
| **Presentation Activity** | Live drag demo — audience calls out which task to move.        |
| **Portfolio Artifact**    | A screen recording.                                            |

<span id="w2_6" class="anchor"></span>Week 6 — Data Visualization Dashboard

|                           |                                                                                |
|---------------------------|--------------------------------------------------------------------------------|
| **Challenge**             | Turn a set of numbers into a chart a human can read at a glance.               |
| **Product**               | A chart-based dashboard (bar/line/pie) from a real dataset.                    |
| **Engineering Problem**   | Mapping raw data to visual properties — position, height, color.               |
| **Knowledge Required**    | A charting library or hand-built SVG/canvas basics.                            |
| **Programming Concepts**  | Looping over data to generate visual elements, scaling values to pixel ranges. |
| **Web/Design Concepts**   | Data visualization principles.                                                 |
| **STEM Concepts**         | Data-to-visual mapping — a real data science and design skill.                 |
| **Engineering Skills**    | Handling messy or missing data gracefully.                                     |
| **Competition Skills**    | Directly useful for ISEF/EISTF-style data presentation.                        |
| **Version 2 Improvement** | Add interactive tooltips on hover.                                             |
| **Stretch Challenge**     | Let the user switch chart types for the same data.                             |
| **Presentation Activity** | Walk the class through reading one real chart.                                 |
| **Portfolio Artifact**    | The chart alongside its underlying dataset.                                    |

<span id="w2_7" class="anchor"></span>Week 7 — Progressive Web App Basics

|                           |                                                                   |
|---------------------------|-------------------------------------------------------------------|
| **Challenge**             | Make your app installable and usable with no internet connection. |
| **Product**               | An earlier project upgraded to work offline.                      |
| **Engineering Problem**   | What can still work when the network is gone?                     |
| **Knowledge Required**    | Service workers (intro), caching basics.                          |
| **Programming Concepts**  | Registering a service worker, the cache API.                      |
| **Web/Design Concepts**   | Progressive Web Apps (PWA), offline-first thinking.               |
| **STEM Concepts**         | Graceful degradation — systems that fail safely, not completely.  |
| **Engineering Skills**    | Testing with the network deliberately disabled.                   |
| **Competition Skills**    | A working offline demo is a rare, high-impact “wow” for judges.   |
| **Version 2 Improvement** | Add an “you’re offline” banner instead of a silent failure.       |
| **Stretch Challenge**     | Add an installable app icon/manifest.                             |
| **Presentation Activity** | Turn off WiFi live and show the app still working.                |
| **Portfolio Artifact**    | A screen recording of the offline demo.                           |

<span id="w2_8" class="anchor"></span>Week 8 — Testing & Debugging Bootcamp

|                           |                                                                                        |
|---------------------------|----------------------------------------------------------------------------------------|
| **Challenge**             | You’re handed a deliberately broken app. Find and fix every bug — under time pressure. |
| **Product**               | A restored, working version of a "booby-trapped” web app.                              |
| **Engineering Problem**   | Systematic fault isolation in code you didn’t write.                                   |
| **Knowledge Required**    | Dev tools mastery, reading stack traces.                                               |
| **Programming Concepts**  | console,warn/error/table, breakpoints/debugger statement.                              |
| **Web/Design Concepts**   | Cross-browser testing basics.                                                          |
| **STEM Concepts**         | The scientific method applied to software debugging.                                   |
| **Engineering Skills**    | This is the core skill — most real engineering work is debugging.                      |
| **Competition Skills**    | Judges reward students who can explain how they diagnosed a failure.                   |
| **Version 2 Improvement** | Write a personal debugging checklist to reuse for the rest of the program.             |
| **Stretch Challenge**     | Debug a teammate’s broken app instead of your own.                                     |
| **Presentation Activity** | A "detective board” walkthrough of the clues and the fix.                              |
| **Portfolio Artifact**    | The personal debugging checklist, carried forward for the rest of the program.         |

<span id="w2_9" class="anchor"></span>Week 9 — Build Your Own API (Node.js + Express)

|                           |                                                                                                         |
|---------------------------|---------------------------------------------------------------------------------------------------------|
| **Challenge**             | Instead of using someone else’s API, build your own with Node.js and Express.                           |
| **Product**               | A small Node.js + Express API (data kept in memory or a JSON file) that the React front end reads from. |
| **Engineering Problem**   | Understanding the front-end/back-end contract from both sides.                                          |
| **Knowledge Required**    | Node.js and npm, Express routes, JSON, designing endpoints.                                             |
| **Programming Concepts**  | GET and POST routes with Express, req/res, status codes, fetching your own API from React.              |
| **Web/Design Concepts**   | API design — naming, structure, what a “good” endpoint looks like.                                      |
| **STEM Concepts**         | Contracts between systems — interfaces as agreements.                                                   |
| **Engineering Skills**    | Thinking like both the API’s builder and its consumer.                                                  |
| **Competition Skills**    | Understanding both sides of the client-server line, setting up Semester 3.                              |
| **Version 2 Improvement** | Add multiple endpoints (e.g. /users and /posts).                                                        |
| **Stretch Challenge**     | Simulate a slow or failing endpoint and handle it gracefully.                                           |
| **Presentation Activity** | Explain your API’s structure to a partner who then uses it blind.                                       |
| **Portfolio Artifact**    | A one-page API documentation sheet.                                                                     |

<span id="w2_10" class="anchor"></span>Week 10 — Team Build: Mini Product Sprint

|                           |                                                                                 |
|---------------------------|---------------------------------------------------------------------------------|
| **Challenge**             | In teams, design and build one small but complete web app in one week.          |
| **Product**               | A team-built mini product around a shared, student-chosen idea.                 |
| **Engineering Problem**   | Scoping something achievable in a week and dividing the work.                   |
| **Knowledge Required**    | Full Semester 2 toolkit, applied at team scale.                                 |
| **Programming Concepts**  | Merging separately-built components into one app.                               |
| **Web/Design Concepts**   | A consistent design system across a team’s separately-built parts.              |
| **STEM Concepts**         | Team-based systems integration.                                                 |
| **Engineering Skills**    | Task division, integration testing, resolving merge conflicts under a deadline. |
| **Competition Skills**    | Direct hackathon-format practice.                                               |
| **Version 2 Improvement** | Fix integration bugs found when components are combined.                        |
| **Stretch Challenge**     | Add one unassigned feature as a stretch bonus.                                  |
| **Presentation Activity** | Full team demo.                                                                 |
| **Portfolio Artifact**    | Team repository link + individual contribution summary.                         |

<span id="w2_11" class="anchor"></span>Week 11 — Code Review & Refactor Week

|                           |                                                                                   |
|---------------------------|-----------------------------------------------------------------------------------|
| **Challenge**             | Take your messiest project this semester and make it code you’d show an employer. |
| **Product**               | A refactored, cleaned-up version of an earlier build.                             |
| **Engineering Problem**   | Working code isn’t the same as good code.                                         |
| **Knowledge Required**    | Code readability principles, basic refactoring patterns.                          |
| **Programming Concepts**  | Extracting repeated code into functions, consistent naming, removing dead code.   |
| **Web/Design Concepts**   | Code organization/file structure conventions.                                     |
| **STEM Concepts**         | Maintainability as an engineering value.                                          |
| **Engineering Skills**    | Reading and critiquing a peer’s code constructively.                              |
| **Competition Skills**    | Judges and internship interviewers do look at code quality, not just the demo.    |
| **Version 2 Improvement** | Apply one specific piece of peer feedback.                                        |
| **Stretch Challenge**     | Add comments/documentation a stranger could follow.                               |
| **Presentation Activity** | A before/after code walkthrough with a partner.                                   |
| **Portfolio Artifact**    | A before/after code diff or side-by-side screenshots.                             |

<span id="w2_12" class="anchor"></span>Week 12 — Semester 2 Capstone: Interactive Web App Review

|                           |                                                                                            |
|---------------------------|--------------------------------------------------------------------------------------------|
| **Challenge**             | Package your strongest Semester 2 build as a polished, documented, interview-ready app.    |
| **Product**               | A fully-featured interactive web app with a written technical spec.                        |
| **Engineering Problem**   | Presenting 12 weeks of growth as one coherent technical story.                             |
| **Knowledge Required**    | Full Semester 2 toolkit, synthesized independently.                                        |
| **Programming Concepts**  | Student’s choice, integrated cleanly.                                                      |
| **Web/Design Concepts**   | A full design-and-build process, owned independently.                                      |
| **STEM Concepts**         | A real engineering design review, mirrored for students.                                   |
| **Engineering Skills**    | Technical documentation and self-review.                                                   |
| **Competition Skills**    | A mock panel review with a rubric — direct ISEF/EISTF-style practice.                      |
| **Version 2 Improvement** | Incorporate panel feedback.                                                                |
| **Stretch Challenge**     | Write a one-page technical spec for handing the project to another developer.              |
| **Presentation Activity** | Panel-style design review (instructors + peers).                                           |
| **Portfolio Artifact**    | A one-page technical spec + the updated debugging checklist + full Semester 2 compilation. |

> **Semester 2 Competition Readiness Review:** Students can now build interactive, componentized, tested apps and defend their code under review. This is ISEF Egypt / EISTF submission-ready technical depth, EYCC entry-level web-track readiness given real dev-tools fluency, and the profile of a strong front-end contributor on a university hackathon team.

<span id="sem3" class="anchor"></span>6. Semester 3 — Become a Full-Stack Product Developer

| **Identity outcome**             | Every student finishes able to say, unprompted, “I can ship a real product.”                                                                                                                                     |
|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tool core (tools & software)** | Node.js (LTS) + Express, PostgreSQL through Prisma, bcrypt with express-session or JWT, Socket.IO, a payment sandbox in test mode (Paymob or Stripe), Vitest + Supertest, GitHub Actions, Render for deployment. |

<span id="w3_1" class="anchor"></span>Week 1 — Your First Real Backend

|                           |                                                                                                      |
|---------------------------|------------------------------------------------------------------------------------------------------|
| **Challenge**             | Move logic that’s been living in the browser onto an actual server.                                  |
| **Product**               | A minimal backend server responding to real requests.                                                |
| **Engineering Problem**   | Why can’t everything just live in the browser?                                                       |
| **Knowledge Required**    | The Node.js runtime, npm scripts, Express routes and middleware.                                     |
| **Programming Concepts**  | Express request/response handling, route parameters, JSON bodies, environment variables with dotenv. |
| **Web/Design Concepts**   | Client-server architecture, formalized after a semester of hints.                                    |
| **STEM Concepts**         | Separation of concerns at a system level.                                                            |
| **Engineering Skills**    | Running and testing a local server.                                                                  |
| **Competition Skills**    | A real backend is the single biggest technical-depth signal at this level.                           |
| **Version 2 Improvement** | Add a second route/endpoint.                                                                         |
| **Stretch Challenge**     | Return different responses based on the request.                                                     |
| **Presentation Activity** | Show a live request/response using a simple client.                                                  |
| **Portfolio Artifact**    | A screenshot of a request and its JSON response.                                                     |

<span id="w3_2" class="anchor"></span>Week 2 — Connecting a Real Database

|                           |                                                                               |
|---------------------------|-------------------------------------------------------------------------------|
| **Challenge**             | Store data that survives more than a browser session — for real, on a server. |
| **Product**               | A backend connected to a real database.                                       |
| **Engineering Problem**   | Structuring and storing data reliably outside the browser.                    |
| **Knowledge Required**    | PostgreSQL basics, Prisma schema and migrations, CRUD.                        |
| **Programming Concepts**  | Create/Read/Update/Delete with Prisma from Express routes.                    |
| **Web/Design Concepts**   | Data modeling — deciding what a “record” looks like.                          |
| **STEM Concepts**         | Persistent data at scale — Semester 2’s local-storage idea, now real.         |
| **Engineering Skills**    | Debugging real database connection issues.                                    |
| **Competition Skills**    | "Real data, not fake data” is exactly what ISEF/EISTF judges want.            |
| **Version 2 Improvement** | Add data validation before saving.                                            |
| **Stretch Challenge**     | Add a search/filter query against the database.                               |
| **Presentation Activity** | Add a record live, show it persists after a server restart.                   |
| **Portfolio Artifact**    | A database schema diagram.                                                    |

<span id="w3_3" class="anchor"></span>Week 3 — Full-Stack Connection

|                           |                                                                                 |
|---------------------------|---------------------------------------------------------------------------------|
| **Challenge**             | Connect your Semester 2 front-end to your new backend, end to end, for real.    |
| **Product**               | A full-stack app — front-end talking to your own backend and database.          |
| **Engineering Problem**   | Wiring two systems built separately into one working pipeline.                  |
| **Knowledge Required**    | CORS in Express, environment configuration, the Vite proxy.                     |
| **Programming Concepts**  | Fetch calls to your own API, handling loading/error states from a real backend. |
| **Web/Design Concepts**   | The full request lifecycle, from click to database and back.                    |
| **STEM Concepts**         | End-to-end systems thinking.                                                    |
| **Engineering Skills**    | Debugging across two codebases at once — a real full-stack skill.               |
| **Competition Skills**    | A genuinely full-stack demo separates a team from front-end-only competitors.   |
| **Version 2 Improvement** | Add a loading spinner during real network delay.                                |
| **Stretch Challenge**     | Handle and display a real backend error gracefully.                             |
| **Presentation Activity** | A full click-to-database-and-back live demo.                                    |
| **Portfolio Artifact**    | An architecture diagram (front-end ↔ backend ↔ database).                       |

<span id="w3_4" class="anchor"></span>Week 4 — Real User Authentication

|                           |                                                                                 |
|---------------------------|---------------------------------------------------------------------------------|
| **Challenge**             | Real users, real passwords, real accounts — done safely.                        |
| **Product**               | A real signup/login system with secure password handling.                       |
| **Engineering Problem**   | Why can’t you just store passwords as plain text?                               |
| **Knowledge Required**    | Password hashing with bcrypt, sessions (express-session) or tokens (JWT).       |
| **Programming Concepts**  | Hashing on signup, verifying on login, Express middleware that protects routes. |
| **Web/Design Concepts**   | Session management, protected routes on a real backend.                         |
| **STEM Concepts**         | Security by design, not as an afterthought.                                     |
| **Engineering Skills**    | Never storing secrets in code or plain text.                                    |
| **Competition Skills**    | Directly relevant to EYCC-style security thinking.                              |
| **Version 2 Improvement** | Add a password reset flow.                                                      |
| **Stretch Challenge**     | Add basic rate-limiting against repeated failed logins.                         |
| **Presentation Activity** | Attempt to log in with a wrong password, show it’s properly rejected.           |
| **Portfolio Artifact**    | A short writeup: “how passwords are actually stored in my app.”                 |

<span id="w3_5" class="anchor"></span>Week 5 — Web Security Fundamentals

|                           |                                                                                          |
|---------------------------|------------------------------------------------------------------------------------------|
| **Challenge**             | Someone is trying to break into your app. Find the holes before they do.                 |
| **Product**               | A security-audited and hardened version of an earlier full-stack build.                  |
| **Engineering Problem**   | Thinking like an attacker to defend like an engineer.                                    |
| **Knowledge Required**    | Common web vulnerabilities (injection, XSS basics).                                      |
| **Programming Concepts**  | Input validation (zod), parameterized queries through Prisma, helmet and secure headers. |
| **Web/Design Concepts**   | Trust boundaries — never trusting client-side input on the server.                       |
| **STEM Concepts**         | Adversarial thinking as an engineering discipline.                                       |
| **Engineering Skills**    | Systematically testing your own app’s weaknesses with a checklist.                       |
| **Competition Skills**    | Directly prepares students for EYCC’s web-exploitation CTF track.                        |
| **Version 2 Improvement** | Fix every vulnerability found in a self-audit.                                           |
| **Stretch Challenge**     | Attempt one basic injection attack on your own app and confirm it’s blocked.             |
| **Presentation Activity** | “Here’s the hole I found and how I closed it.”                                           |
| **Portfolio Artifact**    | A security audit checklist + before/after fix log.                                       |

<span id="w3_6" class="anchor"></span>Week 6 — Real-Time Features with WebSockets

|                           |                                                                                   |
|---------------------------|-----------------------------------------------------------------------------------|
| **Challenge**             | Make two users see the same update, instantly, with no refresh.                   |
| **Product**               | A real-time feature (live chat, live vote counter, live cursor) using WebSockets. |
| **Engineering Problem**   | Persistent, two-way connections instead of one-off requests.                      |
| **Knowledge Required**    | WebSockets with Socket.IO on the Node.js server.                                  |
| **Programming Concepts**  | Socket.IO connection, emit and listen patterns, rooms.                            |
| **Web/Design Concepts**   | Real-time architecture, contrasted with Semester 2’s simulated version.           |
| **STEM Concepts**         | Persistent connections vs. request/response — a genuine systems concept.          |
| **Engineering Skills**    | Debugging connection drops and reconnection logic.                                |
| **Competition Skills**    | A real multi-user live demo is one of the strongest possible judge moments.       |
| **Version 2 Improvement** | Add a "user joined/left” notification.                                            |
| **Stretch Challenge**     | Support more than two simultaneous connected users.                               |
| **Presentation Activity** | Two live devices updating each other in real time, on stage.                      |
| **Portfolio Artifact**    | A screen recording with two devices side by side.                                 |

<span id="w3_7" class="anchor"></span>Week 7 — Payments/Transactions (Sandboxed)

|                           |                                                                                                  |
|---------------------------|--------------------------------------------------------------------------------------------------|
| **Challenge**             | Add the ability to “buy” something — safely, in test mode.                                       |
| **Product**               | A checkout flow using a sandboxed payment API.                                                   |
| **Engineering Problem**   | Handling money-adjacent logic without touching real money.                                       |
| **Knowledge Required**    | Payment sandbox in test mode (Paymob or Stripe), transaction states. No real money is ever used. |
| **Programming Concepts**  | Third-party payment sandbox integration, handling success/failure states.                        |
| **Web/Design Concepts**   | Checkout UX, confirmation flows.                                                                 |
| **STEM Concepts**         | Transaction integrity — nothing should be half-completed.                                        |
| **Engineering Skills**    | Handling a multi-step process that can fail at any step.                                         |
| **Competition Skills**    | A working “buy” flow makes a project look like a real product to judges.                         |
| **Version 2 Improvement** | Add an order confirmation receipt.                                                               |
| **Stretch Challenge**     | Add a simple cart holding multiple items before checkout.                                        |
| **Presentation Activity** | A live sandboxed purchase demo.                                                                  |
| **Portfolio Artifact**    | A screenshot of a completed test transaction and receipt.                                        |

<span id="w3_8" class="anchor"></span>Week 8 — Performance & Scale Basics

|                           |                                                                        |
|---------------------------|------------------------------------------------------------------------|
| **Challenge**             | Your app works with 5 fake users. Will it survive 500?                 |
| **Product**               | A performance-tested and optimized version of the full-stack app.      |
| **Engineering Problem**   | What breaks first when load increases?                                 |
| **Knowledge Required**    | Basic load testing (autocannon), Prisma query performance and indexes. |
| **Programming Concepts**  | Finding slow queries, pagination, in-memory caching in Node.js.        |
| **Web/Design Concepts**   | Loading states and pagination for large datasets.                      |
| **STEM Concepts**         | Scalability as an engineering constraint, not a buzzword.              |
| **Engineering Skills**    | Using a simple load-testing tool and reading its results.              |
| **Competition Skills**    | “What happens if this goes viral?” now has a real, tested answer.      |
| **Version 2 Improvement** | Add pagination instead of loading everything at once.                  |
| **Stretch Challenge**     | Cache one expensive, slow operation.                                   |
| **Presentation Activity** | Show a before/after load-test result.                                  |
| **Portfolio Artifact**    | A load-test report with before/after numbers.                          |

<span id="w3_9" class="anchor"></span>Week 9 — DevOps & CI Basics

|                           |                                                                                       |
|---------------------------|---------------------------------------------------------------------------------------|
| **Challenge**             | Make sure a bug can never sneak into your live app without being caught first.        |
| **Product**               | An automated testing/deployment pipeline for the full-stack app.                      |
| **Engineering Problem**   | Catching problems before real users do, automatically.                                |
| **Knowledge Required**    | Automated tests with Vitest and Supertest, CI/CD with GitHub Actions.                 |
| **Programming Concepts**  | Writing an API test with Supertest, a GitHub Actions workflow file, deploy to Render. |
| **Web/Design Concepts**   | Staging vs. production environments.                                                  |
| **STEM Concepts**         | Process engineering — building a safety net, not just a product.                      |
| **Engineering Skills**    | Reading a failed CI run and fixing what it caught.                                    |
| **Competition Skills**    | A genuine differentiator — very few teen projects have real CI.                       |
| **Version 2 Improvement** | Add a second automated test covering a different feature.                             |
| **Stretch Challenge**     | Make deployment fully automatic on a passing test run.                                |
| **Presentation Activity** | Deliberately break something, show CI catching it before deploy.                      |
| **Portfolio Artifact**    | A screenshot of a CI run — one pass, one caught failure.                              |

<span id="w3_10" class="anchor"></span>Week 10 — Team Build: Full Product Sprint

|                           |                                                                                           |
|---------------------------|-------------------------------------------------------------------------------------------|
| **Challenge**             | In teams, build one complete full-stack product around a real local problem, in one week. |
| **Product**               | A team-built full-stack MVP addressing a real, locally relevant problem.                  |
| **Engineering Problem**   | Coordinating front-end, back-end, database, and design across a team under a deadline.    |
| **Knowledge Required**    | Full Semester 3 toolkit, applied at team scale.                                           |
| **Programming Concepts**  | Integrating separately-built front-end and back-end pieces.                               |
| **Web/Design Concepts**   | One consistent product experience built by multiple people.                               |
| **STEM Concepts**         | Real product-team engineering — sub-teams, integration, shared ownership.                 |
| **Engineering Skills**    | Task division, merge conflict resolution, integration testing under time pressure.        |
| **Competition Skills**    | Direct hackathon-format practice — mirrors ISEF team category and university hackathons.  |
| **Version 2 Improvement** | Fix integration bugs found on combining sub-team work.                                    |
| **Stretch Challenge**     | Add a predictive or “smart” feature, like a simple recommendation.                        |
| **Presentation Activity** | Full team demo to the whole cohort.                                                       |
| **Portfolio Artifact**    | A system architecture diagram + team contribution log.                                    |

<span id="w3_11" class="anchor"></span>Week 11 — Startup Pitch Sprint

|                           |                                                                                           |
|---------------------------|-------------------------------------------------------------------------------------------|
| **Challenge**             | One week to go from idea to a pitch-ready MVP — like a real startup sprint.               |
| **Product**               | A self-defined full-stack product MVP with a name, target user, and working core feature. |
| **Engineering Problem**   | Ruthless scoping under a hard deadline.                                                   |
| **Knowledge Required**    | Full program toolkit, self-scoped.                                                        |
| **Programming Concepts**  | Student’s choice, optimized for speed over polish.                                        |
| **Web/Design Concepts**   | MVP thinking — the smallest thing that proves the idea works.                             |
| **STEM Concepts**         | Lean product development, a genuine entrepreneurship skill.                               |
| **Engineering Skills**    | Cutting a feature that isn’t working in favor of polishing the core one.                  |
| **Competition Skills**    | Direct hackathon-format practice — this week is a hackathon.                              |
| **Version 2 Improvement** | Cut scope based on what’s actually working by mid-week.                                   |
| **Stretch Challenge**     | Prepare a one-line business model — who pays, and why.                                    |
| **Presentation Activity** | A 3-minute pitch + 2-minute Q&A, judged by instructors and guests.                        |
| **Portfolio Artifact**    | A one-page pitch deck slide.                                                              |

<span id="w3_12" class="anchor"></span>Week 12 — Capstone Demo Day

|                           |                                                                                          |
|---------------------------|------------------------------------------------------------------------------------------|
| **Challenge**             | Present your single best product from the whole program to a public panel.               |
| **Product**               | A polished, live, full-stack product — refined MVP or the strongest build from the year. |
| **Engineering Problem**   | Telling 36 weeks of growth as a 5-minute story.                                          |
| **Knowledge Required**    | The complete program toolkit, synthesized.                                               |
| **Programming Concepts**  | A final polish pass — clean, working, deployed code.                                     |
| **Web/Design Concepts**   | A final design pass — a product that looks and feels finished.                           |
| **STEM Concepts**         | The full engineering design process, told as a narrative.                                |
| **Engineering Skills**    | Technical storytelling, live demoing under real audience pressure.                       |
| **Competition Skills**    | A full dress rehearsal for ISEF, EISTF, hackathon finals, and any pitch competition.     |
| **Version 2 Improvement** | Final revisions from the dress-rehearsal round.                                          |
| **Stretch Challenge**     | Field an unscripted judge question live, without notes.                                  |
| **Presentation Activity** | Public Demo Day — booths/stations, judges circulate, awards given.                       |
| **Portfolio Artifact**    | The complete 36-week portfolio, compiled into a final showcase document.                 |

> **Semester 3 Competition Readiness Review:** Students now hold a genuine end-to-end product skill set — backend, database, auth, security, real-time features, payments, performance, and CI. This is exactly what a strong ISEF Egypt or EISTF submission needs, what EYCC’s advanced web-exploitation track rewards, and what makes a graduate a standout full-stack contributor on any university-hosted hackathon team.

<span id="s7" class="anchor"></span>7. What Makes This Beyond a Typical Coding Course

| **Typical Web Dev Course**                         | **SANEA Web Program**                                                                                                      |
|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Starts with syntax and “Hello World”**           | Starts with a real challenge; syntax emerges from need                                                                     |
| **Organized by topic (HTML, then CSS, then JS)**   | Organized by product (business card, quiz, dashboard, product)                                                             |
| **Projects are isolated tutorials, rarely reused** | Every project is a base that gets iterated on — v1 → v2 → v3                                                               |
| **Little to no debugging instruction**             | A dedicated Debugging Bootcamp week, plus a personal, reused checklist                                                     |
| **Rarely covers deployment, security, or scale**   | Explicit weeks on deployment, auth, security, performance, CI/CD                                                           |
| **Presentation is an afterthought**                | Every week ends in a presentation activity — trained weekly, not once                                                      |
| **No explicit competition mapping**                | Every semester ties to named Egyptian paths: ISEF Egypt, EISTF, EYCC, IC-SIT, STEM Schools Capstone, university hackathons |
| **“Portfolio” is leftover code files**             | A structured artifact every week — 36 pieces by graduation                                                                 |

<span id="s8" class="anchor"></span>8. Portfolio & Assessment Strategy

Each student leaves the program with:

1. **36 portfolio artifacts** — one per week: screenshots, diagrams, recordings, code excerpts.

2. **3 capstone products** — one per semester, each presented publicly.

3. **A personal debugging checklist,** built in Semester 2, refined for the rest of the program.

4. **A final Demo Day showcase document,** suitable for competition submissions, internship applications, and university admissions.

Weekly assessment

Assessment per week is rubric-based across four axes, scored lightly to keep the focus on building:

| **Axis**          | **Guiding question**                                          |
|-------------------|---------------------------------------------------------------|
| **Function**      | Does it work?                                                 |
| **Understanding** | Can the student explain why it works, not just that it works? |
| **Iteration**     | Is v2 a genuine improvement over v1, based on evidence?       |
| **Communication** | Was the presentation clear and confident?                     |

<span id="s9" class="anchor"></span>9. Instructor Notes: Running the Curiosity Gap Correctly

**INSTRUCTOR-FACING**

The entire model depends on one instructor discipline: never explain a concept before a student has hit the wall that creates the need for it.

> **Rule of thumb:** if a student asks “how do I make it do X?” — that is the 10% theory moment. Teach exactly the concept needed to unblock X, in under 15 minutes, then send them straight back to the build. Do not extend the explanation into a broader lecture. The build teaches the depth; the explanation only needs to remove the immediate blocker.
