# SANEA IoT Maker · أول خطوة في هندسة إنترنت الأشياء · ages 14–19

Dec 22, 2026 · @Sane3

From a first Arduino circuit to an IoT product that solves a daily problem and can be sold. Every semester ends with a product the student can show.

## Sheet

| Item | Detail |
| --- | --- |
| Length | 3 semesters; each 12 sessions × 2 h, one a week |
| Entry | S1 by Software Maker L1 Basic, the IoT Maker Camp camp, or a placement build; S2 and S3 after the previous semester or a placement build |
| Needs | Laptop with a circuit simulator (Wokwi, Tinkercad Circuits or similar) and Node-RED; Android phone with MIT AI2 Companion (S2). Simulator first: every session runs on the simulator, and students with a kit move the same code to hardware. A kit is optional in S1 and S2 and needed from S3 week 4 (power, case, real users) |
| Kits | Bought by the student: a SANEA kit, or a recommended parts list from partner shops. S1: Arduino robot car parts; S2: ESP32, MPU6050, OLED, relay, 12 V siren, power bank. Not included in tuition; kit price: to set |
| Safety | Low-voltage loads only (12 V max); no mains wiring |
| Competitions | FLL, FTC, ISEF Egypt, Robotics for Good, IC-SIT |

| Semester | Capstone | EGP / month |
| --- | --- | --- |
| S1 Become a Builder | Smart Robot Car, then My Invention: a device for a home problem | 1,000 |
| S2 Become a Connected Builder | Scooter Guard, then a team IoT system for a daily problem, with Node-RED dashboard and phone app | 1,200 |
| S3 Become an IoT Product Maker | Market-ready product with price, marketing kit and pitch | 1,300 |

## Camp: IoT Maker Camp

Ages 15–19 · in person or hybrid · 6 sessions × 2 h. Crash course of the two semester projects: sessions 1–3 are S1 weeks 5–7 (Smart Robot Car), sessions 4–6 are S2 weeks 1 and 4–8 (Scooter Guard). Two separate builds: an obstacle-avoiding robot (sessions 1–3), then Scooter Guard, an anti-theft system for a scooter or bike with a Node-RED dashboard, Telegram alerts and a phone app (sessions 4–6).

| Session | From | Feature | Knowledge | Done when |
| --- | --- | --- | --- | --- |
| 1 | S1 | Robot drive base | ESP32, motor driver, PWM speed, turning | Robot drives straight and turns on command |
| 2 | S1 | Robot senses obstacles | Ultrasonic ranging, thresholds, decision logic | Stops and turns before hitting a wall |
| 3 | S1 | Obstacle-avoiding robot | Servo sensor scan, choosing the clear side, I2C OLED status, battery | Finishes the obstacle course on its own |
| 4 | S2 | Scooter Guard on the network | ESP32 WiFi, MPU6050 motion sensor (I2C), movement threshold, MQTT publish / subscribe, local broker | Moving the guard sends an MQTT alarm; the buzzer sounds when armed |
| 5 | S2 | Alarm system in Node-RED | Node-RED flows, armed state, Telegram alert node, rate limit, event log, dashboard | Armed guard moved: one Telegram alert within 5 s; dashboard shows state, battery and log |
| 6 | S2 | Phone app and demo | App Inventor screens, HTTP to Node-RED: arm, disarm, find (beep), last alerts | Phone arms and disarms the guard, receives the alert and makes it beep; system demoed |

Before session 4: Node-RED installed on each laptop; phone and laptop on the same WiFi.

Scooter Guard on the simulator: virtual ESP32, MPU6050, buzzer and OLED, talking to a real Node-RED and phone app. With a kit (ESP32, MPU6050, buzzer, OLED, power bank, small case with a strap), it runs on its own power bank and never connects to the scooter's battery or wiring; a real scooter or bike is used only for the demo.

## Week by week

### S1 Become a Builder

