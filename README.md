# 🟩 RGB LED Scoreboard

> A network-controlled **RGB LED matrix scoreboard** built from WS2812 strips: an Arduino Mega reads display data over **Ethernet** and renders text and numbers through a **hand-built 5×7 font**, while a Python console on a laptop pushes live updates — team names, scores, overs and wickets for a **cricket scoreboard**, plus a scrolling advertising band.

![Platform](https://img.shields.io/badge/Arduino_Mega_2560-ATmega2560-00979D) ![LEDs](https://img.shields.io/badge/WS2812_RGB_%2B_FastLED-blue) ![Link](https://img.shields.io/badge/Ethernet-ENC28J60_%2F_EtherCard-blue) ![Host](https://img.shields.io/badge/Python_Console-TCP-3776AB) ![Font](https://img.shields.io/badge/Custom_5×7_Font-informational) ![PCB](https://img.shields.io/badge/EAGLE_PCB-custom-informational)

<p align="center">
  <img src="images/scoreboard_sample.png" alt="Scoreboard rendering a cricket score in the custom font" width="720"><br>
  <em>A cricket score rendered in the scoreboard's own 5×7 font (preview generated from the project's font data).</em>
</p>

---

## Overview

This is a **large RGB dot-matrix display** driven by addressable WS2812 LED strips, laid out as a **7-pixel-tall canvas 252 columns wide** and split into three regions:

| Region | Width (px) | Purpose |
|---|---|---|
| **Score** | 60 | live score / numbers |
| **Name** | 96 | team or player name |
| **Ad** | 126 | scrolling advertising / messages |

An **Arduino Mega 2560** holds the whole frame buffer in memory (`CRGB score[7][60]`, `name[7][96]`, `ad[7][126]`) and streams it to the strips with **FastLED**. Display content arrives over the network: the Mega runs an **ENC28J60 Ethernet** interface (via the `EtherCard` library) at a static address, listening for data, and a **Python console** on a laptop sends updates over a plain **TCP socket**.

## How it works

```
┌────────────────────┐        TCP / Ethernet        ┌──────────────────────┐        WS2812 data        ┌─────────────────┐
│  Python console     │  ───────────────────────────▶ │  Arduino Mega 2560    │ ─────────────────────────▶ │  RGB LED panels  │
│  (laptop)           │     score / name / overs      │  + ENC28J60 Ethernet  │   FastLED frame buffer     │  score·name·ad   │
│  builds the frame   │       wickets / ad text       │  renders 5×7 font     │                            │                  │
└────────────────────┘                                └──────────────────────┘                            └─────────────────┘
```

- **The font is hand-built.** Every glyph (`A`–`Z`, `0`–`9`) is a **5×7 bitmap** defined by hand as a `bool[7][5]` pattern — the same font lives in both the Arduino library and the Python host, so what you type on the laptop is exactly what lights up on the panels.
- **The host composes, the board renders.** The Python side ([`host/scoreboard_console.py`](host/scoreboard_console.py)) has dedicated senders — `SendBattingName`, `SendBowlingName`, `SendBattingScore`, `SendBowlingScore`, `SendOvers`, `SendWickets`, `SendAd` — that map a cricket match onto the three display regions and push each update to the board over TCP.
- **Memory-mapped regions.** Keeping score / name / ad as separate buffers means one region can scroll (the ad band) while the others hold a static score — no flicker, no re-sending the whole frame.

<p align="center">
  <img src="images/custom_font.png" alt="The full custom 5×7 character set, A–Z and 0–9" width="720"><br>
  <em>The complete hand-built 5×7 character set, rendered from the project's own glyph data.</em>
</p>

## Hardware

- **Arduino Mega 2560 (Pro Mini)** — enough RAM and I/O to hold the full frame buffer and drive multiple WS2812 data lines.
- **ENC28J60 Ethernet** module — wired networking to the board (static IP), so the laptop can update the display over a LAN cable.
- **WS2812 (NeoPixel) RGB strips** — the display surface, arranged as the score / name / ad panels.
- **Custom PCB (EAGLE)** — a driver board with the Mega headers, level shifting and a **12 V → 5 V** supply for the strips. Source schematic, board and Gerbers are in [`hardware/eagle/`](hardware/eagle).

## 📂 Repository contents

- [`firmware/Scoreboard/`](firmware/Scoreboard) — the Arduino sketch: Ethernet receive loop, frame buffer and FastLED output
- [`firmware/libraries/USAMindiyaCreations/`](firmware/libraries/USAMindiyaCreations) — the custom display library: the 5×7 font patterns and the `setchar` / `setLEDS` / `printDisplay` rendering API
- [`firmware/test_sketches/`](firmware/test_sketches) — bring-up sketches (strip count/addressing check, brightness test)
- [`host/`](host) — the Python control console (`scoreboard_console.py`) and a minimal `send_data_example.py`
- [`hardware/eagle/`](hardware/eagle) — EAGLE schematic, board and Gerbers for the driver PCB

> **Firmware:** Arduino Mega 2560. Libraries: `FastLED`, `EtherCard`. Set the board's static IP/MAC in the sketch, wire the ENC28J60 and WS2812 data pins, and flash.
> **Host:** `python host/scoreboard_console.py` — point `HOST`/`PORT` at the board's address and send updates.

---

*The network address and MAC in the firmware are the board's own LAN values (not secrets). A photo and a short demo clip of the assembled board are still to be added.*
