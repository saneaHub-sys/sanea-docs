# SANEA Web Maker · أول خطوة في تطوير الويب Full-Stack · ages 14–19

Dec 14, 2026 · @Sane3

## Sheet

| Item | Detail |
| --- | --- |
| Length | 3 semesters; each 12 sessions × 2 h, one a week |
| Entry | S1 by placement; S2 and S3 after the previous semester or a placement build |
| Needs | Laptop with VS Code and Node.js; free GitHub, Netlify or Vercel, Render accounts |
| Stack | HTML, CSS, JavaScript → React (Vite) → Node.js, Express, PostgreSQL with Prisma, Socket.IO, Vitest, GitHub Actions |
| Data | Fake data only in database and payment work |
| Price | To set |

| Semester | Capstone |
| --- | --- |
| S1 Become a Web Builder | Live website for a local business (a real one when possible), plus a portfolio |
| S2 Become a Front-End Maker | Tournament Manager: React app with its own Express API, used in a real tournament |
| S3 Become a Full-Stack Product Developer | Tournament Platform: deployed with database, accounts, live scores and test-mode payments, plus a pitch |

## Camp: Web Maker Camp

Product: a live sign-up site for a PlayStation or football tournament, which saves every team. Leads to S1, and S2 builds the full tournament app.

| Session | Feature | Knowledge | Done when |
| --- | --- | --- | --- |
| 1 | Tournament page | HTML structure, semantic tags | Page shows game, date, place, prize and rules |
| 2 | Styled for phone and laptop | CSS box model, flexbox, media query | Readable at both sizes |
| 3 | Team sign-up form | Form fields, JavaScript events, validation | Empty name or wrong phone number refused |
| 4 | Sign-up API | Node.js, Express route, JSON file | API stores a team and lists all teams |
| 5 | Teams list goes live | `fetch`, async, showing results | New team appears in the list after submit |
| 6 | Go live and demo | Git, deploy | Public link works; friends sign up; student demos it |

## Week by week

### S1 Become a Web Builder

Two projects: **a website for a local business** (a café, gym, PlayStation shop or tutor), live in week 9, then **my portfolio** (wk 10–12). We try to find a real business for each student; its use of the site is optional. Without one, the student works on a realistic SANEA business case.

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Pick a business; interview the owner or use a SANEA business case | Audience, goals, content list; interview saved as a brief | Owner's goals and content list written; brief saved | Product Thinking |
| 2 | Home page structure | HTML structure, semantic tags | Name, offer, location and contact on the page | Building |
| 3 | The business's look | CSS selectors, box model, colours, fonts | Page matches the business's brand | Design |
| 4 | Phone and laptop layout | Flexbox, grid, media queries | Usable on a phone and a laptop | Building |
| 5 | Menu or price list from data | JavaScript arrays and objects, creating DOM elements | Changing one array updates the page | Building |
| 6 | Booking request by WhatsApp | Form events, validation, building a WhatsApp link | Valid form opens WhatsApp with the message filled | Product Thinking |
| 7 | 'Open now' badge | Date and time, conditions | Badge correct at any hour of the week | Technical Decision-Making |
| 8 | Photo gallery with filters | `filter`, `map`, markup from data | Filters show the right photos | Building |
| 9 | Fast, accessible, live | Alt text, contrast, Lighthouse, Git, static hosting | Lighthouse issues fixed; live link works (offered to the owner when a real business takes part) | Debugging & Testing |
| 10 | Portfolio: projects from data | Reusing S1 code, JSON data | Portfolio lists the business site and camp project | Building |
| 11 | Portfolio feedback from 3 visitors | User testing, fixing from notes | Top 3 fixes made | Debugging & Testing |
| 12 | Present the business site and portfolio | Presenting a product and its user | Both presented; owner's feedback shown when a real business took part | Communication & Collaboration |

### S2 Become a Front-End Maker

One product: **Tournament Manager**, a React app that runs a real PlayStation or football tournament: teams, fixtures, results and standings.

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Plan the app | Screens, data model (teams, matches), feature list | Screens and data model approved | Design |
| 2 | Teams page in components | React with Vite, components, props, state | Teams shown from state through components | Building |
| 3 | Add and edit teams | Controlled inputs, validation | Teams added, edited and removed | Building |
| 4 | Fixture generator | Round-robin algorithm, arrays | Every team plays every other team once | Problem Solving |
| 5 | Results and live standings | Derived state, sorting, tie rules | Table updates after each result | Problem Solving |
| 6 | Pages for teams, fixtures and table | React Router, routes, links | Each page has its own address | Design |
| 7 | Stats charts | Chart library, data from state | Goals per team charted | Building |
| 8 | Works without internet at the venue | Local storage, service worker | App keeps working offline | Product Thinking |
| 9 | Own API | Node.js, Express routes, JSON, `fetch` | React app reads and saves through the API | Design |
| 10 | Organiser login | Conditional rendering, protected routes, auth concepts | Only the organiser can enter results | Technical Decision-Making |
| 11 | Debug and refactor | Dev tools, code review, refactoring | Planted bugs fixed; same behaviour, cleaner code | Debugging & Testing |
| 12 | Run a real tournament | Live use, written spec, presenting | Tournament run with the app; spec presented | Communication & Collaboration |

### S3 Become a Full-Stack Product Developer

One product: **Tournament Platform**. The S2 app becomes a full-stack product other organisers can use: accounts, a database, live scores and entry fees, then a pitch.

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Real backend | Express middleware, npm scripts, project structure | Server answers the app's requests | Building |
| 2 | Real database | PostgreSQL, Prisma schema and migrations, CRUD | Tournaments survive a restart | Problem Solving |
| 3 | App on its own database | CORS, environment config, Vite proxy | Front end reads and writes the database | Building |
| 4 | Organiser and player accounts | bcrypt, sessions or JWT, roles | Signup and login with hashed passwords | Product Thinking |
| 5 | Security pass | Injection, XSS, checking roles on the server | Audit issues fixed | Debugging & Testing |
| 6 | Live scores | Socket.IO, rooms | Score updates on every phone at once | Building |
| 7 | Entry fee checkout (test mode) | Paymob or Stripe test mode, payment states | Test payment confirms a team; no real money | Technical Decision-Making |
| 8 | Fast under load | Load testing (autocannon), indexes | Measured speed-up | Building |
| 9 | Tests and CI | Vitest, Supertest, GitHub Actions | Tests run on every push | Design |
| 10 | Two real organisers use it | User testing, fix list | Top 3 issues from organisers fixed | Product Thinking |
| 11 | Name, price, landing page | Pricing, landing page, 30-second demo | Landing page and demo published | Communication & Collaboration |
| 12 | Demo Day | Whole program toolkit | Live platform demoed and pitched | Communication & Collaboration |
