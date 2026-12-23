# SANEA IoT Maker · أول خطوة في هندسة إنترنت الأشياء · ages 14–19

Dec 22, 2026 · @Sane3

From a first Arduino circuit to an IoT product that solves a daily problem and can be sold. Every semester ends with a product the student can show.

## Sheet

| Item | Detail |
| --- | --- |
| Length | 3 semesters; each 12 sessions × 2 h, one a week |
| Entry | S1 by Software Maker L1 Basic, the IoT Maker Camp camp, or a placement build; S2 and S3 after the previous semester or a placement build |
| Needs | Own kit: Arduino (S1), ESP32, relay and sensors (S2); laptop with Node-RED; Android phone with MIT AI2 Companion (S2); online students start on the Wokwi simulator |
| Safety | Low-voltage loads only (12 V max); no mains wiring |
| Competitions | FLL, FTC, ISEF Egypt, Robotics for Good, IC-SIT |

| Semester | Capstone | EGP / month |
| --- | --- | --- |
| S1 Become a Builder | Device that solves a home problem | 1,000 |
| S2 Become a Connected Builder | IoT system for a daily problem, with Node-RED dashboard and phone app | 1,200 |
| S3 Become an IoT Product Maker | Market-ready product with price, marketing kit and pitch | 1,300 |

## Camp: IoT Maker Camp

Ages 15–19 · in person or hybrid · 6 sessions × 2 h. Crash course of S1 and S2: sessions 1–3 are S1 weeks 6–8, sessions 4–6 are S2 weeks 4–8. Two separate builds: an obstacle-avoiding robot (sessions 1–3), then Scooter Guard, an anti-theft system for a scooter or bike with a Node-RED dashboard, Telegram alerts and a phone app (sessions 4–6).

| Session | From | Feature | Knowledge | Done when |
| --- | --- | --- | --- | --- |
| 1 | S1 | Robot drive base | ESP32, motor driver, PWM speed, turning | Robot drives straight and turns on command |
| 2 | S1 | Robot senses obstacles | Ultrasonic ranging, thresholds, decision logic | Stops and turns before hitting a wall |
| 3 | S1 | Obstacle-avoiding robot | Servo sensor scan, choosing the clear side, I2C OLED status, battery | Finishes the obstacle course on its own |
| 4 | S2 | Scooter Guard on the network | ESP32 WiFi, MPU6050 motion sensor (I2C), movement threshold, MQTT publish / subscribe, local broker | Moving the guard sends an MQTT alarm; the buzzer sounds when armed |
| 5 | S2 | Alarm system in Node-RED | Node-RED flows, armed state, Telegram alert node, rate limit, event log, dashboard | Armed guard moved: one Telegram alert within 5 s; dashboard shows state, battery and log |
| 6 | S2 | Phone app and demo | App Inventor screens, HTTP to Node-RED: arm, disarm, find (beep), last alerts | Phone arms and disarms the guard, receives the alert and makes it beep; system demoed |

Before session 4: Node-RED installed on each laptop; phone and laptop on the same WiFi.

Scooter Guard kit: ESP32, MPU6050, buzzer, OLED, power bank, small case with a strap. It runs on its own power bank and never connects to the scooter's battery or wiring. Students test it on the desk; a scooter or bike is used only for the demo.

## Week by week

### S1 Become a Builder

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | SOS light | Arduino, digital output, breadboard, timing | Blinks the SOS pattern | Building |
| 2 | Smart traffic light | Sequencing, states, timing | 3 LEDs follow real timing | Problem Solving |
| 3 | Automatic night light | Light sensor, analog input, threshold | Turns on only when dark | Building |
| 4 | Door alarm | Motion and door sensors, buzzer, conditions | Alarm only when armed | Design |
| 5 | Fridge-door alert | `millis()` timers, combining inputs | Beeps if the door stays open 30 s | Product Thinking |
| 6 | Robot drive base | Motor driver, PWM speed, turning | Drives straight and turns on command | Building |
| 7 | Robot senses obstacles | Ultrasonic ranging, decision logic | Stops before hitting a wall | Problem Solving |
| 8 | Obstacle-avoiding robot | Servo sensor scan, choosing the clear side | Finishes the obstacle course alone | Technical Decision-Making |
| 9 | Phone-controlled robot | Bluetooth, serial commands | Phone app drives the robot | Building |
| 10 | Debugging lab | Multimeter, isolate → test → verify | Planted faults found and fixed | Debugging & Testing |
| 11 | Home problem sprint | Problem statement, sketch, parts list | Problem and plan approved | Product Thinking |
| 12 | Capstone: My Invention | S1 toolkit | Device solves a home problem; demoed | Communication & Collaboration |

### S2 Become a Connected Builder

| Wk | Feature | Knowledge | Done when | Evidence |
| --- | --- | --- | --- | --- |
| 1 | ESP32 on WiFi | ESP32, WiFi, reading sensors | Readings print over WiFi | Building |
| 2 | Status screen | I2C OLED, libraries | Screen shows live readings | Building |
| 3 | Switching real loads safely | Relay module, low-voltage loads, safety rules | Relay switches a 12 V pump or lamp safely | Technical Decision-Making |
| 4 | Devices talk: MQTT | Publish / subscribe, topics, local broker | Two devices exchange messages | Problem Solving |
| 5 | Node-RED flows | Nodes, logic, debugging flows | Flow reacts to sensor messages | Design |
| 6 | Node-RED dashboard | Gauges, buttons, charts | Dashboard shows data and controls a device | Design |
| 7 | Alerts | Telegram node, conditions, rate limits | Alert reaches the phone once per event | Product Thinking |
| 8 | Phone app | App Inventor screens, buttons, HTTP to Node-RED | App controls the device and shows readings | Product Thinking |
| 9 | Data history | Logging, daily summary, charts | A week of data charted | Building |
| 10 | Guided system: water tank monitor | Water level sensing, pump relay, dashboard, app, alerts | Pump stops when full; app shows level | Debugging & Testing |
| 11 | Team system sprint | Choosing a daily problem, system diagram | Diagram and parts list approved | Communication & Collaboration |
| 12 | Capstone: IoT system | S2 toolkit | System solves a daily problem; demoed | Communication & Collaboration |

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
