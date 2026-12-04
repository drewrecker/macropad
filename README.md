# Drew's Macropad repository

I recently purchased an Adafruit MacroPad (<https://www.adafruit.com/product/5128>) and I wanted to keep a repository of some of my custom macros I created so that in case I need to reset my Macropad, I have an updated repo of the Macros I like to use.
This will be a running list of the custom Macros I setup to be able to use between MacOS and Windows 10 (Some Windows 11 too).
This includes libs from CircuitPython to be able to easily use this repo as a copy/paste to a Adafruit Macropad running the firmware as determined below. 

## CircuitPython Version
10.3.2 (libraries from the 10.x bundle, 2026-12-02)
[CircuitPython Adafruit Macropad](https://circuitpython.org/board/adafruit_macropad_rp2040/)

## Macro sets
Turn the dial to switch sets; press the dial for the set's 13th action (if any).

| Set | Mac | Windows | Any OS |
|---|---|---|---|
| Microsoft Teams | `mac-teams` | `win-teams` | |
| Slack | `mac-slack` | `win-slack` | |
| Outlook | `mac-outlook` | `win-outlook` | |
| System (screenshots, lock, desktops) | `mac-system` | `win-system` | |
| VS Code | `mac-vs-code` | `win-vs-code` | |
| Photoshop | `mac-adobe-photoshop` | `win-adobe-photoshop` | |
| Premiere Pro | `mac-premiere` | `win-premiere` | |
| Chrome | `mac-chrome` | `win-chrome` | |
| Other browsers | `mac-safari` | | `linux-firefox` |
| Basics (copy/paste/etc.) | | `windows` | |
| Git / terminal snippets | | | `git` |
| Claude Code | | | `claude-code` |
| OpenAI Codex CLI | | | `codex` |
| Zoom, Media, YouTube, Mouse, Numpad, Tones, Helldivers II | | | ✓ |

Don't need a set? Delete its file from `macros/` on the board to shorten the dial list.

### Behavior
- **Remembers your set:** the pad starts on the set you last rested on for 3+ seconds (stored in the board's NVM flash).
- **Sleeps when idle:** after 5 minutes the OLED and LEDs turn off. Any key, turn, or dial press wakes it; that first input is swallowed so it can't fire a macro blind.
- Tune both via `SLEEP_AFTER` / `SAVE_AFTER` at the top of `code.py`.

## Flashing / updating the board
1. **Firmware:** download the `.uf2` for the MacroPad from the CircuitPython link above.
2. Unplug the MacroPad. **Hold the dial (encoder) button down** while plugging it in, then let go. A drive called `RPI-RP2` appears.
3. Drag the `.uf2` onto `RPI-RP2`. The board reboots and shows up as `CIRCUITPY`.
4. Copy `code.py`, `lib/` and `macros/` from this repo onto `CIRCUITPY`, replacing what's there. It restarts automatically.

## Checking macros before copying
```bash
python3 tools/check_macros.py
```
Loads every macro file on your computer and reports any that the board would skip.
