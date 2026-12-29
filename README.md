# 🟩 Ethernet LED Cricket Scoreboard

> An **8 ft × 4 ft Ethernet-controlled RGB LED cricket scoreboard** built for the **Ananda College Old Boys' Association (ACOBA), East Coast USA**. An Arduino Mega reads display data over **Ethernet** and renders text and numbers through a **hand-built 5×7 font** on WS2812 panels, while a Python console pushes live updates — team names, scores, overs and wickets — plus a scrolling advertising band. **I led the project and developed the custom driver PCB and control software.**

![Role](https://img.shields.io/badge/Role-Project_Lead_%7C_PCB_%7C_Control_Software-8A2BE2) ![Build](https://img.shields.io/badge/8_ft_×_4_ft-LED_Scoreboard-informational) ![For](https://img.shields.io/badge/For-Ananda_College_OBA_(East_Coast_USA)-8A1538)

![Platform](https://img.shields.io/badge/Arduino_Mega_2560-ATmega2560-00979D) ![LEDs](https://img.shields.io/badge/WS2812_RGB_%2B_FastLED-blue) ![Link](https://img.shields.io/badge/Ethernet-ENC28J60_%2F_EtherCard-blue) ![Host](https://img.shields.io/badge/Python_Console-TCP-3776AB) ![Font](https://img.shields.io/badge/Custom_5×7_Font-informational) ![PCB](https://img.shields.io/badge/EAGLE_PCB-custom-informational)

<p align="center">
  <img src="images/scoreboard_sample.gif" alt="A live cricket frame on the scoreboard — teams, score, overs and a scrolling ad line" width="760"><br>
  <em>A live cricket frame (THOMIANS v ROYAL) with the ad band scrolling — team names, scores and overs rendered through the scoreboard's own 5×7 font, with the field labels silk-screened on the board face.</em>
</p>

---

## Overview

Built for the **Ananda College Old Boys' Association, East Coast USA**, this is an **8 ft × 4 ft** RGB dot-matrix display driven by addressable WS2812 LED strips. I **led the project end to end** — designing the **custom driver PCB** and writing both the **on-board firmware and the laptop control software**.

The display is a **7-pixel-tall canvas 252 columns wide**, split into three regions:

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