Two projects. Weeks 1–9: **Smart Robot Car**, the same robot as the camp, one feature a week. Weeks 10–12: **My Invention**, a device for a real problem at home.

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Headlights and turn signals | Arduino, digital output, breadboard, resistors, blink timing | Turn signals blink at a real car's rate | Building |
| 2 | Automatic headlights | Light sensor, analog input, threshold, hysteresis | Lights turn on only in the dark, without flicker | Problem Solving |
| 3 | Horn and reverse beeper | Buzzer, `tone()`, `millis()` timers instead of `delay()` | Horn sounds while the signals keep blinking | Technical Decision-Making |
| 4 | Parking sensor | Ultrasonic ranging, mapping distance to beep rate | Beeps get faster as the wall gets closer | Building |
| 5 | Drive base | Motor driver, PWM speed, turning, battery safety | Car drives straight and turns on command | Building |
| 6 | Stops before a crash | Combining distance and motors, decision logic | Car stops and turns before hitting a wall | Problem Solving |
| 7 | Obstacle-avoiding car | Servo sensor scan, choosing the clear side, states | Car finishes the obstacle course on its own | Technical Decision-Making |
| 8 | Phone remote | Serial commands, manual and auto modes; Bluetooth on a kit, the same commands over Serial on the simulator | Phone (or Serial on the simulator) drives the car and switches it to auto | Product Thinking |
| 9 | Debugging lab on the car | Multimeter, isolate → test → verify | Planted faults found and fixed | Debugging & Testing |
| 10 | My Invention: problem and plan | Problem statement, one real user, sketch, parts list | Problem and plan approved | Product Thinking |
| 11 | My Invention: build and test | S1 toolkit, testing with the user | Device works for its user; top fix made | Debugging & Testing |
| 12 | Demo: car and invention | Presenting a build, explaining choices | Both demoed | Communication & Collaboration |

### S2 Become a Connected Builder

Two projects. Weeks 1–9: **Scooter Guard**, an anti-theft system for a scooter or bike, one feature a week. Weeks 10–12: a team IoT system for a daily problem.

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Guard feels movement | ESP32, MPU6050 motion sensor over I2C, threshold, filtering noise | A push is detected; a passing truck is not | Building |
| 2 | Status screen and battery | I2C OLED, libraries, battery voltage reading | Screen shows armed state and battery | Building |
| 3 | Loud siren, switched safely | Relay module, 12 V siren, low-voltage safety rules | Relay sounds the siren only when armed | Technical Decision-Making |
| 4 | Guard on the network | WiFi, MQTT publish / subscribe, topics, local broker | Alarm arrives over MQTT; arm command obeyed | Problem Solving |
| 5 | Alarm logic in Node-RED | Node-RED flows, armed state, debugging flows | Flow raises an alarm only when armed | Design |
| 6 | Owner dashboard | Node-RED dashboard: gauges, buttons, event log | Dashboard shows state, battery, log; arms the guard | Design |
| 7 | Phone alerts | Telegram node, conditions, rate limits | One alert per event, within 5 s | Product Thinking |
| 8 | Phone app | App Inventor screens, HTTP to Node-RED: arm, disarm, find (beep) | Phone controls the guard and makes it beep | Product Thinking |
| 9 | Ride and alert history | Logging, daily summary, charts | A week of rides and alerts charted | Building |
| 10 | Team system: problem and design | Choosing a daily problem, system diagram, parts list | Diagram and parts list approved | Communication & Collaboration |
| 11 | Team system: build | S2 toolkit at team scale | Device, dashboard and alert work end to end | Debugging & Testing |
| 12 | Capstone demo | Presenting a system, live demo | System solves a daily problem; demoed | Communication & Collaboration |

### S3 Become an IoT Product Maker

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Users and problem | Interviewing 3 users, problem statement | Problem confirmed by real users | Product Thinking |
| 2 | Spec and cost | Requirements, bill of materials, cost per unit | Spec and BOM written | Design |
| 3 | Reliable firmware | State machines, watchdog, WiFi reconnect | Runs 24 h without a reset | Debugging & Testing |
| 4 | Power and enclosure | Battery, sleep modes, case design | Runs on battery inside its case | Building |
| 5 | Cloud access | Cloud MQTT or Firebase, passwords, TLS basics | Works from outside the home network | Technical Decision-Making |
| 6 | Over-the-air updates | OTA workflow, versioning | New firmware installed without a cable | Building |
| 7 | Smart feature | Rules on data or a TinyML model | Device detects a pattern on its own | Problem Solving |
| 8 | User testing | Test with 2 real users, fix list | Top 3 issues fixed | Debugging & Testing |
| 9 | Product polish | App UX, onboarding, setup steps | New user sets it up without help | Design |
| 10 | Price and market | Cost, price, target buyer, channel | One-page business case | Product Thinking |
| 11 | Marketing kit | Landing page, 30-second demo video, one-pager | Kit published | Communication & Collaboration |
| 12 | Demo Day and pitch | Whole program toolkit | Product demoed and pitched | Communication & Collaboration |
