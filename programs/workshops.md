# SANEA workshops

Dec 22, 2026 · @Sane3

One session, one working build. Program workshops are free for students of their program and run during its term; guests can register (guest fee: to set). The Embedded AI and IoT workshop is an open introduction.

## Embedded AI and IoT: the light that hears you · ages: to confirm

The introduction for anyone new to the field: what Embedded, IoT and Embedded AI are, learned by building one simple prototype. First run: Saturday 30 January 2027. It differs from Sanea Voice, which goes deep into recording, training and testing a voice model.

| Item | Detail |
| --- | --- |
| Length | 1 session × 3 h, in person |
| Need | Your hands are full or you are across the room, and you want the light on |
| Product | One light controlled three ways: a button, a phone, then the student's voice («نوّر» / «اطفي») |
| Needs | Laptop; SANEA kit per pair (ESP32, button, LED ring, I2S microphone), pre-wired and used in the room |
| Entry | Open; no experience needed |
| Leads to | IoT Maker (keyword IOT) |
| Fee | To set |

**One product, three layers.** Each idea is taught only when the light needs it.

| Layer | The light can now | The idea in one line |
| --- | --- | --- |
| Embedded | Turn on from a button | A small computer inside a device: reads an input, decides, acts |
| IoT | Turn on from a phone | The same device, connected to a network so it can be controlled and followed from elsewhere |
| Embedded AI | Turn on from a word | A small trained model on the board recognises the word, with no internet |

| Time | Step | What happens | Done when |
| --- | --- | --- | --- |
| 0:00–0:15 | Feature | Demo of the finished light; the need behind it | Students can say what it does and for whom |
| 0:15–0:30 | Analyse | «عشان النور يسمعك، محتاج يعرف إيه؟» Students list: act, connect, understand | The three layers are on the board in their words |
| 0:30–1:00 | Embedded | Learn 10 min: ESP32, input, decision, output. Build 20 min: button → light; change the colour | Button turns the light on and off |
| 1:00–1:35 | IoT | Learn 10 min: WiFi, a device's address, a request. Build 25 min: control page on the phone | Phone turns the light on and off |
| 1:35–1:45 | Break | | |
| 1:45–2:30 | Embedded AI | Learn 10 min: examples → model → confidence. Record 10 min: each pair adds samples and sees them join the training data. Build 25 min: load the prepared model, connect word → light | «نوّر» turns the light on |
| 2:30–2:45 | Test | The three cases below | Results written down, including failures |
| 2:45–3:00 | Present | Each pair demos one layer and explains one choice; next step | Maker Record entry: Building |

| Test | Expected |
| --- | --- |
| Say «نوّر» from one metre | Light turns on |
| Say another word | Light does not change |
| Turn WiFi off, say «نوّر» | Still works; the phone page does not. This is the difference between IoT and Embedded AI |

**Instructor notes**

- The model is trained before the day. Samples recorded in the room show how training works; they do not change that day's model.
- Install the board package and libraries on every laptop beforehand, or bring boards already programmed; the first build is slow.
- Use a dedicated router. Give each kit its own name and address, so a phone controls only its own light.
- Pilot the full session on real kits before registration opens. If voice and WiFi don't run well together, load them as two separate programs.
- USB power only; no mains wiring.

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
