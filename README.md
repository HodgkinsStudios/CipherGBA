<p align="center">
  <img src="assets/branding/ciphergba_icon.png" alt="CipherGBA by HodgkinsStudios" width="360">
</p>

<h1 align="center">CipherGBA</h1>
<p align="center"><strong>A Linux Game Boy Advance emulator written in C++17</strong></p>
<p align="center">Developed by <strong>HodgkinsStudios</strong></p>

<p align="center">
  <a href="https://github.com/HodgkinsStudios/CipherGBA/releases/latest"><strong>Download</strong></a> ·
  <a href="#build-from-source">Build from source</a> ·
  <a href="#documentation">Documentation</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

CipherGBA emulates the Nintendo **Game Boy Advance** with a separately buildable C++17 core, integrated high-level emulation (HLE) BIOS, and support for an optional user-supplied original GBA BIOS. The native Linux X11 frontend follows the CipherSMS menu organization and dark palette.

## Features

- **Cartridges:** Load Game Boy Advance games from `.gba` files and supported `.zip` archives.
- **Video:** Aspect-preserving scaling, windowed mode, fullscreen, and optional stretched fullscreen.
- **Audio:** GBA sound emulation, channel controls, and host audio output.
- **Controls:** Keyboard and gamepad support, customizable bindings for all ten standard GBA buttons, and controller detection/reconnection.
- **Persistence:** SRAM, Flash, and EEPROM battery saves; five save-state slots; PNG screenshots.
- **Tools:** TAS input recording/playback, AVI recording, and supported RAW, CodeBreaker, GameShark, and Action Replay cheat codes.
- **BIOS options:** Built-in HLE or an original 16 KiB GBA BIOS supplied by the user.
- **Architecture:** Reusable emulator core separated from its native X11 desktop frontend.

The desktop menu bar provides **File · Input · Configure · System · Record · Audio · TAS · Cheats · Help**, with controller configuration, cheats, and About available inside the application window. Fast-forward and rewind controls are not included.

See the [frontend guide](docs/FRONTEND.md) and [platform documentation](docs/PLATFORMS.md) for implementation and platform differences.

## Build from source

Ubuntu Linux (X11 or XWayland):

```sh
sudo apt install build-essential cmake libx11-dev zlib1g-dev python3 libsdl2-2.0-0 libgtk-3-0
./build.sh
./run.sh
```

Keep the shared core library beside the executable. Use `-DPIXELGBA_BUILD_GUI=OFF` for a core-only build. The 0.4.0 source is prepared for release; the Download link points to the latest actually published release.

## Controls

Default keyboard bindings:

| GBA input | Keyboard |
| --- | --- |
| A / B | Z / X |
| Start / Select | Enter / Backspace |
| D-pad | Arrow keys |
| L / R | A / S |

Bindings can be changed under **Configure → Controller Input**.

Shortcuts: Esc cycles display modes; F11 toggles fullscreen; F5/F8 save/load state; F6 cycles slots; F7 pauses; F9 captures a screenshot.

## Accuracy and testing

The documented test-suite baseline is **6,994 of 6,998 scored checks (99.9428%)**, both with the integrated HLE BIOS and with an original BIOS. **Four HBlank-related checks remain unresolved.** This is a previously recorded result, not a fresh test run or a claim of perfect hardware accuracy.

Automated builds and smoke tests cover important regressions, but successful CI does **not** establish full game compatibility, real-device GUI correctness, or sustained full speed on every computer.

Read the [accuracy report](docs/ACCURACY.md), [compatibility guidance](docs/COMPATIBILITY.md), and [platform acceptance checklist](docs/PLATFORM_ACCEPTANCE.md) for the evidence and limitations.

## Documentation

| Guide | Contents |
| --- | --- |
| [Frontend](docs/FRONTEND.md) | Desktop layout, menus, input configuration, display behavior |
| [Platform support](docs/PLATFORMS.md) | Supported systems, packaging, and host-specific behavior |
| [Cheat codes](docs/CHEATS.md) | Supported formats, syntax, and code editing |
| [Accuracy](docs/ACCURACY.md) | Test methodology, numerical results, unresolved checks |
| [Performance](docs/PERFORMANCE.md) | Build optimization and performance diagnostics |
| [Development](docs/DEVELOPMENT.md) | Architecture and remaining validation priorities |
| [Changelog](CHANGELOG.md) | Release history and documentation updates |

## Legal and licensing

CipherGBA is an independent emulator and is **not affiliated with or endorsed by Nintendo**. No copyrighted Nintendo game ROMs or BIOS images are distributed with the project. Use software and firmware you are legally entitled to use.

A project-wide public license has **not** been selected. Certain attributed cheat-table data is covered by file-specific **MPL-2.0** terms; see [Third-party notices](THIRD_PARTY_NOTICES.md).
