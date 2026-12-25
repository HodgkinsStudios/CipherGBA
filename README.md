<p align="center">
  <img src="assets/branding/ciphergba_icon.png" width="144" alt="CipherGBA logo" />
</p>
<h1 align="center">CipherGBA</h1>
<p align="center"><strong>Game Boy Advance emulation for Linux</strong><br />C++17 / X11</p>
<p align="center">
  <a href="https://github.com/HodgkinsStudios/CipherGBA/releases"><img alt="Source version v0.4.0" src="https://img.shields.io/badge/version-v0.4.0-2563eb?style=flat-square" /></a>
  <img alt="Linux x86-64" src="https://img.shields.io/badge/platform-Linux%20x86--64-475569?style=flat-square" />
  <img alt="C++17" src="https://img.shields.io/badge/language-C%2B%2B17-00599C?style=flat-square" />
  <a href="docs/ACCURACY.md"><img alt="GBA suite 6994 of 6998" src="https://img.shields.io/badge/GBA%20suite-6994%2F6998-16803c?style=flat-square" /></a>
  <a href="https://github.com/HodgkinsStudios/CipherGBA/actions/workflows/linux.yml"><img alt="Linux build workflow" src="https://github.com/HodgkinsStudios/CipherGBA/actions/workflows/linux.yml/badge.svg?branch=main" /></a>
</p>
<p align="center">
  <a href="https://github.com/HodgkinsStudios/CipherGBA/releases/tag/v0.4.0"><strong>Download</strong></a> ·
  <a href="docs/FRONTEND.md">User guide</a> ·
  <a href="#build-from-source">Build from source</a> ·
  <a href="docs/README.md">Documentation</a> ·
  <a href="CHANGELOG.md">Release notes</a> ·
  <a href="#hardware-accuracy">Hardware accuracy</a>
</p>

## Overview

CipherGBA is a Game Boy Advance emulator for Linux written in C++17 with a native X11 desktop frontend and a separately buildable emulation core.

| Integrated HLE BIOS | Original GBA BIOS | Diagnostic pass rate |
| :---: | :---: | :---: |
| **6,994 / 6,998** | **6,994 / 6,998** | **99.9428%** |

**Source version:** v0.4.0.

**Platform support:** Linux (available), Windows and macOS (coming soon).

## Release highlights — v0.4.0

- Updated desktop interface with centralized preferences and Light, Dark and System themes.
- Improved controller configuration, cheat management and keyboard navigation.
- Consolidated user data storage with non-destructive migration.
- Reproduced the existing diagnostic scores in both BIOS modes without changing the emulation core.

[Release notes](RELEASE_NOTES.md) · [Changelog](CHANGELOG.md) · [Release validation](docs/RELEASE_0.4_VALIDATION.md)

## Desktop experience

The native desktop supports configurable keyboard and gamepad controls, fullscreen modes, save states, screenshots, AVI capture, TAS recording and cheat management. See the [user guide](docs/FRONTEND.md) for configuration and controls.

## Hardware accuracy

| Diagnostic configuration | Pass | Fail | Total | Pass rate |
|---|---:|---:|---:|---:|
| Integrated HLE BIOS | 6,994 | 4 | 6,998 | 99.9428% |
| Original GBA BIOS | 6,994 | 4 | 6,998 | 99.9428% |

These results are from the recorded GBA diagnostic suite, which contains 13 numerically scored categories and a separate visual-only Video category. Both BIOS modes reproduced identical scores on December 12, 2026.

The four unresolved assertions belong to the same HBlank timing group. Upstream reports describe fragile expectations on physical hardware, but the cause of these specific mismatches has not been established. All four remain counted as failures.

The [accuracy documentation](docs/ACCURACY.md) identifies the test ROM used, its SHA-256 hash, the remaining mismatches, supporting evidence and reproduction procedure.

[Accuracy and reproduction](docs/ACCURACY.md) · [HBlank timing investigation](docs/HBLANK_PHASE_TRACE.md) · [Release validation](docs/RELEASE_0.4_VALIDATION.md)

## Game compatibility

A comprehensive game ROM compatibility register has not yet been established. Diagnostic scores measure the recorded test assertions, not game startup compatibility, full-game playability or the percentage of GBA hardware accurately emulated.

## Getting started

