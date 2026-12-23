# SANEA workshops

Dec 22, 2026 · @Sane3

One session, one working build. Free for students of the program each workshop belongs to, and run during that program's term. Guests from outside can register; guest fee: to set.

## Sanea Voice · ages 15–19

| Item | Detail |
| --- | --- |
| Length | 1 session × 3 h, in person |
| Product | Voice assistant on an ESP32 that wakes on «صانع» and runs «نوّر» and «اطفي» with no internet |
| Needs | Laptop; SANEA kit (ESP32, I2S microphone, LED ring, speaker), pre-wired and used in the room. Real hardware is needed: a simulator has no working microphone |
| Program | IoT Maker, during S2 or S3; free for IoT Maker students |
| Fee | Free for IoT Maker students; guests: to set |

| Time | Step | Knowledge | Done when |
| --- | --- | --- | --- |
| 0:00–0:20 | Assistant's light | ESP32, LED ring | Ring shows listening and idle |
| 0:20–1:00 | Record voice data | I2S microphone, Edge Impulse data forwarder; «صانع» / «نوّر» / «اطفي» / noise | Samples recorded from several voices |
| 1:00–1:40 | Train the model | Keyword model, accuracy, test set | Model passes its test set |
| 1:40–2:30 | Run it on ESP32 | Arduino library export, inference, command → action | Commands switch the light with no internet |
| 2:30–3:00 | Test and present | Testing with a new voice, presenting | Works with a new voice; student demos it |

## Booking System in 3 Hours · ages 14–19

The way into Software Maker, which has no camp. The student leaves with a working console program and a taste of the M1 method.

| Item | Detail |
| --- | --- |
| Length | 1 session × 3 h, in person or online |
| Product | Console booking system for a PlayStation café: shows the day's slots, books one, refuses a clash, prints the day's income |
| Needs | Laptop; online C++ compiler (nothing to install) |
| Program | Software Maker; free for Software Maker students, run during M1 as a first build day |
| Leads to | For guests: Software Maker M1 (keyword SOFTWARE) |
| Fee | Free for Software Maker students; guests: to set; whether a guest fee is credited to M1: to confirm |

| Time | Step | Knowledge | Done when |
| --- | --- | --- | --- |
| 0:00–0:20 | Show today's slots | Compile and run, `cout`, strings | Every hour prints with its price |
| 0:20–1:00 | Book a slot | Variables, `cin`, arithmetic | 2 hours on a PS5 gives the right price |
| 1:00–1:40 | Refuse a clash | `if`/`else`, an array of taken hours | Booking a taken hour is refused |
| 1:40–2:30 | A full day | `while` loop, running total | Many bookings; day's income correct |
| 2:30–3:00 | Test and present | Testing with a classmate, presenting | Classmate books without help; student demos it |
