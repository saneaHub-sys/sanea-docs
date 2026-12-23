# SANEA Software Maker · أول خطوة في هندسة البرمجيات · ages 14–19

Three modules at university scope, each with its own product for a real user. Two tracks with the same weeks and products: **C++** or **Python**, chosen at registration.

## Sheet

| Item | Detail |
| --- | --- |
| Tracks | C++ (g++, VS Code, CMake) or Python (Python 3, VS Code, venv and pip); the same features every week, only the tools differ |
| Length | 3 modules; each 12 sessions × 2 h, one a week |
| Entry | Direct registration, no camp. M1: no experience needed; M2 and M3: the previous module or a placement build. Newcomers can start with the Booking System in 3 Hours workshop (free for enrolled students, run during M1) |
| Needs | Laptop; free GitHub and Render accounts; a free AI API key in M3 (Gemini free tier) |
| Provided by SANEA | Ready customer chat page and owner orders page (HTML) that call the student's API in M3; students write all logic and the server |
| Safety | No real customer phone numbers or payment data; the AI answers only from the shop's own data; usage limit set on every key |
| Real shop | We try to find a real local shop for each student; using the product is up to the owner and not required. Without one, the student works on a realistic SANEA shop case. Owner sign-off in the Maker Record when a real shop uses it |
| Leads to | M1: SANEA IoT Maker S1 or SANEA Web Maker S1; M1 also required for Web Maker S2 |
| Price | To set |

| Module | Product | Scope |
| --- | --- | --- |
| M1 Fundamentals | **Shop Cashier**: sales program for a local shop (a real one when possible), with receipt and daily report | University Programming 1: types, control flow, functions, recursion, memory, files, debugging |
| M2 OOP and Data Structures | **Delivery Dispatcher**: orders, drivers, a map of the neighbourhood and the fastest route | Full OOP; linked list, stack, queue, hash table, heap, BST and graph built from scratch; sorting; Big-O |
| M3 Real-world software | **AI Shop Assistant**: answers customers from the shop's own data and takes orders; offered to a real shop when possible | JSON, HTTP, own API, tests, build tools, API integration with an AI model, deploy |

## Week by week

Every week is one feature: Feature → Analyse → Learn → Build → Test → Present.

### M1 Fundamentals: Shop Cashier

| Wk | Feature | Knowledge | C++ | Python | Done when | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Show the products | Program structure, compiling vs interpreting, types, input and output | g++, `cout`, `cin` | `print`, `input` | Product list prints with prices, aligned | Building |
| 2 | Ring up an item | Operators, casting, money in piastres, not floating point | `int`, `static_cast` | `int`, `round` | Quantity × price is exact to the piastre | Problem Solving |
| 3 | Refuse wrong input | `if`/`else`, `switch`/`match`, logical operators, validation | `switch` | `match` | Wrong code, quantity or price refused | Debugging & Testing |
| 4 | A receipt with many items | `while`, `for`, `break`, `continue`, running total | | | Many items, correct total | Building |
| 5 | Product catalogue | Arrays and lists, indexing, linear search | `std::vector` | `list` | Item found by code or name | Building |
| 6 | Print the receipt | Strings, formatting | `std::string`, `iomanip` | f-strings | Receipt matches a shop's paper receipt | Design |
| 7 | Split into functions | Functions, parameters by value and by reference, scope, call stack | references `&` | mutability | `main` only calls functions | Technical Decision-Making |
| 8 | Change in the fewest notes | Recursion vs loops, greedy method | | | Change correct for 20 test amounts | Problem Solving |
| 9 | Catalogue grows while running | Memory: stack and heap | pointers, `new`/`delete` | references, copies, `id()` | Products added at run time without errors | Technical Decision-Making |
| 10 | Save the day | File input and output, CSV | `fstream` | `csv` | Sales survive a restart | Product Thinking |
| 11 | Bug hunt | Debugger, `assert`, test cases, edge cases | gdb | pdb | Planted bugs found and fixed | Debugging & Testing |
| 12 | Daily report and demo | Min, max, totals, sorting, first look at Big-O, Git and GitHub | `std::sort` | `sorted` | Report matches a hand count; demo given (to the shop owner when possible) | Communication & Collaboration |

### M2 OOP and Data Structures: Delivery Dispatcher

