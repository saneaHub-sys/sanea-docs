# Software Engineering Fundamentals · ages 14–19

Dec 22, 2026 · @Sane3

Product for both levels: a booking system for a PlayStation café or a football pitch. Small venues still book in a notebook or on WhatsApp; the student builds the system they can hand to a real venue.

## Sheet

| Item | Detail |
| --- | --- |
| Language | C++ (g++ and VS Code; online compiler in L1 for students without setup) |
| Length | 2 levels; each 12 sessions × 2 h, one a week |
| Entry | L1 Basic: placement, no experience needed; L2 Advanced: L1 or a placement build |
| Needs | Laptop; free GitHub account; VS Code and g++ installed before L2 |
| Provided by SANEA | Ready phone booking page (HTML) that calls the student's API in L2; students write all logic and the server |
| Leads to | L1: SANEA Smart Systems S1 or SANEA Web S1; L2: required for Web S2 |
| Price | To set |

| Level | Capstone | Adds |
| --- | --- | --- |
| L1 Basic | Console booking system for one venue | Variables, decisions, loops, arrays, vectors, structs, functions, files, testing, Git |
| L2 Advanced | Booking server: customers book from their phones, owner page with password | OOP, data structures (map, queue, stack, sorting, binary search, Big-O), JSON, HTTP API, concurrency |

## Camps

### Maker: Fundamentals Basic

Product: a console booking system for one PlayStation café: shows the day, takes bookings, refuses clashes and saves the day.

| Session | Feature | Knowledge | Done when |
| --- | --- | --- | --- |
| 1 | Show today's schedule | Compile and run, `cout`, strings | Every hour prints with its price |
| 2 | Book a slot | `int`, `double`, `cin`, arithmetic | 2 hours on a PS5 gives the right price |
| 3 | Refuse wrong bookings | `if`/`else`, comparisons | Wrong hour or taken slot refused |
| 4 | A full day of bookings | `while`, `for`, running total | Day's income correct |
| 5 | Schedule as data | `std::vector`, `struct` | New device needs no new code |
| 6 | Save the day and demo | `ofstream`; presenting | Bookings survive a restart; student demos it |

### Maker: Fundamentals Advanced

Product: a booking server that a phone page books through.

| Session | Feature | Knowledge | Done when |
| --- | --- | --- | --- |
| 1 | Booking as a class | Class, constructor, private members | Invalid booking rejected by the class |
| 2 | Find a customer fast | `std::map`, lookup vs loop | Booking found by phone number |
| 3 | Waiting list | `std::queue` | Cancelled slot goes to the first in line |
| 4 | Save as JSON | JSON, nlohmann/json | Saved and reloaded unchanged |
| 5 | Booking API | GET, status codes, cpp-httplib | Phone page shows free slots |
| 6 | Book from the phone and demo | POST, request body | Phone books a slot; schedule updates |

## Week by week

Every week is one feature: Feature → Analyse → Learn → Build → Test → Present.

### L1 Basic: booking system for one venue

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Show today's schedule | Program structure, compile and run, `cout`, strings | Every hour prints with its price, aligned | Building |
| 2 | Book a slot | `int`, `double`, `cin`, arithmetic | 2 hours on a PS5 gives the right price | Problem Solving |
| 3 | Refuse wrong bookings | `if`/`else`, comparison operators | Wrong hour, device or duration refused | Debugging & Testing |
| 4 | Price rules | Logical operators, `switch`, constants | Peak-hour and device prices applied correctly | Problem Solving |
| 5 | A full day of bookings | `while`, `for`, running total | Many bookings, day's income correct | Building |
| 6 | The day as a grid | Arrays, 2D arrays, `std::vector`, indexing | Device × hour grid shows free and taken | Design |
| 7 | Bookings as records | `struct`, vector of structs, search by name | Customer's booking found by name | Design |
| 8 | Organise into functions | Functions, parameters, return values | `main` only calls functions | Technical Decision-Making |
| 9 | Self-test | `assert`, test cases, edge cases | All asserts pass, clashes included | Debugging & Testing |
| 10 | Save the day | `ofstream`, `ifstream` | Bookings survive a restart | Product Thinking |
| 11 | Owner's report | Min, max, average, `std::sort`, `iomanip` | Busiest hour and income match a hand count | Product Thinking |
| 12 | Fix, review, ship | Compiler errors, debugging, Git and GitHub | 3 planted bugs fixed; reviewed change merged; demo given | Communication & Collaboration |

### L2 Advanced: booking server

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Booking as a class | Classes, constructors, encapsulation | Invalid booking rejected by the class | Design |
| 2 | Venue, devices, customers | Composition, vectors of objects, references | Venue holds devices and bookings correctly | Building |
| 3 | Find a customer fast | `std::map`, `std::unordered_map`, Big-O basics | Lookup by phone number; loop vs map timed | Technical Decision-Making |
| 4 | Waiting list | `std::queue` | Cancelled slot goes to the first in line | Problem Solving |
| 5 | Undo | `std::stack` | Owner undoes the last 3 actions | Problem Solving |
| 6 | Busiest times and fast search | Sorting, binary search, lambdas | Sorted report; slot found in O(log n) | Technical Decision-Making |
| 7 | Kinds of bookings | Inheritance, virtual functions (hourly, match package, tournament) | Each kind prices itself through one call | Design |
| 8 | Save as JSON | JSON, nlohmann/json, exceptions | Save then load gives the same data; broken file handled | Debugging & Testing |
| 9 | Organise the project | Header and source files, namespaces, CMake | Builds with one command | Technical Decision-Making |
| 10 | Booking API | cpp-httplib server, GET and POST, JSON | SANEA phone page shows slots and books one | Product Thinking |
| 11 | Two people, one slot | Server as the single source of truth, mutex, owner password | Same slot booked at once: only one succeeds; owner page needs the password | Debugging & Testing |
| 12 | Test, ship, present | Unit tests (doctest), README, Git release | Tests pass; release tagged; demo given, with a real venue if possible | Communication & Collaboration |
