<p align="center">
  <img src="assets/branding/ciphergba_icon.png" width="144" alt="CipherGBA logo" />
</p>
<h1 align="center">CipherGBA</h1>
<p align="center"><strong>Game Boy Advance emulation for Linux</strong><br />Independent C++17 core · Native X11 desktop frontend · Reproducible hardware testing</p>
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
  <a href="#documentation">Documentation</a> ·
  <a href="CHANGELOG.md">Release notes</a> ·
  <a href="#hardware-accuracy">Hardware accuracy</a>
</p>

## Overview

CipherGBA is an independent Game Boy Advance emulator for Linux, developed by HodgkinsStudios, with a separately buildable C++17 hardware core and a native X11 desktop interface. It emphasizes deterministic hardware behavior, reproducible diagnostics and a consistent desktop experience across the Cipher emulator family.

| Integrated HLE BIOS | Original GBA BIOS | Numerical suite pass rate |
| :---: | :---: | :---: |
| **6,994 / 6,998** | **6,994 / 6,998** | **99.9428%** |

All four unresolved assertions belong to one HBlank timing group with documented upstream reliability concerns. The numerical pass rate describes the recorded diagnostic suite, not universal hardware accuracy.

## What's new in 0.4.0

- Redesigned the Linux desktop interface to follow CipherNES, with six compact menus, Light/Dark/System appearance, centralized preferences and a branded idle screen.
- Updated controller configuration, cheat management and keyboard menu navigation, including per-binding unassignment and persistent appearance settings.
- Consolidated default runtime storage under a per-user data directory, with non-destructive legacy data import.
- Retained five save-state slots, three display modes, individual audio-channel controls, screenshots, AVI recording and TAS tools.
- Focused active distribution on Linux x86-64, with portable Release builds and SHA-256 package verification.
- Preserved the existing GBA core; December 12, 2026 regression runs reproduced 6,994/6,998 checks in both BIOS modes.

[Release notes](RELEASE_NOTES.md) · [Full changelog](CHANGELOG.md) · [Release validation](docs/RELEASE_0.4_VALIDATION.md)

## Desktop experience

Six compact menus, Light/Dark/System appearance, unified preferences, keyboard and gamepad configuration, save states, screenshots, AVI capture, TAS recording and playback, and an integrated cheat manager.

<p align="center"><img src="docs/images/main_window.png" width="700" alt="CipherGBA desktop interface" /></p>

[Controller configuration](docs/images/desktop_controller_dark.png) · [Preferences](docs/images/desktop_preferences_dark.png) · [Cheat manager](docs/images/desktop_cheats.png)

## Hardware accuracy

| Diagnostic configuration | PASS | FAIL | Total | Pass rate |
|---|---:|---:|---:|---:|
| Integrated HLE BIOS | 6,994 | 4 | 6,998 | 99.9428% |
| Original GBA BIOS | 6,994 | 4 | 6,998 | 99.9428% |

The recorded GBA suite contains 13 numerically scored categories and an additional visual-only Video category, excluded from the numerical total. Both BIOS configurations produced identical results in the December 12, 2026 frontend regression tests.

### Remaining HBlank assertions

All four reported failures occur in the same Miscellaneous Edge Cases HBlank group. Every other numerically scored check passed in the recorded runs.

| Check | CipherGBA observed | Supplied ROM expected |
|---|---|---|
| Hblank | `0x000004D3` | `0x000004D0` |
| Flip 1 | `0x00000080` | `0x00000087` |
| Flip 2 | `0x000003ED` | `0x000003EC` |
| Flip 3 | `0x000000E3` | `0x000000E5` |

Upstream reports document fragile HBlank expectations and mismatches on physical GBA hardware ([issue #19](https://github.com/mgba-emu/suite/issues/19), [issue #24](https://github.com/mgba-emu/suite/issues/24), [issue #27](https://github.com/mgba-emu/suite/issues/27)). These make test-suite issues a credible explanation for the four mismatches, rather than establishing four independent emulator defects. However, the exact observed values still require matched-ROM physical-hardware verification; a shared emulator timing discrepancy remains possible.

The raw score remains **6,994/6,998 (99.9428%)**. No unresolved assertion is counted as a pass, and no test-specific scoring adjustment or claim of 100% accuracy is made.

[Accuracy and reproduction](docs/ACCURACY.md) · [HBlank timing investigation](docs/HBLANK_PHASE_TRACE.md) · [Validation](docs/VALIDATION.md)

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

Repository access is required to clone. On Ubuntu 22.04 substitute `libgtk-3-0` for `libgtk-3-0t64`. Use `CIPHERGBA_NATIVE_TUNING=OFF ./build.sh` for a portable build or configure CMake with `-DPIXELGBA_BUILD_GUI=OFF` for a core-only build.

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

Default generated runtime data is stored under `~/.local/share/HodgkinsStudios/CipherGBA/`, including BIOS files, battery saves, states, settings, cheats, TAS files, screenshots and recordings. Custom recording folders remain supported. Run `./CipherGBA --data-directory` to locate the exact data path. Legacy executable-relative data is imported once without deleting originals or overwriting newer files.

[User guide](docs/FRONTEND.md) · [User data and migration](docs/USER_DATA.md)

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