| Wk | Feature | Knowledge | C++ | Python | Done when | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Order and driver as classes | Classes, constructors, encapsulation, invariants | | | Invalid order rejected by the class | Design |
| 2 | Object lifetime | Copying, comparing, printing objects | destructors, rule of 3/5, RAII | dunder methods, `@property` | Copies and comparisons behave as designed | Technical Decision-Making |
| 3 | Kinds of orders (food, pharmacy, parcel) | Inheritance, abstract classes, polymorphism | `virtual` | `abc.ABC` | Each kind prices itself through one call | Design |
| 4 | Reusable containers | Generics, operator overloading | templates | type hints, `Protocol` | One container type holds orders and drivers | Design |
| 5 | Order list | Linked list (singly and doubly) from scratch | | | Insert, delete and search pass all tests | Building |
| 6 | Kitchen queue and undo | Stack, queue and circular buffer from scratch | | | First in, first out; last 3 actions undone | Building |
| 7 | Find a customer fast | Hash table from scratch: hashing, collisions, load factor | compared with `unordered_map` | compared with `dict` | Lookup by phone number; loop vs hash timed | Technical Decision-Making |
| 8 | Urgent orders first | Binary heap and priority queue from scratch | | | Urgent order always served first | Problem Solving |
| 9 | Orders by time | Binary search tree, traversals, idea of balanced trees | `std::map` | `bisect` | Orders listed in time order; range query works | Problem Solving |
| 10 | Map of the neighbourhood | Graphs: adjacency list, BFS, DFS | | | All reachable streets found from the shop | Building |
| 11 | Fastest route | Dijkstra with a heap, Big-O analysis, benchmark | | | Shortest route correct on a test map; run time measured | Problem Solving |
| 12 | Sort orders and ship | Merge sort and quick sort from scratch, exceptions | | | Sorts match the library; demo given | Communication & Collaboration |

### M3 Real-world software: AI Shop Assistant

Small shops get the same questions all day ("بكام؟", "فاتحين؟", "عندكم توصيل؟") and lose orders when nobody answers fast. The student builds an assistant that answers from the shop's own data, turns a message into an order, and offers it to a real shop when one agrees.

| Wk | Feature | Knowledge | C++ | Python | Done when | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Pick a shop; interview the owner or use a SANEA shop case | Top 10 customer questions saved as a brief; project set-up and build tool | CMake | venv, pip | Brief saved; project builds with one command | Product Thinking |
| 2 | Shop data in a file | JSON: menu, prices, hours, delivery; read and write | nlohmann/json | `json` | Shop data loads and saves without loss | Building |
| 3 | Rule-based answers, no AI | Answering "open?" and "how much is X?" from the data; where rules stop working | | | Rule answers correct; failed questions listed | Problem Solving |
| 4 | Data from the internet | HTTP: GET, status codes, reading JSON from a public API | cpp-httplib | `requests` | Public API read; errors handled | Building |
| 5 | The shop's API | Server with `/ask` and `/order`; orders saved as JSON | cpp-httplib | Flask | Both routes answer from a browser or phone | Design |
| 6 | Check the code works | Unit tests for prices, hours and orders | doctest | pytest | All tests pass | Debugging & Testing |
| 7 | First AI call | API key in a `.env` file, sending a question, reading the reply | HTTP POST | SDK | AI replies through the student's server | Building |
| 8 | AI answers from the shop's data only | Shop data in the prompt; "I'll ask the owner" when the answer is not there | | | 10 real questions answered correctly; no made-up prices | Technical Decision-Making |
| 9 | AI turns a message into an order | "عايز 2 شاورما وبيبسي" → JSON order with prices; checked before saving | | | 10 test messages give correct orders | Problem Solving |
| 10 | Chat page and orders page | SANEA's customer chat page and owner orders page call the student's API | | | Customer orders from a phone; owner sees it | Product Thinking |
| 11 | Test with 5 users | User testing (classmates, family or the shop's customers), top 3 fixes, usage limit for cost | | | Top 3 issues fixed; limit set | Debugging & Testing |
| 12 | Deploy and Demo Day | Deploy on Render, offer the link to the shop owner, present | | | Live link demoed; owner sign-off if a real shop uses it | Communication & Collaboration |
