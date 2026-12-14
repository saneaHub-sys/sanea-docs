# Software Engineering Fundamentals · ages 14–19

Dec 14, 2026 · @Sane3

## Sheet

| Item | Detail |
| --- | --- |
| Language | C++ (g++ and VS Code; online compiler for students without setup) |
| Length | 2 modules; each 12 sessions × 2 h |
| Entry | Basic: by placement, no experience needed; Advanced: Basic or placement build |
| Needs | Laptop; free GitHub account |
| Leads to | SANEA Smart Systems or SANEA Web |
| Price | To set |

| Module | Capstone | Adds |
| --- | --- | --- |
| Basic | School canteen order system (console app) | Variables, decisions, loops, structs, vectors, functions, files, Git |
| Advanced | Canteen store server: inventory in JSON, served over HTTP | OOP, memory, JSON, file management, HTTP, testing |

## Camps

### Maker: Fundamentals Basic

Product: a canteen order app that takes an order, checks it and saves the day's sales.

| Session | Feature | Knowledge | Done when |
| --- | --- | --- | --- |
| 1 | Show the menu | Compile and run, `cout`, strings | Every item prints with its price |
| 2 | Take one order | `int`, `double`, `cin`, arithmetic | 2 × item 3 gives the right total |
| 3 | Reject wrong input | `if`/`else`, comparisons | Invalid item number refused |
| 4 | Order many items | `while`, running total | Order ends on 0 with the right total |
| 5 | Menu as data | `struct`, `std::vector` | New item needs no new code |
| 6 | Save sales and demo | `ofstream`; presenting | Sales file has every order; student demos the app |

### Maker: Fundamentals Advanced

Product: a store server that keeps its stock in a JSON file and answers HTTP requests.

| Session | Feature | Knowledge | Done when |
| --- | --- | --- | --- |
| 1 | Product as a class | Class, constructor, private members | Product prints and validates its price |
| 2 | Stock of products | `std::vector` of objects, references | Add, remove and list products |
| 3 | Stock in a JSON file | JSON format, nlohmann/json | Stock saved and reloaded unchanged |
| 4 | Safe file handling | `fstream`, exceptions | Missing or broken file gives a clear message |
| 5 | Stock over HTTP | GET, status codes, cpp-httplib server | Browser shows the stock as JSON |
| 6 | Order over HTTP and demo | POST, request body | Order lowers the stock; student demos with a request tool |

## Week by week

### Basic: school canteen order system

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Show the menu | Program structure, compile and run, `cout`, strings | Every item prints with its price, aligned | Building |
| 2 | Take one order | `int`, `double`, `cin`, arithmetic | 2 × item 3 gives the right total | Problem Solving |
| 3 | Reject wrong input | `if`/`else`, comparison operators | Invalid item and quantity refused | Debugging & Testing |
| 4 | Discount and tax | Logical operators, `switch`, constants | 10% off above EGP 100; tax added once | Problem Solving |
| 5 | Order many items | `while`, `for`, running total | Several items then 0 end the order with the right total | Building |
| 6 | Menu as a list | Arrays, `std::vector`, indexing | Menu printed from a vector | Design |
| 7 | Menu items as records | `struct`, vector of structs, search by name | New item needs no new code | Design |
| 8 | Organise into functions | Functions, parameters, return values | `main` only calls functions | Technical Decision-Making |
| 9 | Self-test | `assert`, test cases, edge cases | All asserts pass | Debugging & Testing |
| 10 | Save the day's sales | `ofstream`, `ifstream` | Report after restart shows every order | Product Thinking |
| 11 | Day report | Min, max, average, `iomanip` | Report matches a hand count | Product Thinking |
| 12 | Fix, review, ship | Compiler errors, debugging, Git and GitHub | 3 planted bugs fixed; reviewed change merged; demo given | Communication & Collaboration |

### Advanced: canteen store server

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Product as a class | Classes, constructors, encapsulation | Invalid price rejected by the class | Design |
| 2 | Stock and orders as objects | Composition, vectors of objects, references | Order lowers stock correctly | Building |
| 3 | Kinds of items | Inheritance, virtual functions | Drink and meal print differently through one call | Design |
| 4 | Safe memory | Pointers, `std::unique_ptr` | No leaks in a memory check | Technical Decision-Making |
| 5 | Save and load stock | `fstream`, file paths, exceptions | Broken file handled without a crash | Debugging & Testing |
| 6 | Stock as JSON | JSON structure, nlohmann/json | Save then load gives the same stock | Building |
| 7 | Organise the project | Header and source files, namespaces, CMake | Builds with one command | Technical Decision-Making |
| 8 | Search and sort stock | `std::map`, STL algorithms, lambdas | Sort by price and search by name work | Problem Solving |
| 9 | Read prices from a web API | HTTP GET, status codes, JSON response | Prices update from the API | Building |
| 10 | Serve the store over HTTP | cpp-httplib server, GET and POST endpoints | Stock and order endpoints answer correctly | Product Thinking |
| 11 | Test and debug | Unit tests (doctest), debugger | All tests pass | Debugging & Testing |
| 12 | Ship and present | README, Git release, demo | Release tagged; demo given | Communication & Collaboration |
