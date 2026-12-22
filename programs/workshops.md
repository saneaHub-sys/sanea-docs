# SANEA workshops

Dec 22, 2026 · @Sane3

One session, one working build. Not tied to a camp or program.

## Sanea Voice · ages 15–19

| Item | Detail |
| --- | --- |
| Length | 1 session × 3 h, in person |
| Product | Voice assistant on an ESP32 that wakes on «صانع» and runs «نوّر» and «اطفي» with no internet |
| Needs | Laptop; SANEA kit (ESP32, I2S microphone, LED ring, speaker), pre-wired before the workshop |
| Fee | To set |

| Time | Step | Knowledge | Done when |
| --- | --- | --- | --- |
| 0:00–0:20 | Assistant's light | ESP32, LED ring | Ring shows listening and idle |
| 0:20–1:00 | Record voice data | I2S microphone, Edge Impulse data forwarder; «صانع» / «نوّر» / «اطفي» / noise | Samples recorded from several voices |
| 1:00–1:40 | Train the model | Keyword model, accuracy, test set | Model passes its test set |
| 1:40–2:30 | Run it on ESP32 | Arduino library export, inference, command → action | Commands switch the light with no internet |
| 2:30–3:00 | Test and present | Testing with a new voice, presenting | Works with a new voice; student demos it |