Download the Linux x86-64 archive and SHA-256 checksum from the [v0.4.0 prerelease](https://github.com/HodgkinsStudios/CipherGBA/releases/tag/v0.4.0). Extract the package, keep the executable and shared core library together, install the runtime dependencies if required, and launch the emulator.

```bash
sudo apt install libx11-6 libxext6 zlib1g libsdl2-2.0-0 libgtk-3-0t64
./CipherGBA
```

Ubuntu 22.04 uses `libgtk-3-0` instead of `libgtk-3-0t64`. Open a legally obtained GBA game through **File → Open ROM**. The integrated HLE BIOS allows operation without external firmware; an original 16 KiB GBA BIOS can optionally be imported through the File menu.

### Build from source

<details>
<summary>Ubuntu Linux (X11 or XWayland)</summary>

```bash
sudo apt update
sudo apt install -y build-essential cmake libx11-dev zlib1g-dev python3 libsdl2-2.0-0 libgtk-3-0t64
git clone https://github.com/HodgkinsStudios/CipherGBA.git
cd CipherGBA
./build.sh
./run.sh
```

On Ubuntu 22.04 substitute `libgtk-3-0` for `libgtk-3-0t64`. Use `CIPHERGBA_NATIVE_TUNING=OFF ./build.sh` for a portable build or configure CMake with `-DPIXELGBA_BUILD_GUI=OFF` for a core-only build.

[Platform support](docs/PLATFORMS.md) · [Development guide](docs/DEVELOPMENT.md) · [Performance](docs/PERFORMANCE.md)

</details>

## Features

| Emulation | Desktop and tools |
|---|---|
| ARM7TDMI CPU, timers, DMA, interrupts and bus timing | Keyboard/gamepad input and remapping; controller detection and reconnection |
| GBA PPU, background layers and sprites | Windowed, aspect-preserving fullscreen and stretched fullscreen |
| Four PSG channels and two direct sound channels | Mute and individual audio-channel controls |
| SRAM, Flash and EEPROM cartridge saves | Battery saves, five save-state slots and screenshots |
| GBA cartridge images and supported ZIP archives | AVI capture and TAS input recording/playback |
| Integrated HLE BIOS and optional original BIOS | Supported RAW, CodeBreaker, GameShark and Action Replay cheats |

## Controls

| GBA input | Default keyboard |
| :--- | :--- |
| A / B | Z / X |
| Start / Select | Enter / Backspace |
| D-pad | Arrow keys |
| L / R | A / S |

| Action | Default |
| :--- | :--- |
| Open ROM / keyboard menu navigation | Ctrl+O / Ctrl+F1 |
| Display mode cycle | Esc |
| Toggle fullscreen | F11 |
| Save / load / next slot | F5 / F8 / F6 |
| Pause | F7 |
| Screenshot | F9 |
| Configure keyboard or controller | Settings → Controller configuration |

See the [user guide](docs/FRONTEND.md) and [user data guide](docs/USER_DATA.md) for configuration, save file locations and migration.

## Known limitations

- Four unresolved HBlank timing assertions require matched-ROM physical-hardware verification. The visual-only Video category also requires further validation.
- Physical controller acceptance, audio output and latency, graceful GUI shutdown, fullscreen behavior and sustained full-speed operation across target systems remain subject to further testing.
- Explicitly unassigned gamepad bindings use input-map format V7, which older builds cannot read. Back up saves, states and input settings before upgrading or rolling back.
- The current desktop distribution targets Linux x86-64 with X11 or XWayland.

[Platform acceptance checklist](docs/PLATFORM_ACCEPTANCE.md)

## Documentation

| Getting started | Technical reference |
|---|---|
| [User guide](docs/FRONTEND.md) | [Core development and architecture](docs/DEVELOPMENT.md) |
| [Build and platform support](docs/PLATFORMS.md) | [Accuracy and diagnostics](docs/ACCURACY.md) |
| [Cheat codes](docs/CHEATS.md) | [HBlank phase investigation](docs/HBLANK_PHASE_TRACE.md) |
| [User data and migration](docs/USER_DATA.md) | [Performance](docs/PERFORMANCE.md) |
| [Release notes](CHANGELOG.md) | [Validation](docs/VALIDATION.md) |
| [Publishing](PUBLISHING.md) | [Release verification](docs/RELEASE_0.4_VALIDATION.md) |

See the [documentation index](docs/README.md) for additional technical references.

Source is separated into `CipherGBA_Core/` (hardware emulation and core API), `CipherGBA_Frontend/` (native Linux desktop frontend), and `.github/scripts/` (diagnostic and regression tooling).

## Reporting issues

Please include the CipherGBA version, Linux distribution, BIOS mode, ROM SHA-256, expected and observed behavior, and steps to reproduce. Search [existing issues](https://github.com/HodgkinsStudios/CipherGBA/issues) first. Do not attach copyrighted ROMs or firmware.

## Acknowledgements

CipherGBA benefits from independent diagnostic suites and the wider Game Boy Advance hardware research community.

| Project | Contribution |
| :--- | :--- |
| [mGBA test suite](https://github.com/mgba-emu/suite) | Independent GBA hardware diagnostics and upstream investigation of test expectations. |
| [mGBA](https://github.com/mgba-emu/mgba) — Jeffrey Pfau | Attributed cheat-device substitution tables, distributed under file-specific MPL-2.0 terms. |

Special thanks to the authors of independent GBA test ROMs, physical-hardware testers and the wider emulation and preservation community for sharing their knowledge and reproducible research.

For attribution and licensing information, see [Third-party notices](THIRD_PARTY_NOTICES.md).

## License

CipherGBA is developed by Jacob Hodgkins (HodgkinsStudios). A project-wide public license has not yet been selected. Attributed cheat-table data is distributed under file-specific MPL-2.0 terms; see [third-party notices](THIRD_PARTY_NOTICES.md) and the [MPL-2.0 license text](docs/licenses/MPL-2.0.txt). No commercial game ROMs or original GBA BIOS images are distributed.

Nintendo and Game Boy Advance are trademarks of their respective owners. CipherGBA is an independent project and is not affiliated with or endorsed by Nintendo.
