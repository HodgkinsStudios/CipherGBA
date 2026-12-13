# Changelog

## v0.4.0 — release candidate (not published)

- Replaced the previous nine-menu desktop with the CipherNES-inspired six-menu X11 frontend, system/light/dark themes, centralized preferences and branded startup screen.
- Restyled controller, cheat, About and shortcut panels; added keyboard menu navigation, Ctrl+O, persistent appearance and per-binding unassignment.
- Preserved five save-state slots, three display modes, channel controls, AVI, TAS, screenshots, cheats and existing file formats (V7 input map only when a gamepad binding is unassigned).
- Consolidated all default runtime storage under `~/.local/share/HodgkinsStudios/CipherGBA/`, with non-destructive legacy import and `--data-directory` discovery.
- Linux-only packaging, automated regressions and updated documentation. The independent GBA core is unchanged; CP003 reproduced 6,994/6,998 in both BIOS modes. Four HBlank cases remain unresolved.

## [v0.3.0](https://github.com/HodgkinsStudios/CipherGBA/releases/tag/v0.3.0) — 2026-11-16

**Classic desktop interface unified across desktop targets**

- Restored the native Linux X11 desktop presentation and its seven top-level menus: File, Input, Configure, System, TAS, Cheats, Help.
- Provided a matching SDL2 interface for Windows, macOS (Intel and Apple Silicon), and portable Linux.
- Reestablished compact menu and status bars, a dark no-ROM viewport, and in-window controller, cheat, and About screens.
- Added SDL2 gamepad button/axis remapping, retaining compatibility with older input-map files.
- Left the GBA emulation core unchanged. Fast-forward and rewind controls remained absent.
- Updated multiplatform packages, release checks, documentation, and branding placement.
- Cross-platform CI and release-asset verification passed; real-device acceptance on every platform was not claimed.

## [v0.2.0](https://github.com/HodgkinsStudios/CipherGBA/releases/tag/v0.2.0) — 2026-11-16

**Desktop interface expansion**

- Introduced a CP93-inspired Library / Settings / System / TAS / Cheats / Info interface and ROM-library dashboard across X11 and SDL2.
- Added dedicated input remapping, cheat-management views, and expanded desktop tools.
- Preserved the existing GBA core and maintained normal/reduced-speed playback without fast-forward or rewind controls.
- Updated platform release packages and CI checks.
- This interface was superseded by the classic desktop layout in v0.3.0.

## [v0.1.0](https://github.com/HodgkinsStudios/CipherGBA/releases/tag/v0.1.0) — 2026-11-16

**Initial public cross-platform release**

- Published the C++17 Game Boy Advance emulator with its separately buildable core.
- Added the native Linux X11 frontend and SDL2 builds for Windows, macOS, and Linux.
- Included integrated BIOS HLE and optional original BIOS loading, GBA ROM/ZIP loading, saves and save states, screenshots, TAS, AVI recording, and supported cheat codes.
- Established unified application-logo branding and cross-platform CI artifact packaging.
- Documented the original **6,994/6,998** scored test-suite baseline in each BIOS mode and four unresolved HBlank cases.

Historical implementation details remain in [Local verification record](docs/VALIDATION.md).
