<p align="center">
  <img src="assets/branding/ciphergba_icon.png" width="240" alt="CipherGBA logo" />
</p>
<h1 align="center">CipherGBA</h1>
<p align="center"><strong>Game Boy Advance emulation for Linux</strong><br />Independent C++17 core · Native X11 desktop frontend · Reproducible hardware testing</p>
<p align="center">
  <a href="https://github.com/HodgkinsStudios/CipherGBA/releases"><img alt="Development version v0.4.0" src="https://img.shields.io/badge/version-v0.4.0-2563eb?style=flat-square" /></a>
  <img alt="Linux x86-64" src="https://img.shields.io/badge/platform-Linux%20x86--64-475569?style=flat-square" />
  <img alt="C++17" src="https://img.shields.io/badge/language-C%2B%2B17-00599C?style=flat-square" />
  <a href="docs/ACCURACY.md"><img alt="Recorded suite score 6994 of 6998" src="https://img.shields.io/badge/accuracy-99.9428%25-16803c?style=flat-square" /></a>
  <a href="https://github.com/HodgkinsStudios/CipherGBA/actions/workflows/linux.yml"><img alt="Linux build workflow" src="https://github.com/HodgkinsStudios/CipherGBA/actions/workflows/linux.yml/badge.svg?branch=main" /></a>
</p>
<p align="center">
  <a href="https://github.com/HodgkinsStudios/CipherGBA/releases"><strong>Downloads</strong></a> ·
  <a href="docs/FRONTEND.md">User guide</a> ·
  <a href="#build-from-source">Build from source</a> ·
  <a href="#documentation-and-developer-resources">Documentation</a> ·
  <a href="CHANGELOG.md">Release notes</a> ·
  <a href="#hardware-accuracy">Hardware accuracy</a>
</p>

## At a glance

CipherGBA is an independent Game Boy Advance emulator developed by HodgkinsStudios. It combines a separately buildable C++17 hardware emulation core with a native Linux X11 frontend styled after CipherNES. Development emphasizes deterministic hardware behavior, reproducible diagnostics and a consistent desktop experience.

| Integrated HLE BIOS | Original GBA BIOS | Recorded numerical suite score |
| :---: | :---: | :---: |
| **6,994 / 6,998** | **6,994 / 6,998** | **99.9428%** |
| 13 scored categories | Identical numerical result | Four suspected test-suite false positives in one HBlank group |

The only four reported failures in this numerical suite are confined to a timing-sensitive HBlank test group with documented upstream reliability problems on physical hardware. They remain unresolved in the raw results; no confirmed correction or adjusted score is claimed.

