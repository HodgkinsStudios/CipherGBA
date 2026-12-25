# CipherGBA — User guide

[Documentation index](README.md) · [Build and installation](PLATFORMS.md)

The native X11/XWayland frontend provides six menus, System, Light and Dark themes, centralized preferences and keyboard or mouse navigation.

## Menus

| Menu | Actions |
|---|---|
| File | Open ROM (GBA or supported ZIP), import GBA BIOS, quit |
| Emulation | Pause/resume, reset, save/load state, five slots, 100/50/25% speed |
| View | Windowed, fullscreen, stretched fullscreen, show status bar, screenshot |
| Settings | Preferences, controller configuration, mute, six GBA sound channels |
| Tools | AVI recording and options, TAS capture/playback, cheat manager and master toggle |
| Help | Keyboard shortcuts, About |

## Preferences

Preferences categories: General, Video, Audio, Input, Emulation, Recording and Advanced. System appearance is sampled at launch; explicit light/dark and status visibility are saved atomically in `~/.local/share/HodgkinsStudios/CipherGBA/config/desktop.conf`. Other settings retain prior session semantics. Original firmware remains optional. Cairo smooth text is dynamically loaded when available; X11 fonts are the fallback (`CIPHERGBA_DISABLE_CAIRO=1` tests it). No required new build dependency. The minimum window size is 640 × 480.

## Controller configuration

Controller configuration pauses gameplay, uses a transactional edit copy, and supports ten GBA buttons, keyboard, joystick buttons and axes. Select a cell and click Unassign or press Delete; Save commits, Return discards. Default input settings retain V6 format, as do assigned-pad configurations. An explicitly unassigned gamepad binding uses V7 with index `-1`; older executables cannot read V7, so back up existing input.map before upgrading if rollback is required. Reset defaults and Save restores V6 compatibility. Existing V1–V6 parser and migration are retained. Physical joystick tests remain pending.

## Keyboard shortcuts and recording

Keyboard: Ctrl+O opens a ROM; Ctrl+F1 opens menu navigation (arrows/Enter/Escape); Esc cycles windowed, aspect-preserving fullscreen, stretched fullscreen when no panel or menu is open; F11 toggles fullscreen; F5 saves state; F6 cycles slot; F7 pauses; F8 loads state; F9 captures native-resolution PNG. The display retains 240×160 integer scaling or explicit stretched mode. Recording options are locked while capture is active. Existing AVI, TAS, cheat, save and BIOS formats are retained; defaults now use the [per-user data root](USER_DATA.md). The cheat list supports independent row selection and per-code checkbox toggling, scrolling, clipboard input and semicolon-linked codes.

See [release validation](RELEASE_0.4_VALIDATION.md) and [CP002 verification](CP002_REPORT.md) for test evidence and remaining physical-device and desktop acceptance requirements.
