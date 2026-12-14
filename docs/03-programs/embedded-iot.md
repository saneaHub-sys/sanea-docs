---
id: SANEA-PRG-EMB
title: "SANEA Embedded & IoT program"
version: 0.3.0
status: review
owner: Aya
updated: 2026-12-14
---

<img src="../../assets/media/SANEA-PRG-EMB/media/e7c3f095413dabb6099e7974000185697dfd1621.png" title="SANEA logo" style="width:1.5625in;height:1.53125in" alt="SANEA | صانع logo (provisional crop)" />

Learn by Building \| <span dir="rtl">نتعلم لنصنع</span>

**PROGRAM DOCUMENT · SANEA EMBEDDED & IoT**

Embedded & IoT Product Program

A Build-First Engineering Program for Ages 14–19

| **Document**         | Program curriculum document (SANEA standard format) — instructor- and management-facing |
|----------------------|-----------------------------------------------------------------------------------------|
| **Program**          | Embedded & IoT Product Program — three semesters, 12 weeks each                         |
| **Language**         | English                                                                                 |
| **Version / status** | v0.2 — revised for release review                                                       |
| **Date**             | 13 December 2026                                                                        |
| **Source**           | Revision of v0.1 (13 October 2026); editor notes resolved                               |

Contents

**1 [Program Philosophy](#s1)**

**2 [Program Structure at a Glance](#s2)**

**3 [The Egypt Competition Landscape](#s3)**

**4 [Semester 1 — Become a Builder](#sem1)**

> [W1 SOS Rescue Light](#w1_1) · [W2 Smart Traffic Light](#w1_2) · [W3 Automatic Door](#w1_3) · [W4 Smart Lamp](#w1_4) · [W5 Security Alarm](#w1_5) · [W6 Robot Chassis & Drivebase](#w1_6) · [W7 Line Follower Robot](#w1_7) · [W8 Obstacle-Avoiding Robot](#w1_8) · [W9 Bluetooth-Controlled Robot](#w1_9) · [W10 Smart Parking System](#w1_10) · [W11 Robot Challenge Arena](#w1_11) · [W12 Capstone: "My Invention"](#w1_12)

**5 [Semester 2 — Become an Embedded Engineer](#sem2)**

> [W1 Weather Station](#w2_1) · [W2 Smart Thermostat / Fan Controller](#w2_2) · [W3 Interrupt-Driven Smart Doorbell](#w2_3) · [W4 Multi-Sensor Dashboard](#w2_4) · [W5 RFID Access Control](#w2_5) · [W6 Robotic Arm](#w2_6) · [W7 Two-Way Serial Communication Device](#w2_7) · [W8 Custom PCB Mini Project](#w2_8) · [W9 Battery-Powered Portable Device](#w2_9) · [W10 Debugging Bootcamp](#w2_10) · [W11 Advanced Integration Robot](#w2_11) · [W12 Capstone: Embedded Product Review](#w2_12)

**6 [Semester 3 — Become an IoT Product Developer](#sem3)**

> [W1 WiFi Weather Station 2.0](#w3_1) · [W2 MQTT Smart Home Node](#w3_2) · [W3 Firebase Realtime Plant Monitor](#w3_3) · [W4 Web Dashboard](#w3_4) · [W5 Mobile App Control](#w3_5) · [W6 Data Logging System](#w3_6) · [W7 OTA (Over-the-Air) Update Device](#w3_7) · [W8 IoT Security Camera / Motion Alert System](#w3_8) · [W9 Edge AI Introduction](#w3_9) · [W10 Integrated Smart City / Smart Agriculture Project](#w3_10) · [W11 Startup Prototype Sprint](#w3_11) · [W12 Capstone Demo Day](#w3_12)

**7 [What Makes This Beyond a Typical Arduino Course](#s7)**

**8 [Portfolio & Assessment Strategy](#s8)**

**9 [Instructor Notes: Running the “Curiosity Gap” Correctly](#s9)**

> **Reading guide.** Sections 1–3 and 7–8 describe the program as a whole. Sections 4–6 hold one module card per week (36 in total). Section 9 is instructor-facing guidance, including safety.

<span id="s1" class="anchor"></span>1. Program Philosophy

**SANEA Embedded & IoT does not teach subjects. It builds engineers.**

The loop that drives every single week:

**Challenge → Build v1 → Curiosity → Just-in-time Knowledge → Build v2 → Engineering Reflection → Present → Next Challenge**

Students never sit through a lecture before they’ve broken something. They open a challenge brief, get parts in their hands, and build something that half-works in the first hour. The gaps in that half-working prototype are what create the appetite for a concept — a function, a sensor, a protocol. We only teach into an appetite that already exists.

> **Time allocation, as the weekly default:** 70% building · 20% testing/debugging · 10% theory (delivered as a 10–15 minute “unlock,” not a lecture). Two weeks shift the balance on purpose: Semester 2 Week 8 (soldering, almost all hardware) and Semester 3 Week 4 (Web Dashboard, almost all software).

The guiding question for every module is never “What are we teaching?” It is always **“What are they building, and what will they be forced to discover?”**

<span id="s2" class="anchor"></span>2. Program Structure at a Glance

| **Semester** | **Theme**                       | **Identity Shift**                              | **Weeks** | **Core Deliverable**                                                  |
|--------------|---------------------------------|-------------------------------------------------|-----------|-----------------------------------------------------------------------|
| **1**        | Become a Builder                | "I can build robots."                           | 12        | A working robot + personal invention, presented at a mini STEM fair   |
| **2**        | Become an Embedded Engineer     | "I can design and debug real embedded systems." | 12        | An integrated multi-sensor embedded product with a custom PCB element |
| **3**        | Become an IoT Product Developer | "I can ship a connected product."               | 12        | A cloud-connected IoT product with a dashboard, pitched to judges     |

Three semesters = 36 challenges = 36 shipped builds = 36 portfolio artifacts by graduation.

**Who it is for:** ages 14–19, from grade 9 to the first year of university. No prior coding or electronics is needed for Semester 1; Software Engineering Fundamentals is recommended first.

**Schedule:** each semester is one 3-month module of 12 weekly sessions, 2 hours each (24 contact hours). One week = one challenge.

**Group size:** 10–12 students per instructor, so every student gets hands-on coaching during the build.

**Mode:** live groups online across Egypt, or in person or hybrid in Greater Cairo and Monufia. Online hardware work starts on the Wokwi simulator.

**Evidence:** reviewed builds become Maker Record | سجل الصانع entries (domain, four scores, guidance level); each module ends with Demo Day and a certificate.

**Progression mode:** mastery; the next lesson opens when the lesson quiz is passed and all tasks are submitted.

**Price (EGP per month):** Semester 1 1,000, Semester 2 1,200, Semester 3 1,300.

**Entry and progression:** Semester 1 is open entry. Semester 2 requires Semester 1 or a short placement build (wire and program a sensor-driven Arduino circuit). Semester 3 requires Semester 2 or an equivalent placement. Students completing SANEA Discover Level 6 may take the Semester 1 placement and join an accelerated group.

**Hardware:** each student buys and keeps their own kit (Arduino in Semester 1, a microcontroller and component kit in Semester 2, ESP32 and sensors in Semester 3). SANEA shares the exact parts list before each semester. Kits are not included in tuition. Students also need a laptop.

**Version 2 and Stretch:** every week targets a working v1 in the session. Version 2 is started in class and may be finished at home with the student-owned kit. The Stretch Challenge is optional extension work for faster students.

<span id="s3" class="anchor"></span>3. The Egypt Competition Landscape

This program is built to feed directly into the real competitions Egyptian students can enter today. Below is the landscape as known at the time of writing (December 2026). Names, seasons, age limits and organizers change, so the competition lead re-verifies each entry with the organizer before every season — every reference in this document to “competition skills” points back to one of these.

| **Competition**                                                     | **Format**                                                                                                                        | **Age / Grade**                                          | **Egypt Season (typical)**                                     | **What It Rewards**                                                                                                                   |
|---------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **FIRST LEGO League (FLL) Egypt — Explore & Challenge**             | Robot-game missions + Innovation Project, run under the patronage of the Ministry of Education, hosted at Bibliotheca Alexandrina | Ages 4–16 (our program targets the upper Challenge band) | Kickoff ~August, national finals ~February                     | Robot design, autonomous missions, research project, core-values teamwork                                                             |
| **VEX Robotics Egypt (VEX IQ & VEX V5)**                            | National Qualifier under the Ministry of Youth and Sports, feeds into VEX Worlds                                                  | Middle/high school (VEX IQ younger, V5 older)            | Qualifiers ~Nov–Dec, National ~February                        | Drivebase design, driver skills, autonomous programming, engineering notebook, judged interviews                                      |
| **FIRST Tech Challenge (FTC) — Egypt Open**                         | Alliance-format robot competition, part of the global FIRST network                                                               | High school (14–18)                                      | Egypt Open ~early July                                         | Robot design/build/code under a new annual game, alliance strategy, judged awards                                                     |
| **FIRST Global Challenge — Team Egypt**                             | International robotics olympiad, one national team represents Egypt                                                               | High school, national selection                          | Selection through the year; event mid-year                     | Advanced robotics, international representation, cross-team collaboration                                                             |
| **RoboCupJunior Egypt**                                             | Rescue Line, Rescue Maze, and Soccer leagues — project-oriented and education-focused                                             | Primary through secondary/undergrad                      | Spring national event, feeds into RoboCup international        | Autonomous line/maze navigation, robust sensor-driven robots — directly built by our Semester 1–2 line-follower and maze-solver weeks |
| **ISEF Egypt (run by ASTF — Arab Science & Technology Foundation)** | Original research project, individual or teams of up to 3, 17 scientific fields, advances to Intel ISEF international             | Ages 14–19 (grade 9 to first year of university)         | Regional exhibitions through the year, national judging ~Q1–Q2 | Original research, scientific methodology, data, poster/board presentation, judge Q&A                                                 |
| **EISTF (Egyptian Association for Science and Engineering)**        | One of the largest international science & engineering fairs hosted in Egypt                                                      | High school & college                                    | Spring                                                         | Research depth, innovation, cross-category competition against international entrants                                                 |
| **Egyptian STEM Schools "Grand Challenge" Capstone**                | Ministry of Education STEM-school-track capstone requirement, real-world problem framing                                          | STEM-school students, grades 10–12                       | Full academic year, presented at year-end                      | End-to-end engineering design process applied to a real local problem (e.g., water, energy)                                           |
| **Technoxian Egypt (World Robotics Championship, Egypt leg)**       | International robotics championship with an Egypt event                                                                           | School-age through youth                                 | ~June                                                          | Multi-category robotics (racing, combat, drone, etc.), competitive showmanship                                                        |
| **IC-SIT (IEEE Egypt AP-S/MTT-S, Alexandria)**                      | Invention/innovation exhibition and judged competition for secondary + university students                                        | Secondary school through university                      | ~July, hybrid (in-person/online)                               | Original invention, exhibition-style presentation, engineering + business framing                                                     |
| **Robotics for Good Youth Challenge — Egypt (UN "AI for Good")**    | Robot + AI solution to a themed global challenge (e.g., food security), national event feeds a global finale                      | Ages 10–18                                               | Aligned with the global AI for Good calendar                   | Applying robotics/AI to a real social problem, presenting to an international panel                                                   |
| **British Council Robotics Competition**                            | Autonomous racing robot challenge for partner schools, with a Coventry University masterclass track                               | Partner-school students                                  | Runs through the school year, finals ~mid-February             | Autonomous racing robot design, mentorship-track technical growth                                                                     |

Two clusters matter most for how this program is sequenced:

1. **Robot-competition cluster** (FLL, VEX, FTC, RoboCupJunior, Technoxian, British Council) — rewards a physically robust, sensor-driven, autonomous robot plus a confident judged interview. This is exactly what Semesters 1–2 are built around.

2. **Research/innovation-fair cluster** (ISEF Egypt, EISTF, STEM Schools Capstone, IC-SIT, Robotics for Good) — rewards an original problem, real data, and a defensible engineering story. This is exactly what Semester 3’s IoT data-logging, dashboard, and pitch weeks are built around.

What Each Semester Prepares For

Egyptian robotics nationals cluster around November–February, and research/innovation fairs cluster around Q1–Q2 (roughly January–July). Round 1 starts with the second school term in Q1 2027, so each group's competition entry is planned from its own start month. What each semester prepares students for:

| **Program Phase**                                             | **Length**     | **What Students Walk In With**                                                                                                                                                                                                         |
|---------------------------------------------------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Semester 1 (Weeks 1–12) — Become a Builder**                | Months 1–3       | A tuned drivebase, line follower, and obstacle robot — ready to form or join an FLL/VEX/RoboCupJunior rookie team                                                                                      |
| **Semester 2 (Weeks 1–12) — Become an Embedded Engineer**     | Months 4–6       | Sensor integration, debugging discipline, and a soldered build — exactly the reliability robotics nationals (VEX/FLL finals, RoboCupJunior) demand, plus early research-project skills for an ISEF Egypt / EISTF submission |
| **Semester 3 (Weeks 1–12) — Become an IoT Product Developer** | Months 7–9       | A cloud-connected product, a real logged dataset, and a rehearsed judge-facing pitch — ready for ISEF Egypt, EISTF, STEM Schools Capstone, IC-SIT, or Robotics for Good                                          |

This alignment is revisited explicitly at the end of every semester in a “Competition Readiness Review,” now naming the specific Egyptian competitions each cohort is ready for (see Sections 4–6).

<span id="sem1" class="anchor"></span>4. Semester 1 — Become a Builder

| **Identity outcome**                  | Every student finishes able to say, unprompted, "I can build robots."                                                                                                                       |
|---------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Hardware core (tools & equipment)** | Arduino Uno/Nano, breadboard, LEDs, resistors, buzzer, servo, DC motors + motor driver, ultrasonic sensor, IR sensors, PIR sensor, LDR, HC-05/06 Bluetooth module, basic robot chassis kit. |

<span id="w1_1" class="anchor"></span>Week 1 — SOS Rescue Light

|                           |                                                                                                               |
|---------------------------|---------------------------------------------------------------------------------------------------------------|
| **Challenge**             | A hiker is lost at night with only a flashlight. Build a device that automatically signals SOS in Morse code. |
| **Product**               | Blinking distress-signal device.                                                                              |
| **Engineering Problem**   | How do you make a light "say" something without a screen?                                                     |
| **Knowledge Required**    | Digital output, timing, breadboarding.                                                                        |
| **Programming Concepts**  | Variables, digitalWrite, delay, sequencing.                                                                   |
| **Electronics Concepts**  | LED polarity, resistors (current limiting), breadboard rails.                                                 |
| **STEM Concepts**         | Encoding information as signals; basic circuits.                                                              |
| **Engineering Skills**    | Reading a datasheet pinout, safe circuit assembly.                                                            |
| **Competition Skills**    | Clear technical explanation of a simple system (FLL judging basics).                                          |
| **Version 2 Improvement** | Make the pattern editable via a button (custom message).                                                      |
| **Stretch Challenge**     | Encode and decode a teammate's name in Morse.                                                                 |
| **Presentation Activity** | 60-second "pitch" of what the device does and why it matters.                                                 |
| **Portfolio Artifact**    | Circuit photo + Morse code sequence diagram.                                                                  |

<span id="w1_2" class="anchor"></span>Week 2 — Smart Traffic Light

|                           |                                                                                     |
|---------------------------|-------------------------------------------------------------------------------------|
| **Challenge**             | Your neighborhood intersection is chaos. Design a working traffic light controller. |
| **Product**               | 3-LED traffic light with realistic timing logic.                                    |
| **Engineering Problem**   | Sequencing multiple outputs with different durations and no conflicts.              |
| **Knowledge Required**    | State sequencing, timing control.                                                   |
| **Programming Concepts**  | if/else, constants, state representation.                                           |
| **Electronics Concepts**  | Multiple LED circuits, common ground.                                               |
| **STEM Concepts**         | Traffic systems as an engineered process; safety-critical timing.                   |
| **Engineering Skills**    | Requirements gathering ("what does a real light actually do?").                     |
| **Competition Skills**    | Systems thinking, real-world problem framing (STEM fair pitch).                     |
| **Version 2 Improvement** | Add a pedestrian crossing button that interrupts the cycle.                         |
| **Stretch Challenge**     | Add a 4-way intersection with two independent light sets.                           |
| **Presentation Activity** | Explain the light's logic using a flowchart drawn by hand.                          |
| **Portfolio Artifact**    | Flowchart + working code snippet.                                                   |

<span id="w1_3" class="anchor"></span>Week 3 — Automatic Door

|                           |                                                                           |
|---------------------------|---------------------------------------------------------------------------|
| **Challenge**             | Build a door that opens itself when someone approaches.                   |
| **Product**               | Servo-driven automatic door with motion sensing.                          |
| **Engineering Problem**   | Converting a sensor reading into a mechanical action.                     |
| **Knowledge Required**    | Sensor input, servo control, thresholding.                                |
| **Programming Concepts**  | Reading digital/analog input, mapping input to output, functions (intro). |
| **Electronics Concepts**  | PIR sensor wiring, servo motor control (PWM signal).                      |
| **STEM Concepts**         | Input–process–output model of a system.                                   |
| **Engineering Skills**    | Mechanical mounting, calibration/tuning of a threshold.                   |
| **Competition Skills**    | Demonstrating an autonomous behavior on demand (FTC/FLL style).           |
| **Version 2 Improvement** | Add a "hold open" timer and an obstruction re-trigger.                    |
| **Stretch Challenge**     | Add a keypad override for manual open/close.                              |
| **Presentation Activity** | Live demo with a teammate walking through the sensor field.               |
| **Portfolio Artifact**    | Short demo video + wiring diagram.                                        |

<span id="w1_4" class="anchor"></span>Week 4 — Smart Lamp

|                           |                                                                                       |
|---------------------------|---------------------------------------------------------------------------------------|
| **Challenge**             | Design a lamp that adjusts itself to the room's light level.                          |
| **Product**               | Auto-dimming smart lamp.                                                              |
| **Engineering Problem**   | Producing a continuous, proportional response instead of on/off.                      |
| **Knowledge Required**    | Analog sensing, PWM dimming.                                                          |
| **Programming Concepts**  | analogRead, analogWrite, map(), functions (formalized).                               |
| **Electronics Concepts**  | LDR voltage divider, PWM for brightness control.                                      |
| **STEM Concepts**         | Analog vs. digital signals; proportional control.                                     |
| **Engineering Skills**    | Calibrating a sensor against real-world conditions.                                   |
| **Competition Skills**    | Energy-efficiency framing for a sustainability-themed STEM fair.                      |
| **Version 2 Improvement** | Add manual override + "night light" minimum brightness.                               |
| **Stretch Challenge**     | Log brightness changes over a day using Serial.print.                                 |
| **Presentation Activity** | Before/after demo in bright vs. dark conditions.                                      |
| **Portfolio Artifact**    | Graph of light level vs. brightness output (hand-drawn or Serial Plotter screenshot). |

<span id="w1_5" class="anchor"></span>Week 5 — Security Alarm

|                           |                                                                             |
|---------------------------|-----------------------------------------------------------------------------|
| **Challenge**             | A "burglar" (teammate) is trying to sneak into a protected zone. Stop them. |
| **Product**               | Motion + entry-triggered alarm system.                                      |
| **Engineering Problem**   | Combining multiple sensors into one reliable trigger condition.             |
| **Knowledge Required**    | Multi-input logic, buzzer/output control.                                   |
| **Programming Concepts**  | Boolean logic (&&, \|\|), functions with parameters.                        |
| **Electronics Concepts**  | IR break-beam or PIR + buzzer + LED indicator circuit.                      |
| **STEM Concepts**         | Redundancy and false-positive/false-negative tradeoffs.                     |
| **Engineering Skills**    | Testing a system against adversarial conditions.                            |
| **Competition Skills**    | Live "attack and defend" demo — strong for judged interviews.               |
| **Version 2 Improvement** | Add an arm/disarm keypad code.                                              |
| **Stretch Challenge**     | Add an SMS/Bluetooth alert stub (prep for Week 9).                          |
| **Presentation Activity** | Team runs a live "break-in attempt" for the class.                          |
| **Portfolio Artifact**    | Truth table of trigger conditions + circuit photo.                          |

<span id="w1_6" class="anchor"></span>Week 6 — Robot Chassis & Drivebase

|                           |                                                                                        |
|---------------------------|----------------------------------------------------------------------------------------|
| **Challenge**             | Every robot needs a body. Build and tune a two-motor drivebase that can move straight. |
| **Product**               | Motorized chassis with reliable, calibrated movement.                                  |
| **Engineering Problem**   | Two motors rarely spin at exactly the same speed — how do you fix that?                |
| **Knowledge Required**    | DC motor driver control, motor calibration.                                            |
| **Programming Concepts**  | Functions for moveForward(), turnLeft(), stop(); loops (intro).                        |
| **Electronics Concepts**  | H-bridge/motor driver wiring, power distribution, separate motor power supply.         |
| **STEM Concepts**         | Mechanical assembly, center of gravity, friction.                                      |
| **Engineering Skills**    | Iterative calibration (trim values per motor).                                         |
| **Competition Skills**    | VEX/FTC-style drivebase construction and tuning.                                       |
| **Version 2 Improvement** | Add speed ramping (soft start/stop) to reduce jerk.                                    |
| **Stretch Challenge**     | Program a square-path autonomous route using only timing.                              |
| **Presentation Activity** | Straight-line accuracy test, measured in cm of drift.                                  |
| **Portfolio Artifact**    | Chassis build photos + drift measurement log.                                          |

<span id="w1_7" class="anchor"></span>Week 7 — Line Follower Robot

|                           |                                                                              |
|---------------------------|------------------------------------------------------------------------------|
| **Challenge**             | Get your robot to follow a track without leaving it.                         |
| **Product**               | IR-sensor-guided line-following robot.                                       |
| **Engineering Problem**   | Continuous correction based on live sensor feedback.                         |
| **Knowledge Required**    | IR reflectance sensing, basic feedback control.                              |
| **Programming Concepts**  | while/for loops (now essential, not optional), conditionals nested in loops. |
| **Electronics Concepts**  | IR sensor array wiring, sensor placement geometry.                           |
| **STEM Concepts**         | Feedback loops — the core idea behind almost all control systems.            |
| **Engineering Skills**    | Systematic tuning (sensor gap, speed, turn sharpness).                       |
| **Competition Skills**    | Direct FLL/line-following-competition prep.                                  |
| **Version 2 Improvement** | Add proportional turning (sharper correction the further off-line).          |
| **Stretch Challenge**     | Handle a track with a full 90° corner and a gap.                             |
| **Presentation Activity** | Timed track run — leaderboard on the classroom wall.                         |
| **Portfolio Artifact**    | Track-run time log across iterations (shows improvement).                    |

<span id="w1_8" class="anchor"></span>Week 8 — Obstacle-Avoiding Robot

|                           |                                                                                                |
|---------------------------|------------------------------------------------------------------------------------------------|
| **Challenge**             | Send your robot into a cluttered room and have it navigate without crashing.                   |
| **Product**               | Ultrasonic-sensor-based autonomous obstacle avoider.                                           |
| **Engineering Problem**   | Making real-time decisions from noisy distance data.                                           |
| **Knowledge Required**    | Ultrasonic ranging, decision trees in code.                                                    |
| **Programming Concepts**  | Nested conditionals, functions returning values, arrays (intro, for storing distance history). |
| **Electronics Concepts**  | Ultrasonic sensor timing/wiring, sensor mounting for accurate readings.                        |
| **STEM Concepts**         | Sensor noise and filtering (simple averaging).                                                 |
| **Engineering Skills**    | Failure analysis — why did it hit the wall? Root-causing.                                      |
| **Competition Skills**    | Autonomous navigation, a core FTC/VEX skills-challenge element.                                |
| **Version 2 Improvement** | Add a servo-mounted "sweeping" sensor for a wider field of view.                               |
| **Stretch Challenge**     | Navigate a maze and reach a marked "exit" zone.                                                |
| **Presentation Activity** | Obstacle-course run in front of the class, live commentary by the builder.                     |
| **Portfolio Artifact**    | Maze map with the robot's actual path drawn on it.                                             |

<span id="w1_9" class="anchor"></span>Week 9 — Bluetooth-Controlled Robot

|                           |                                                                       |
|---------------------------|-----------------------------------------------------------------------|
| **Challenge**             | Give a human remote control of your robot from a phone.               |
| **Product**               | Bluetooth app-controlled robot.                                       |
| **Engineering Problem**   | Translating wireless commands into physical motor actions reliably.   |
| **Knowledge Required**    | Serial communication basics, command parsing.                         |
| **Programming Concepts**  | Serial/SoftwareSerial reading, switch/case, string/character parsing. |
| **Electronics Concepts**  | HC-05/06 Bluetooth module wiring and pairing.                         |
| **STEM Concepts**         | Wireless communication fundamentals (foundation for Semester 3).      |
| **Engineering Skills**    | Protocol design — defining your own simple command set.               |
| **Competition Skills**    | Live remote-control demo, strong for Maker Faire crowds.              |
| **Version 2 Improvement** | Add variable-speed control (not just on/off directions).              |
| **Stretch Challenge**     | Control two robots from one phone using different command prefixes.   |
| **Presentation Activity** | Audience member drives the robot through a small course.              |
| **Portfolio Artifact**    | Command protocol table (e.g., "F = forward, L = left...").            |

<span id="w1_10" class="anchor"></span>Week 10 — Smart Parking System

|                           |                                                                                   |
|---------------------------|-----------------------------------------------------------------------------------|
| **Challenge**             | Design an automated parking gate that only opens for available spots.             |
| **Product**               | Multi-sensor smart parking simulation (gate + occupancy sensors + display).       |
| **Engineering Problem**   | Coordinating multiple sensors and one actuator into a single coherent system.     |
| **Knowledge Required**    | System integration, multi-sensor state management.                                |
| **Programming Concepts**  | Arrays for spot states, functions composing prior modules (servo + sensor + LED). |
| **Electronics Concepts**  | Multiple IR/ultrasonic sensors, servo gate, status LEDs.                          |
| **STEM Concepts**         | Systems integration; resource allocation logic.                                   |
| **Engineering Skills**    | Integration testing — the whole system, not just parts.                           |
| **Competition Skills**    | "Smart city" framing, a strong ISEF/Egyptian STEM-fair theme.                     |
| **Version 2 Improvement** | Add an LCD or 7-segment display showing available spot count.                     |
| **Stretch Challenge**     | Add a pricing/ticketing counter that increments on entry.                         |
| **Presentation Activity** | Full walkthrough demo: car enters, sensor detects, gate responds, count updates.  |
| **Portfolio Artifact**    | System block diagram showing all sensors/actuators and data flow.                 |

<span id="w1_11" class="anchor"></span>Week 11 — Robot Challenge Arena

|                           |                                                                                                         |
|---------------------------|---------------------------------------------------------------------------------------------------------|
| **Challenge**             | A class-wide obstacle-and-task arena combining line-following, obstacle avoidance, and remote override. |
| **Product**               | A single robot upgraded to handle a multi-stage competitive course.                                     |
| **Engineering Problem**   | Combining previously separate skills into one robust, competition-ready system.                         |
| **Knowledge Required**    | Everything from Weeks 6–9, integrated.                                                                  |
| **Programming Concepts**  | Mode-switching logic (autonomous vs. manual), larger switch structures.                                 |
| **Electronics Concepts**  | Full sensor + motor + Bluetooth stack on one chassis.                                                   |
| **STEM Concepts**         | Trade-offs under constraints (time, reliability, complexity).                                           |
| **Engineering Skills**    | Strategy design under competition rules; risk vs. reward decisions.                                     |
| **Competition Skills**    | A full FLL/VEX-style scrimmage, scored and timed.                                                       |
| **Version 2 Improvement** | Refine based on scrimmage-day failure data.                                                             |
| **Stretch Challenge**     | Add a bonus task (e.g., pushing a small object into a zone) for extra points.                           |
| **Presentation Activity** | Scored class tournament with a scoreboard.                                                              |
| **Portfolio Artifact**    | Scoresheet + a written "what I'd change next time" reflection.                                          |

<span id="w1_12" class="anchor"></span>Week 12 — Semester 1 Capstone: "My Invention"

|                           |                                                                                                                    |
|---------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Challenge**             | Identify a real problem in your own life and invent a device that solves it, using anything learned this semester. |
| **Product**               | An original, student-defined invention.                                                                            |
| **Engineering Problem**   | Going from open-ended problem to defined requirements to working prototype, alone.                                 |
| **Knowledge Required**    | Full Semester 1 toolkit, self-selected.                                                                            |
| **Programming Concepts**  | Whatever the invention requires — student chooses.                                                                 |
| **Electronics Concepts**  | Whatever the invention requires — student chooses.                                                                 |
| **STEM Concepts**         | The full engineering design process, applied end-to-end for the first time independently.                          |
| **Engineering Skills**    | Requirements definition, scoping, independent troubleshooting.                                                     |
| **Competition Skills**    | Full mock STEM-fair presentation with a judging rubric.                                                            |
| **Version 2 Improvement** | Incorporate feedback from a peer "gallery walk" critique.                                                          |
| **Stretch Challenge**     | Build a low-fidelity "packaging" or enclosure for the device.                                                      |
| **Presentation Activity** | Mini STEM Fair — parents and younger students invited.                                                             |
| **Portfolio Artifact**    | One-page invention brief (problem, solution, how it works, what's next) + demo photos.                             |

> **Semester 1 Competition Readiness Review:** Students can now build a drivebase, follow a line, avoid obstacles, wire multiple sensors, and present a working device confidently to an audience. This is the exact baseline needed to form or join a rookie team for FIRST LEGO League Egypt (Challenge division), VEX IQ Egypt, or RoboCupJunior Egypt (Rescue Line) as their seasons begin, and to enter a first invention into a school-level STEM fair feeding ISEF Egypt.

<span id="sem2" class="anchor"></span>5. Semester 2 — Become an Embedded Engineer

| **Identity outcome**                  | Every student finishes able to say, unprompted, "I can design and debug real embedded systems."                                                                                                                                          |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Hardware core (tools & equipment)** | Arduino/compatible board, DHT11/22, LCD 16x2 (I2C), RFID-RC522, relay module, multiple servos/DC motors, push buttons (interrupt-capable), multimeter, soldering iron + perfboard/simple PCB kit, LiPo/battery pack + voltage regulator. |

<span id="w2_1" class="anchor"></span>Week 1 — Weather Station

|                           |                                                                              |
|---------------------------|------------------------------------------------------------------------------|
| **Challenge**             | Build a station that reports live temperature and humidity on a screen.      |
| **Product**               | DHT11 + LCD weather display.                                                 |
| **Engineering Problem**   | Reading a digital sensor library and displaying live data legibly.           |
| **Knowledge Required**    | Library usage, I2C displays.                                                 |
| **Programming Concepts**  | \#include libraries, custom functions with return values, formatting output. |
| **Electronics Concepts**  | I2C bus (SDA/SCL), DHT sensor timing quirks.                                 |
| **STEM Concepts**         | Calibration and measurement error.                                           |
| **Engineering Skills**    | Reading and applying third-party library documentation.                      |
| **Competition Skills**    | Real environmental-data presentation (ISEF-style data display).              |
| **Version 2 Improvement** | Add min/max tracking over a session.                                         |
| **Stretch Challenge**     | Add a "comfort index" calculated from both readings.                         |
| **Presentation Activity** | Compare readings against a phone weather app — discuss the gap.              |
| **Portfolio Artifact**    | Screenshot/photo of live readings + accuracy comparison note.                |

<span id="w2_2" class="anchor"></span>Week 2 — Smart Thermostat / Fan Controller

|                           |                                                                                                    |
|---------------------------|----------------------------------------------------------------------------------------------------|
| **Challenge**             | Automatically cool a "room" (box with a heat source) when it gets too warm.                        |
| **Product**               | Temperature-triggered relay-controlled fan.                                                        |
| **Engineering Problem**   | Safely switching a higher-power load from a low-power microcontroller signal.                      |
| **Knowledge Required**    | Relay operation, hysteresis (avoiding rapid on/off flicker).                                       |
| **Programming Concepts**  | Functions with default thresholds, hysteresis logic.                                               |
| **Electronics Concepts**  | Relay modules, isolation between control and load circuits, safety with mains-adjacent components. |
| **STEM Concepts**         | Thermodynamics basics, control-loop hysteresis.                                                    |
| **Engineering Skills**    | Safety-first practices with higher-power circuits.                                                 |
| **Competition Skills**    | Energy/climate-themed STEM-fair angle.                                                             |
| **Version 2 Improvement** | Add adjustable target temperature via button + LCD.                                                |
| **Stretch Challenge**     | Add a second relay stage (fan low/high speed) based on how far over threshold.                     |
| **Presentation Activity** | Live heat-and-cool demo with a hair dryer or lamp as the heat source.                              |
| **Portfolio Artifact**    | Temperature-over-time chart showing the hysteresis band.                                           |

<span id="w2_3" class="anchor"></span>Week 3 — Interrupt-Driven Smart Doorbell

|                           |                                                                                                  |
|---------------------------|--------------------------------------------------------------------------------------------------|
| **Challenge**             | A doorbell must respond instantly, even while the device is "busy" doing something else.         |
| **Product**               | Button-triggered doorbell using a hardware interrupt, with a busy-loop distraction task running. |
| **Engineering Problem**   | Why does polling miss fast events, and how does an interrupt fix that?                           |
| **Knowledge Required**    | Hardware interrupts, ISR (interrupt service routine) constraints.                                |
| **Programming Concepts**  | attachInterrupt(), volatile variables, keeping ISRs short.                                       |
| **Electronics Concepts**  | Debouncing a button in hardware/software.                                                        |
| **STEM Concepts**         | Event-driven vs. polling-based system design.                                                    |
| **Engineering Skills**    | Diagnosing race conditions and missed events.                                                    |
| **Competition Skills**    | Explaining a subtle technical concept clearly to judges.                                         |
| **Version 2 Improvement** | Add a melody/pattern on trigger instead of a single beep.                                        |
| **Stretch Challenge**     | Log the timestamp of every ring using millis().                                                  |
| **Presentation Activity** | Side-by-side demo: polling version misses presses, interrupt version doesn't.                    |
| **Portfolio Artifact**    | Short write-up: "Why my first version missed button presses."                                    |

<span id="w2_4" class="anchor"></span>Week 4 — Multi-Sensor Dashboard

|                           |                                                                                                    |
|---------------------------|----------------------------------------------------------------------------------------------------|
| **Challenge**             | One screen, many sensors — build a device that reports everything at once.                         |
| **Product**               | LCD dashboard cycling through temperature, light, distance, and motion status.                     |
| **Engineering Problem**   | Managing multiple I2C/analog/digital sensors without conflicts, updating a shared display cleanly. |
| **Knowledge Required**    | I2C addressing, structured code organization.                                                      |
| **Programming Concepts**  | Structs (intro) or organized global state, millis()-based non-blocking timing (replacing delay()). |
| **Electronics Concepts**  | Sharing an I2C bus across multiple devices, wiring discipline.                                     |
| **STEM Concepts**         | Data aggregation and display design.                                                               |
| **Engineering Skills**    | Non-blocking code design — a major maturity jump from Semester 1.                                  |
| **Competition Skills**    | Multi-metric data dashboards (strong ISEF data-presentation habit).                                |
| **Version 2 Improvement** | Add a "screen" button to manually cycle displays.                                                  |
| **Stretch Challenge**     | Add data logging to Serial Monitor in CSV format.                                                  |
| **Presentation Activity** | Live "control room" demo showing all readings updating simultaneously.                             |
| **Portfolio Artifact**    | Code excerpt demonstrating the delay() → millis() refactor with before/after comparison.           |

<span id="w2_5" class="anchor"></span>Week 5 — RFID Access Control

|                           |                                                                               |
|---------------------------|-------------------------------------------------------------------------------|
| **Challenge**             | Only authorized "keycards" should unlock the door.                            |
| **Product**               | RFID-based access system with servo lock and access log.                      |
| **Engineering Problem**   | Verifying identity from a communication protocol and gating an action on it.  |
| **Knowledge Required**    | SPI communication, UID matching.                                              |
| **Programming Concepts**  | Arrays/strings for UID storage and comparison, functions for access logic.    |
| **Electronics Concepts**  | SPI bus wiring (RC522 module), signal integrity at higher speeds.             |
| **STEM Concepts**         | Security systems, authentication concepts.                                    |
| **Engineering Skills**    | Working with a second communication protocol (contrast with I2C from Week 4). |
| **Competition Skills**    | Security/access-control theme for Maker Faire and STEM fairs.                 |
| **Version 2 Improvement** | Add a red/green LED + buzzer feedback for accepted/denied.                    |
| **Stretch Challenge**     | Support a whitelist of 3+ authorized cards with an admin "add card" mode.     |
| **Presentation Activity** | Live access-denied/access-granted demo with two different cards.              |
| **Portfolio Artifact**    | Access log printout (who scanned, when, granted/denied).                      |

<span id="w2_6" class="anchor"></span>Week 6 — Robotic Arm

|                           |                                                                                               |
|---------------------------|-----------------------------------------------------------------------------------------------|
| **Challenge**             | Build an arm that can pick up a small object and move it to a target zone.                    |
| **Product**               | Multi-servo robotic arm with a gripper.                                                       |
| **Engineering Problem**   | Coordinating multiple servos in sequence to perform a compound motion.                        |
| **Knowledge Required**    | Multi-servo PWM control, motion sequencing.                                                   |
| **Programming Concepts**  | Arrays of servo positions, functions representing named "poses," sequencing with timed steps. |
| **Electronics Concepts**  | Powering multiple servos (current draw), servo horn/mechanical linkage basics.                |
| **STEM Concepts**         | Kinematics basics (how joint angles create end-effector position).                            |
| **Engineering Skills**    | Mechanical tuning combined with software sequencing.                                          |
| **Competition Skills**    | Manipulator mechanisms are core to VEX/FTC game elements.                                     |
| **Version 2 Improvement** | Add manual joystick/potentiometer control of each joint.                                      |
| **Stretch Challenge**     | Record a sequence via manual control, then "replay" it automatically.                         |
| **Presentation Activity** | Live pick-and-place challenge, timed.                                                         |
| **Portfolio Artifact**    | Pose table (servo angles for each named position) + demo video.                               |

<span id="w2_7" class="anchor"></span>Week 7 — Two-Way Serial Communication Device

|                           |                                                                                       |
|---------------------------|---------------------------------------------------------------------------------------|
| **Challenge**             | Build two devices (or a device + laptop) that hold a real conversation over UART.     |
| **Product**               | A serial-linked device pair — e.g., a remote sensor node reporting to a base station. |
| **Engineering Problem**   | Structuring reliable message-based communication instead of raw sensor values.        |
| **Knowledge Required**    | UART framing, simple message protocols.                                               |
| **Programming Concepts**  | String parsing/tokenizing, defining a lightweight message format (e.g., TEMP:24.5).   |
| **Electronics Concepts**  | UART wiring (TX/RX crossover), baud rate matching.                                    |
| **STEM Concepts**         | Protocol design, error checking basics.                                               |
| **Engineering Skills**    | Debugging communication failures (mismatched baud, wiring, framing).                  |
| **Competition Skills**    | Foundation for all wireless work in Semester 3.                                       |
| **Version 2 Improvement** | Add a simple checksum/acknowledgment for reliability.                                 |
| **Stretch Challenge**     | Support multiple message types over the same link.                                    |
| **Presentation Activity** | Live "base station" screen showing incoming remote-node messages.                     |
| **Portfolio Artifact**    | Message protocol spec document (one page).                                            |

<span id="w2_8" class="anchor"></span>Week 8 — Custom PCB Mini Project

|                           |                                                                                                         |
|---------------------------|---------------------------------------------------------------------------------------------------------|
| **Challenge**             | Move a working breadboard circuit onto a permanent, professional-looking board.                         |
| **Product**               | A soldered perfboard/simple PCB version of an earlier project (student's choice).                       |
| **Engineering Problem**   | Translating a breadboard layout into a compact, reliable, soldered circuit.                             |
| **Knowledge Required**    | Soldering technique, circuit layout planning.                                                           |
| **Programming Concepts**  | Minimal — this week is deliberately hardware-heavy (10/20/70 flips toward building/testing).            |
| **Electronics Concepts**  | Solder joints, trace/wire planning, avoiding shorts, component placement for serviceability.            |
| **STEM Concepts**         | Manufacturing and reliability engineering basics.                                                       |
| **Engineering Skills**    | Fine motor precision, planning before fabricating (a real engineering discipline).                      |
| **Competition Skills**    | A "real hardware" portfolio piece — strongly differentiates from tutorial-only students at Maker Faire. |
| **Version 2 Improvement** | Add labeled headers/connectors for easy maintenance.                                                    |
| **Stretch Challenge**     | Design the layout in free PCB software (e.g., EasyEDA) even if not ordering a fabricated board.         |
| **Presentation Activity** | "Before and after" show-and-tell: breadboard chaos vs. clean soldered board.                            |
| **Portfolio Artifact**    | Photos of the soldered board (top and bottom) + layout sketch.                                          |

<span id="w2_9" class="anchor"></span>Week 9 — Battery-Powered Portable Device

|                           |                                                                                          |
|---------------------------|------------------------------------------------------------------------------------------|
| **Challenge**             | Take any earlier project off the wall outlet and make it fully portable.                 |
| **Product**               | Battery-powered version of a previous build (student's choice), with a runtime estimate. |
| **Engineering Problem**   | Managing voltage regulation, current draw, and battery life tradeoffs.                   |
| **Knowledge Required**    | Voltage regulators, battery capacity math (mAh, runtime estimation).                     |
| **Programming Concepts**  | Power-saving techniques — reducing update frequency, sleep-adjacent patterns.            |
| **Electronics Concepts**  | LiPo/battery pack wiring, voltage regulation, safe charging basics.                      |
| **STEM Concepts**         | Energy budgeting — a direct ISEF/engineering-design-process skill.                       |
| **Engineering Skills**    | Trade-off analysis (performance vs. battery life).                                       |
| **Competition Skills**    | Portability is often a scoring/practicality factor at Maker Faire and pitch events.      |
| **Version 2 Improvement** | Add a low-battery warning LED.                                                           |
| **Stretch Challenge**     | Measure actual current draw with a multimeter and compare to the estimated runtime.      |
| **Presentation Activity** | "Untethered" live demo — device runs with no cable in sight.                             |
| **Portfolio Artifact**    | Power budget table (component, current draw, estimated hours of runtime).                |

<span id="w2_10" class="anchor"></span>Week 10 — Debugging Bootcamp

|                           |                                                                                              |
|---------------------------|----------------------------------------------------------------------------------------------|
| **Challenge**             | You're handed a deliberately broken device. Find the fault and fix it — under time pressure. |
| **Product**               | A restored, working version of a "booby-trapped" circuit/code combo.                         |
| **Engineering Problem**   | Systematic fault isolation instead of random guessing.                                       |
| **Knowledge Required**    | Multimeter use, structured debugging method (isolate → test → hypothesize → verify).         |
| **Programming Concepts**  | Reading compiler errors, using Serial.print as a debugging tool deliberately.                |
| **Electronics Concepts**  | Continuity testing, voltage checking, spotting common wiring faults.                         |
| **STEM Concepts**         | The scientific method applied directly to troubleshooting.                                   |
| **Engineering Skills**    | This is the core engineering skill — most of real engineering is debugging.                  |
| **Competition Skills**    | Judges heavily reward students who can explain how they diagnosed a failure.                 |
| **Version 2 Improvement** | Write a "debugging checklist" the student would hand to a future teammate.                   |
| **Stretch Challenge**     | Debug a teammate's broken device, not your own.                                              |
| **Presentation Activity** | "Detective board" — walk the class through the clues and how you solved it.                  |
| **Portfolio Artifact**    | Personal debugging checklist (becomes a reusable tool for the rest of the program).          |

<span id="w2_11" class="anchor"></span>Week 11 — Advanced Integration Robot (Maze Solver / Mini Sumo)

|                           |                                                                                                                           |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Challenge**             | Build a robot that combines sensing, movement, and decision-making to solve a maze or push an opponent out of a ring.     |
| **Product**               | A fully integrated sensor-driven competitive robot.                                                                       |
| **Engineering Problem**   | Coordinating everything learned in Semester 2 — sensors, motors, non-blocking timing, debugging — into one robust system. |
| **Knowledge Required**    | Full Semester 2 toolkit.                                                                                                  |
| **Programming Concepts**  | State machines (formalized), combining prior functions into a coherent control loop.                                      |
| **Electronics Concepts**  | Complete sensor + motor + power integration on one chassis.                                                               |
| **STEM Concepts**         | Strategy under uncertainty; robust design vs. fragile design.                                                             |
| **Engineering Skills**    | System-level testing and iteration under a deadline.                                                                      |
| **Competition Skills**    | Direct mini-sumo / maze-solving competition format used at many Egyptian and regional STEM events.                        |
| **Version 2 Improvement** | Tune based on scrimmage results.                                                                                          |
| **Stretch Challenge**     | Add an opening "search strategy" instead of a fixed pre-programmed path.                                                  |
| **Presentation Activity** | Class tournament / maze time trial.                                                                                       |
| **Portfolio Artifact**    | State-machine diagram of the robot's decision logic.                                                                      |

<span id="w2_12" class="anchor"></span>Week 12 — Semester 2 Capstone: Embedded Product Review

|                           |                                                                                                                                     |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| **Challenge**             | Package a Semester 2 project (or a new idea) as a polished embedded product with a soldered element, a display, and a written spec. |
| **Product**               | A "shippable-looking" embedded product with documentation.                                                                          |
| **Engineering Problem**   | Moving from "it works on my desk" to "it works reliably and is explainable to someone else."                                        |
| **Knowledge Required**    | Full Semester 2 toolkit, applied independently.                                                                                     |
| **Programming Concepts**  | Student's choice, integrated cleanly.                                                                                               |
| **Electronics Concepts**  | Student's choice, integrated cleanly, ideally including the soldered board from Week 8.                                             |
| **STEM Concepts**         | Full design-review process — this mirrors a real engineering design review.                                                         |
| **Engineering Skills**    | Technical documentation and self-review.                                                                                            |
| **Competition Skills**    | Mock engineering design review with rubric, mirroring ISEF judging panels.                                                          |
| **Version 2 Improvement** | Incorporate reviewer feedback from the design review panel.                                                                         |
| **Stretch Challenge**     | Write a one-page datasheet for your own product.                                                                                    |
| **Presentation Activity** | Panel-style design review (instructors + peers as reviewers).                                                                       |
| **Portfolio Artifact**    | One-page product datasheet + updated debugging checklist + full portfolio compilation of all 12 weeks.                              |

> **Semester 2 Competition Readiness Review:** Students can now read schematics, use a multimeter, debug systematically, integrate multiple communication protocols, and defend design decisions under questioning. This is VEX V5 / FTC Egypt Open varsity-level build readiness, RoboCupJunior Egypt (Rescue Maze)-grade robustness, and the level of methodology and documentation an ISEF Egypt or EISTF judging panel expects from a research submission.

<span id="sem3" class="anchor"></span>6. Semester 3 — Become an IoT Product Developer

| **Identity outcome**                  | Every student finishes able to say, unprompted, "I can ship a connected product."                                                                                                                                                                                                                                                             |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Hardware core (tools & equipment)** | ESP32 dev board, DHT/soil-moisture/PIR sensors, relay modules, OLED/LCD, SD card module, Wi-Fi + MQTT broker (e.g., HiveMQ public/local Mosquitto), Firebase Realtime Database, basic mobile app builder (e.g., Blynk or a simple custom web app), Telegram/Email notification API, small TinyML-capable model (e.g., Edge Impulse on ESP32). |

<span id="w3_1" class="anchor"></span>Week 1 — WiFi Weather Station 2.0

|                           |                                                                                                       |
|---------------------------|-------------------------------------------------------------------------------------------------------|
| **Challenge**             | Take the Semester 2 weather station online — view your data from any phone, anywhere.                 |
| **Product**               | ESP32-based weather station uploading data to the cloud.                                              |
| **Engineering Problem**   | Connecting a microcontroller to the internet and pushing data out reliably.                           |
| **Knowledge Required**    | WiFi connection basics, HTTP requests.                                                                |
| **Programming Concepts**  | WiFi.begin(), HTTP GET/POST, JSON formatting (intro).                                                 |
| **Electronics Concepts**  | ESP32 pinout differences from Arduino, power considerations for WiFi radio bursts.                    |
| **STEM Concepts**         | Client-server model — the foundation of the entire internet.                                          |
| **Engineering Skills**    | Working with network credentials, connection error handling.                                          |
| **Competition Skills**    | "Connected device" framing is now table stakes for Maker Faire and hackathons.                        |
| **Version 2 Improvement** | Add reconnect logic when WiFi drops.                                                                  |
| **Stretch Challenge**     | Push data to a free cloud logging service and view a historical chart.                                |
| **Presentation Activity** | Pull up live data on a phone in front of the class, walk away from the device, show it still updates. |
| **Portfolio Artifact**    | Screenshot of live data viewed remotely.                                                              |

<span id="w3_2" class="anchor"></span>Week 2 — MQTT Smart Home Node

|                           |                                                                                               |
|---------------------------|-----------------------------------------------------------------------------------------------|
| **Challenge**             | Control a light or fan from anywhere using a lightweight messaging protocol built for IoT.    |
| **Product**               | MQTT-based smart switch (publish/subscribe control).                                          |
| **Engineering Problem**   | Understanding publish/subscribe messaging vs. request/response (contrast with Week 1's HTTP). |
| **Knowledge Required**    | MQTT topics, broker/client relationship.                                                      |
| **Programming Concepts**  | PubSubClient library, topic subscription callbacks.                                           |
| **Electronics Concepts**  | Relay control triggered by network events (not local sensors — a conceptual shift).           |
| **STEM Concepts**         | Messaging architectures used in real industrial and smart-home systems.                       |
| **Engineering Skills**    | Working with a broker/cloud service dependency, testing with a phone MQTT app.                |
| **Competition Skills**    | Smart home is a perennial, judge-friendly hackathon theme.                                    |
| **Version 2 Improvement** | Add device status publishing (so the "controller" knows if the light is actually on).         |
| **Stretch Challenge**     | Control multiple devices from one dashboard using distinct topics.                            |
| **Presentation Activity** | Toggle a light from a phone across the room (or across the building's WiFi).                  |
| **Portfolio Artifact**    | Topic map diagram (which topics control/report what).                                         |

<span id="w3_3" class="anchor"></span>Week 3 — Firebase Realtime Plant Monitor

|                           |                                                                                                  |
|---------------------------|--------------------------------------------------------------------------------------------------|
| **Challenge**             | Keep a plant alive remotely — monitor soil moisture and log it to a live database.               |
| **Product**               | Firebase-connected soil moisture monitor with optional auto-watering relay.                      |
| **Engineering Problem**   | Structuring data in a cloud database and reading/writing it reliably.                            |
| **Knowledge Required**    | Firebase Realtime Database basics, structured data (JSON trees).                                 |
| **Programming Concepts**  | Firebase ESP32 library calls, data structuring, timestamps.                                      |
| **Electronics Concepts**  | Soil moisture sensor calibration, relay-driven micro pump/valve (optional).                      |
| **STEM Concepts**         | Environmental monitoring, agri-tech applications (strong for Egyptian agricultural STEM themes). |
| **Engineering Skills**    | Working with a managed cloud backend instead of a custom server.                                 |
| **Competition Skills**    | AgriTech is a strong, locally-relevant ISEF/Egyptian STEM-fair category.                         |
| **Version 2 Improvement** | Add automatic watering when moisture drops below a threshold.                                    |
| **Stretch Challenge**     | Add a second plant/sensor node reporting to the same database under a different key.             |
| **Presentation Activity** | Live dry-out demo — watch the value change in the Firebase console in real time.                 |
| **Portfolio Artifact**    | Screenshot of the Firebase data tree + a moisture-over-time chart.                               |

<span id="w3_4" class="anchor"></span>Week 4 — Web Dashboard

|                           |                                                                                                   |
|---------------------------|---------------------------------------------------------------------------------------------------|
| **Challenge**             | Build a simple website that shows your sensor data beautifully, not just as raw numbers.          |
| **Product**               | A basic live web dashboard pulling from Firebase/your database.                                   |
| **Engineering Problem**   | Turning raw data into a legible, real-time visual interface.                                      |
| **Knowledge Required**    | Basic HTML/JS (introduced just-in-time), reading from a cloud database in a webpage.              |
| **Programming Concepts**  | JavaScript fetch/listener patterns, simple DOM updates.                                           |
| **Electronics Concepts**  | None new — this is a pure software integration week (a deliberate 70/20/10 flip toward software). |
| **STEM Concepts**         | Data visualization principles — what makes a dashboard readable vs. cluttered.                    |
| **Engineering Skills**    | Front-end/back-end separation — the device is the "back end," the browser is the "front end."     |
| **Competition Skills**    | A polished dashboard is often the single biggest "wow factor" at a hackathon demo.                |
| **Version 2 Improvement** | Add a simple line chart of historical values instead of just the latest reading.                  |
| **Stretch Challenge**     | Make the dashboard mobile-responsive.                                                             |
| **Presentation Activity** | Full pipeline demo: sensor → cloud → dashboard, live, on a projector.                             |
| **Portfolio Artifact**    | Dashboard screenshot + a link/QR code to the live page.                                           |

<span id="w3_5" class="anchor"></span>Week 5 — Mobile App Control

|                           |                                                                                                               |
|---------------------------|---------------------------------------------------------------------------------------------------------------|
| **Challenge**             | Control your device from a real mobile app interface — buttons, sliders, and all.                             |
| **Product**               | App-controlled device (Blynk-style app or a simple custom app).                                               |
| **Engineering Problem**   | Designing a control interface a non-technical user could actually operate.                                    |
| **Knowledge Required**    | App-builder widget-to-pin mapping, mobile UI basics.                                                          |
| **Programming Concepts**  | Event-driven callbacks triggered from app widgets.                                                            |
| **Electronics Concepts**  | Same actuators as before, now app-triggered instead of code-triggered — reinforcing input/output flexibility. |
| **STEM Concepts**         | Human-computer interaction (HCI) basics — usability matters as much as function.                              |
| **Engineering Skills**    | User-centered design thinking.                                                                                |
| **Competition Skills**    | "Anyone in the room can control it from their phone" is a strong livedemo moment for judges.                  |
| **Version 2 Improvement** | Add a status indicator in the app reflecting real device state.                                               |
| **Stretch Challenge**     | Add a scheduling feature (e.g., "turn on at 6 PM") inside the app.                                            |
| **Presentation Activity** | Hand your phone to a random classmate and have them operate the device unaided.                               |
| **Portfolio Artifact**    | App screenshot + a one-paragraph usability note ("what a first-time user found confusing").                   |

<span id="w3_6" class="anchor"></span>Week 6 — Data Logging System

|                           |                                                                                              |
|---------------------------|----------------------------------------------------------------------------------------------|
| **Challenge**             | Build a device that doesn't just show data — it remembers it, even after power loss.         |
| **Product**               | SD-card and/or cloud-based long-term data logger with basic analysis.                        |
| **Engineering Problem**   | Persistent storage and structuring data for later analysis, not just live display.           |
| **Knowledge Required**    | SD card file I/O or cloud historical queries, CSV formatting.                                |
| **Programming Concepts**  | File read/write, timestamped logging, simple statistics (min/max/average) computed in code.  |
| **Electronics Concepts**  | SD card module wiring (SPI, reused from Week 5 of Semester 2).                               |
| **STEM Concepts**         | Data science basics — this is the student's first real dataset they generated themselves.    |
| **Engineering Skills**    | Data hygiene — consistent formatting for future analysis.                                    |
| **Competition Skills**    | A real, self-generated dataset is exactly what ISEF judges want to see — not simulated data. |
| **Version 2 Improvement** | Add automatic daily summary logging (not just raw readings).                                 |
| **Stretch Challenge**     | Export the CSV and open it in a spreadsheet to build a chart outside the device itself.      |
| **Presentation Activity** | Present a real chart built from data the device logged over the week.                        |
| **Portfolio Artifact**    | CSV data sample + a chart generated from it, with a one-paragraph interpretation.            |

<span id="w3_7" class="anchor"></span>Week 7 — OTA (Over-the-Air) Update Device

|                           |                                                                                                               |
|---------------------------|---------------------------------------------------------------------------------------------------------------|
| **Challenge**             | Update your device's software without plugging in a cable — like a real product does.                         |
| **Product**               | An ESP32 device capable of receiving OTA firmware updates.                                                    |
| **Engineering Problem**   | Understanding how a device in the field gets improved after it's already deployed.                            |
| **Knowledge Required**    | OTA update libraries/workflow.                                                                                |
| **Programming Concepts**  | ArduinoOTA setup, versioning a build.                                                                         |
| **Electronics Concepts**  | None new — reinforces that not every "advanced" concept is hardware.                                          |
| **STEM Concepts**         | Product lifecycle thinking — real products get updated for years after they ship.                             |
| **Engineering Skills**    | Release/version discipline (a genuine professional software practice).                                        |
| **Competition Skills**    | Explaining product lifecycle and maintainability strongly impresses judges evaluating "real-world readiness." |
| **Version 2 Improvement** | Add a version number the device reports so you can confirm an update actually applied.                        |
| **Stretch Challenge**     | Push a real behavior change (e.g., new blink pattern) via OTA live during class.                              |
| **Presentation Activity** | Update the device wirelessly in front of the class and show the changed behavior.                             |
| **Portfolio Artifact**    | Before/after version log entry.                                                                               |

<span id="w3_8" class="anchor"></span>Week 8 — IoT Security Camera / Motion Alert System

|                           |                                                                                                        |
|---------------------------|--------------------------------------------------------------------------------------------------------|
| **Challenge**             | Get notified on your phone the instant something moves in a protected area — no app-checking required. |
| **Product**               | Motion-triggered notification system (Telegram/email push alert) with optional ESP32-CAM snapshot.     |
| **Engineering Problem**   | Pushing an event outward (notification) instead of waiting for someone to check a dashboard.           |
| **Knowledge Required**    | Notification API basics (Telegram bot or email service), event-triggered logic.                        |
| **Programming Concepts**  | HTTP POST to a notification API, combining sensor logic with network calls.                            |
| **Electronics Concepts**  | PIR sensor (reused, now network-connected) and optional ESP32CAM module.                               |
| **STEM Concepts**         | Real-time alerting systems used in real security and industrial monitoring.                            |
| **Engineering Skills**    | Avoiding notification spam — debounce/cooldown logic for real usability.                               |
| **Competition Skills**    | Security-tech is a strong, tangible hackathon and Maker Faire crowd-pleaser.                           |
| **Version 2 Improvement** | Add a cooldown period so one motion event doesn't trigger 50 notifications.                            |
| **Stretch Challenge**     | Include a snapshot image in the notification (ESP32-CAM stretch).                                      |
| **Presentation Activity** | Trigger a live alert and show it arriving on a phone in real time.                                     |
| **Portfolio Artifact**    | Screenshot of a received alert + the debounce logic explained in one paragraph.                        |

<span id="w3_9" class="anchor"></span>Week 9 — Edge AI Introduction (TinyML)

|                           |                                                                                                                               |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Challenge**             | Teach your device to recognize something — a gesture, a sound, or a simple image pattern — without sending data to the cloud. |
| **Product**               | A TinyML-powered classifier running directly on the ESP32 (e.g., "wave" vs. "no wave," or clap-count detection).              |
| **Engineering Problem**   | Understanding what a trained model is doing on a tiny, resource-constrained device.                                           |
| **Knowledge Required**    | Data collection for training, using a no-code/low-code TinyML tool (e.g., Edge Impulse), model deployment.                    |
| **Programming Concepts**  | Calling a pre-trained model's inference function, interpreting confidence scores.                                             |
| **Electronics Concepts**  | Accelerometer/microphone sensor (task-dependent) wiring.                                                                      |
| **STEM Concepts**         | Machine learning fundamentals — data, training, inference — demystified at an intro level.                                    |
| **Engineering Skills**    | Iterative model improvement (collecting more/better training data when accuracy is poor).                                     |
| **Competition Skills**    | Edge AI is a genuine differentiator at ISEF and top-tier hackathons — very few teenage teams attempt it.                      |
| **Version 2 Improvement** | Retrain with more/cleaner data after seeing real-world misclassifications.                                                    |
| **Stretch Challenge**     | Trigger a physical action (servo, LED, notification) directly from a correct classification.                                  |
| **Presentation Activity** | Live "fool the model" challenge — audience tries to trick the classifier.                                                     |
| **Portfolio Artifact**    | Confusion matrix or accuracy summary from the training tool + short reflection on what improved accuracy.                     |

<span id="w3_10" class="anchor"></span>Week 10 — Integrated Smart City / Smart Agriculture Project (Team Build)

|                           |                                                                                                                                      |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Challenge**             | In teams, design a multi-node IoT solution for a real local problem (e.g., water scarcity, traffic, waste, greenhouse monitoring).   |
| **Product**               | A multi-device, multi-sensor IoT system reporting to one shared dashboard.                                                           |
| **Engineering Problem**   | Coordinating multiple independent devices and a team of people toward one integrated system — this is real product-team engineering. |
| **Knowledge Required**    | Everything from Semester 3, applied at team scale.                                                                                   |
| **Programming Concepts**  | Multi-device coordination, shared data schema design.                                                                                |
| **Electronics Concepts**  | Multiple ESP32 nodes, varied sensors per node based on the chosen problem.                                                           |
| **STEM Concepts**         | Systems-of-systems thinking; local relevance (Egyptian water, agriculture, or urban contexts).                                       |
| **Engineering Skills**    | Team-based technical project management, task division, integration testing across sub-teams.                                        |
| **Competition Skills**    | Directly mirrors ISEF team-category and hackathon team-project formats.                                                              |
| **Version 2 Improvement** | Resolve integration bugs found when sub-teams' devices are combined for the first time.                                              |
| **Stretch Challenge**     | Add a predictive element (e.g., "water will run low in X hours at current rate").                                                    |
| **Presentation Activity** | Full team demo of the integrated system to the whole cohort.                                                                         |
| **Portfolio Artifact**    | System architecture diagram showing all nodes, the dashboard, and data flow between them.                                            |

<span id="w3_11" class="anchor"></span>Week 11 — Startup Prototype Sprint

|                           |                                                                                                                  |
|---------------------------|------------------------------------------------------------------------------------------------------------------|
| **Challenge**             | You have one week to go from an idea to a pitch-ready MVP (minimum viable product) — like a real startup sprint. |
| **Product**               | A self-defined IoT product MVP with a name, a target user, and a working core feature.                           |
| **Engineering Problem**   | Ruthless scoping — building only what's needed to prove the core idea works.                                     |
| **Knowledge Required**    | Full program toolkit, self-selected and scoped under time pressure.                                              |
| **Programming Concepts**  | Student's choice, optimized for speed over polish.                                                               |
| **Electronics Concepts**  | Student's choice, optimized for speed over polish.                                                               |
| **STEM Concepts**         | MVP thinking, lean product development — a genuine entrepreneurship skill.                                       |
| **Engineering Skills**    | Scope management under a hard deadline (a skill most adult engineers still struggle with).                       |
| **Competition Skills**    | Direct hackathon-format practice — this week is a hackathon.                                                     |
| **Version 2 Improvement** | Cut a planned feature that isn't working, in favor of polishing the core one (a real product decision).          |
| **Stretch Challenge**     | Prepare a simple business-model one-liner ("who pays, and why would they").                                      |
| **Presentation Activity** | 3-minute pitch + 2-minute Q&A, judged by instructors and invited guests.                                         |
| **Portfolio Artifact**    | One-page pitch deck slide (problem, solution, demo, who it's for).                                               |

<span id="w3_12" class="anchor"></span>Week 12 — Capstone Demo Day

|                           |                                                                                                                                                                       |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Challenge**             | Present your single best product from the entire program to a public panel of judges, parents, and peers.                                                             |
| **Product**               | Polished final product — either the Startup Sprint MVP refined, or the strongest build from the whole year, presenter's choice.                                       |
| **Engineering Problem**   | Communicating 36 weeks of engineering growth in a 5-minute story.                                                                                                     |
| **Knowledge Required**    | The complete program toolkit, synthesized.                                                                                                                            |
| **Programming Concepts**  | Final polish pass — clean, commented, working code.                                                                                                                   |
| **Electronics Concepts**  | Final polish pass — reliable, safe, well-mounted hardware.                                                                                                            |
| **STEM Concepts**         | Full engineering design process, told as a narrative: problem → iteration → evidence → outcome.                                                                       |
| **Engineering Skills**    | Technical storytelling and confident live demoing under real audience pressure.                                                                                       |
| **Competition Skills**    | A full dress rehearsal for ISEF, Maker Faire, and any pitch competition format.                                                                                       |
| **Version 2 Improvement** | Final revisions made from the dress-rehearsal round the week prior.                                                                                                   |
| **Stretch Challenge**     | Field an unscripted judge question live, without notes.                                                                                                               |
| **Presentation Activity** | Public Demo Day — booths/stations, judges circulate, awards given (Best Build, Best Pitch, Most Improved, People's Choice).                                           |
| **Portfolio Artifact**    | The complete 36-week portfolio, compiled into one final showcase document/reel — this becomes the student's engineering college and competition application material. |

> **Semester 3 Competition Readiness Review:** Students now hold a genuine end-to-end IoT product skill set — connectivity, cloud, dashboards, mobile control, data logging, OTA maintenance, and a working Edge AI demo. This is exactly what a strong ISEF Egypt or EISTF submission needs (real logged data, a defensible method, a rehearsed judge Q&A), what an Egyptian STEM School Grand Challenge Capstone panel expects, and what stands out at IC-SIT, Robotics for Good Youth Challenge Egypt, or Technoxian Egypt.

<span id="s7" class="anchor"></span>7. What Makes This Beyond a Typical Arduino Course

| **Typical Arduino/Robotics Course**                              | **SANEA Embedded & IoT Program**                                                                                                                                                                                                                                         |
|------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Starts with syntax and "Hello World" blink**                   | Starts with a rescue-mission challenge; syntax emerges from need                                                                                                                                                                                                         |
| **Organized by programming topic (loops, arrays, functions)**    | Organized by product (parking system, weather station, smart home node)                                                                                                                                                                                                  |
| **Projects are isolated tutorials, rarely reused**               | Every project is a base that gets iterated on — v1 → v2 → v3 across weeks                                                                                                                                                                                                |
| **Little to no debugging instruction**                           | A dedicated Debugging Bootcamp week, plus a personal debugging checklist built and reused                                                                                                                                                                                |
| **Rarely covers PCB, power systems, or protocols beyond serial** | Explicit weeks on soldering/PCB, power budgeting, I2C, SPI, UART, MQTT                                                                                                                                                                                                   |
| **IoT (if covered) stops at "blink an LED from an app"**         | Full IoT product stack: cloud DB, dashboard, mobile control, logging, OTA, Edge AI                                                                                                                                                                                       |
| **Presentation is an afterthought, maybe a final demo**          | Every single week ends in a presentation activity — public speaking is trained weekly, not once                                                                                                                                                                          |
| **No explicit competition mapping**                              | Every semester ties directly to the named Egyptian competitions students can actually enter — FLL Egypt, VEX Egypt, FTC Egypt Open, RoboCupJunior Egypt, ISEF Egypt, EISTF, STEM Schools Capstone, IC-SIT, Technoxian Egypt, and Robotics for Good Youth Challenge Egypt |
| **"Portfolio" is just leftover code files**                      | A structured artifact is produced every week — by graduation, a 36-piece application-ready portfolio exists                                                                                                                                                              |

This structure draws on practices common in strong international programs, such as FIRST’s curricula, Edge Impulse’s TinyML education tracks and project-based STEM academies: relentless iteration, public accountability every week, and a bias toward shipping over studying.

<span id="s8" class="anchor"></span>8. Portfolio & Assessment Strategy

Each student leaves the program with:

1. **36 portfolio artifacts** — one per week, ranging from photos and diagrams to charts and code excerpts.

2. **3 capstone products** — one per semester, each presented publicly.

3. **A personal debugging checklist,** built in Semester 2, refined for the rest of the program.

4. **A final Demo Day reel/document,** suitable for engineering school applications, competition team tryouts, and scholarship portfolios.

> **Doubles as a VEX/FLL Engineering Notebook.** VEX and FLL judging panels specifically score teams on a maintained engineering notebook — and most rookie teams lose points here simply because they never kept one. Since this program already produces one dated artifact per week by design, that weekly log is the engineering notebook; students walk into a VEX/FLL judging interview with a real, dated notebook already built.

Weekly assessment

Assessment per week is rubric-based across four axes, scored lightly (not high-stakes) to keep the focus on building:

| **Axis**          | **Guiding question**                                          |
|-------------------|---------------------------------------------------------------|
| **Function**      | Does it work?                                                 |
| **Understanding** | Can the student explain why it works, not just that it works? |
| **Iteration**     | Is v2 a genuine improvement over v1, based on evidence?       |
| **Communication** | Was the presentation clear and confident?                     |

<span id="s9" class="anchor"></span>9. Instructor Notes: Running the “Curiosity Gap” Correctly

**INSTRUCTOR-FACING**

The entire model depends on one instructor discipline: never explain a concept before a student has hit the wall that creates the need for it.

> **Rule of thumb:** if a student asks “how do I make it do X?” — that is the 10% theory moment. Teach exactly the concept needed to unblock X, in under 15 minutes, then send them straight back to the build. Do not extend the explanation into a broader lecture. The build is what teaches the depth; the explanation only needs to remove the immediate blocker.

**Safety.** All Semester 1–3 builds are low-voltage. Soldering (Semester 2 Week 8) is done only with supervision, eye protection, a stand and ventilation. Batteries and chargers (Semester 2 Week 9) follow the instructor’s checklist. Camera and motion-alert builds (Semester 3 Week 8) never record people without their knowledge.

**Student images and work.** Photos and videos of students are used outside the classroom only with written parental consent. Portfolio artifacts may show the product and the process without the student’s face or full name.

**Audience.** The module cards are written for instructors. Student-facing challenge briefs are derived from the Challenge, Product and Engineering Problem rows; the knowledge rows are not shown to students in advance.