**Current source version:** v0.4.0 · Linux-only desktop release candidate. See [GitHub Releases](https://github.com/HodgkinsStudios/CipherGBA/releases) for available published builds and [Actions](https://github.com/HodgkinsStudios/CipherGBA/actions) for build status. The numerical suite was rerun locally after the frontend redesign and storage migration on December 12, 2026; both BIOS modes again achieved 6,994 / 6,998. The core source is unchanged.

## Install and play

<p align="center">
  <img src="docs/images/main_window.png" width="640" alt="CipherGBA Linux desktop interface" />
</p>
<p align="center"><em>CipherNES-inspired native X11 frontend — local UI redesign.</em></p>

Browse [available releases](https://github.com/HodgkinsStudios/CipherGBA/releases) or build the current source locally. For the v0.4.0 Linux x86-64 tarball, once published, extract the package, keep the shared core library beside the executable, and run:

```bash
./CipherGBA
```

On Ubuntu 22.04, install the runtime dependencies if needed:

```bash
sudo apt install libx11-6 libxext6 zlib1g libsdl2-2.0-0 libgtk-3-0
```

Ubuntu 24.04 may use `libgtk-3-0t64` instead of `libgtk-3-0`. Open a legally obtained game with **File → Open ROM**. The integrated HLE BIOS allows operation without an external firmware file; an original 16 KiB GBA BIOS can optionally be loaded through the File menu. No commercial game ROMs or BIOS images are bundled.

### Build from source

<details>
<summary>Ubuntu Linux (X11 or XWayland)</summary>

```bash
sudo apt update
sudo apt install -y build-essential cmake libx11-dev zlib1g-dev python3 libsdl2-2.0-0 libgtk-3-0
git clone https://github.com/HodgkinsStudios/CipherGBA.git
cd CipherGBA
./build.sh
./run.sh
```

The clone requires repository access. Use `CIPHERGBA_NATIVE_TUNING=OFF ./build.sh` for a portable build or configure CMake with `-DPIXELGBA_BUILD_GUI=OFF` for a core-only build. See [platform support](docs/PLATFORMS.md), [development](docs/DEVELOPMENT.md) and [performance](docs/PERFORMANCE.md) for technical details.

</details>

## Emulator features

| Hardware emulation | Desktop and tools |
| :--- | :--- |
| ARM7TDMI CPU, timers, DMA, interrupts and bus timing | Configurable keyboard and gamepad bindings, controller detection and reconnection |
| GBA PPU, background layers and sprites | Windowed, aspect-preserving fullscreen and stretched fullscreen modes |
| Four PSG sound channels and two direct sound channels | Mute and individual audio-channel controls |
| SRAM, Flash and EEPROM battery-backed cartridge saves | Five save-state slots, screenshots and AVI recording |
| GBA cartridge images and supported ZIP archives | TAS input recording and playback |
| Integrated BIOS HLE and optional original BIOS | Supported RAW, CodeBreaker, GameShark and Action Replay cheats |

The six-menu interface groups File, Emulation, View, Settings, Tools and Help, with system/light/dark appearance, centralized preferences and keyboard menu navigation. Controller configuration pauses gameplay. Recording options are locked during active capture.

[Frontend guide](docs/FRONTEND.md) · [Cheat code reference](docs/CHEATS.md) · [UI redesign verification](docs/CP002_REPORT.md)

## v0.4.0 highlights

- Redesigned desktop interface following CipherNES, with persistent appearance, a branded idle screen, seven preference categories, compact layout and per-binding unassignment.
- Five save-state slots, improved recording controls and configurable recording output directory.
- Per-user runtime data under `~/.local/share/HodgkinsStudios/CipherGBA/`, with safe legacy data import.
- Three display modes with Escape cycling and individual GBA audio-channel toggles.
- Linux x86-64 distribution, with Windows, macOS, Flatpak and AppImage packaging retired from the active source.
- Portable Release builds with LTO, automated regression checks and SHA-256 package verification.
- Existing hardware emulation core preserved; no game-specific timing hacks or test-score adjustments.

[Full changelog](CHANGELOG.md) · [Release notes](RELEASE_NOTES.md) · [Local release validation](docs/RELEASE_0.4_VALIDATION.md)

## Hardware accuracy

### Recorded numerical suite — 6,994 / 6,998

| BIOS mode | Passed | Reported failures | Score |
| :--- | ---: | ---: | ---: |
| Integrated HLE BIOS | 6,994 | 4 | 99.9428% |
| Original GBA BIOS | 6,994 | 4 | 99.9428% |

The supplied GBA suite contains 13 numerically scored categories and an additional visual-only Video category. The latter is not counted in the 6,998 numerical checks.

### Why the four remaining failures are suspected test-suite issues

**All four reported failures belong to the same HBlank timing group in Miscellaneous Edge Cases.** Every other scored check passed in the recorded run. The identical results with HLE and original BIOS also rule out a difference between those BIOS modes as the explanation for these particular mismatches.

| Check | CipherGBA observed | Supplied ROM expected |
| :--- | :--- | :--- |
| Hblank | `0x000004D3` | `0x000004D0` |
| Flip 1 | `0x00000080` | `0x00000087` |
| Flip 2 | `0x000003ED` | `0x000003EC` |
| Flip 3 | `0x000000E3` | `0x000000E5` |

There is substantial reason to suspect test fragility or incorrect expected values, rather than treating these as four independently established emulator defects:

| Upstream evidence | Reported behavior |
| :--- | :--- |
| [Suite issue #19](https://github.com/mgba-emu/suite/issues/19) | Multiple testers reported HBlank mismatches on physical GBA, GBA SP and Game Boy Player hardware; reports also describe results affected by earlier video tests. The maintainer revised expected values and acknowledged remaining fragility. |
| [Suite issue #24](https://github.com/mgba-emu/suite/issues/24) | Most HBlank timing tests reportedly failed on a physical Game Boy Player with a development cartridge. |
| [Suite issue #27](https://github.com/mgba-emu/suite/issues/27) | An additional upstream report specifically flags incorrect miscellaneous HBlank expected values. |

These reports make the four failures strong candidates for test-suite false positives, but do not independently validate CipherGBA's exact observed values. The supplied ROM's complete compiler and build provenance is not established. A shared CPU/bus timing discrepancy remains possible and a matched-ROM comparison on physical hardware is needed to settle the cause.

CipherGBA retains the unmodified **6,994/6,998 (99.9428%)** result, with no failures silently converted to passes. The raw score is not a claim of 100% hardware accuracy or universal game compatibility.

[Accuracy report and reproduction procedure](docs/ACCURACY.md) · [HBlank timing investigation](docs/HBLANK_PHASE_TRACE.md) · [Validation](docs/VALIDATION.md)

## Controls

| GBA input | Default keyboard |
| :--- | :--- |
| A / B | Z / X |
| Start / Select | Enter / Backspace |
| D-pad | Arrow keys |
| L / R | A / S |

| Desktop action | Default |
| :--- | :--- |
| Open ROM / keyboard menu navigation | Ctrl+O / Ctrl+F1 |
| Display mode cycle | Esc |
| Toggle fullscreen | F11 |
| Save / load / next state slot | F5 / F8 / F6 |
| Pause | F7 |
| Screenshot | F9 |
| Configure keyboard or gamepad | Settings → Controller configuration |

See the [frontend guide](docs/FRONTEND.md) for recording, TAS, input and display options.

### User data

All runtime-generated data defaults to `~/.local/share/HodgkinsStudios/CipherGBA/` (BIOS, battery saves, states, controller and appearance settings, cheats, TAS, screenshots and recordings). The application creates the directories automatically; `./CipherGBA --data-directory` prints the exact path. Existing `CipherGBA_Data` beside the executable is imported once, without deleting originals or overwriting newer files. Explicitly chosen recording folders remain supported. See [data layout and migration](docs/USER_DATA.md) before upgrading.

## Known limitations

- The four unresolved HBlank assertions require matched physical-hardware verification.
- The visual-only video category, broader hardware edge cases and full real-game playability require additional validation.
- A comprehensive per-title compatibility register has not yet been established; diagnostic suite scores are not game compatibility percentages.
- Physical controller acceptance, audio output and latency, graceful GUI shutdown, fullscreen behavior and sustained full-speed operation across target systems remain subject to further testing.
- The current desktop distribution targets Linux x86-64 with X11 or XWayland.

See [compatibility guidance](docs/COMPATIBILITY.md) and the [platform acceptance checklist](docs/PLATFORM_ACCEPTANCE.md). Back up game saves and states before upgrading.

## Documentation and developer resources

| Getting started | Technical reference |
| :--- | :--- |
| [Frontend and controls](docs/FRONTEND.md) | [Hardware accuracy](docs/ACCURACY.md) |
| [Platform support](docs/PLATFORMS.md) | [HBlank phase investigation](docs/HBLANK_PHASE_TRACE.md) |
| [Cheats](docs/CHEATS.md) | [Development and architecture](docs/DEVELOPMENT.md) |
| [Release notes and history](CHANGELOG.md) | [Performance](docs/PERFORMANCE.md) |
| [Compatibility guidance](docs/COMPATIBILITY.md) | [Validation](docs/VALIDATION.md) |
| [Publishing](PUBLISHING.md) | [Platform acceptance](docs/PLATFORM_ACCEPTANCE.md) |

Source is separated into `CipherGBA_Core/` (hardware emulation and core API), `CipherGBA_Frontend/` (native Linux desktop frontend), and `.github/scripts/` (diagnostic and regression tooling).

## Reporting issues

Include the CipherGBA version, Linux distribution, BIOS mode, ROM SHA-256, expected and observed behavior, and steps to reproduce. Search [existing issues](https://github.com/HodgkinsStudios/CipherGBA/issues) first. Do not attach copyrighted games or firmware.

## Acknowledgements

CipherGBA benefits from independent diagnostic suites and the wider GBA hardware research and preservation community.

| Project | Contribution |
| :--- | :--- |
| [mGBA test suite](https://github.com/mgba-emu/suite) | Independent GBA hardware diagnostics and upstream investigation of test expectations. |
| [mGBA](https://github.com/mgba-emu/mgba) — Jeffrey Pfau | Attributed cheat-device substitution tables; see the file-specific license below. |

Thanks to the developers and hardware testers who share reproducible results and help identify unreliable diagnostic assumptions.

## License

CipherGBA is developed by Jacob Hodgkins (HodgkinsStudios). A project-wide public license has not yet been selected. Attributed cheat-table data is distributed under file-specific MPL-2.0 terms; see [Third-party notices](THIRD_PARTY_NOTICES.md) and the [MPL-2.0 text](docs/licenses/MPL-2.0.txt).

Nintendo and Game Boy Advance are trademarks of their respective owners. CipherGBA is an independent project and is not affiliated with or endorsed by Nintendo. No commercial game ROMs or original GBA BIOS images are distributed.
