# CP002 — CipherNES-style desktop implementation and validation

2026-12-12 EST. Continued from the checksum-verified CP001 archive; original source v0.4.0 remains the version. No GitHub operations. This is a combined implementation checkpoint instead of the originally proposed separate CP002–CP007 milestones; CP001 remains the rollback point.

## Implemented
- Exact reference theme RGB tokens and optional system GIO detection; optional dynamically loaded Cairo text with Xlib fallback, no mandatory new library dependency.
- Six menus with original actions preserved, enabled/check/radio state, keyboard menu navigation, Ctrl+O, contextual help; seven-category preferences and atomic appearance configuration; compact 640×480 layout.
- Branded idle, status bar visibility, redesigned controller, cheat editor, About, keyboard shortcut guide; retained X11 render/pacing, raw 240×160 game output, fullscreen state and capture pipeline.
- Transactional remap, per-cell unassign, V1–V6 loading and V7 only for unassigned pad mappings; V7 cannot be read by older builds. Other data paths and formats unchanged. Cheat selection and enable checkbox now independent.
- Updated README, frontend/cheat/accuracy documentation, screenshots, Code::Blocks source list and local CI regression definitions. No release version change.

## Evidence
| Test | Result |
|---|---|
| CP001 SHA-256 | PASS |
| Core SHA-256, all 23 files | IDENTICAL |
| Portable Release non-LTO and LTO | PASS |
| CPU phase and persistence smoke | PASS |
| suite.gba HLE | 6994/6998 (4 existing unresolved failures) |
| suite.gba original BIOS | 6994/6998 (same failures) |
| Xvfb desktop, 960×640 and 640×480 | PASS: theme selection, menu navigation, controller V7 save, panels, graceful close |
| Cairo-disabled desktop | PASS |
| Synthetic-ROM gameplay UI | PASS: state slots 1/2, save/load commands, screenshots, AVI, TAS, raw cheat add, internal display-mode cycling |
| Actual GUI AVI | ffprobe 240×160 MJPEG and 32768 Hz stereo PCM, 52 video frames in first run |
| Standalone AVI test | PASS: 10 rawvideo frames, 32768 Hz stereo PCM |
| Binding smoke | PASS: legacy headers, V6 roundtrip, V7 unassignment, invalid index rejection, default restore |
| Branding and package checksum | PASS |

Logs and summary in `docs/verification/CP002`. Test helper scripts under `.github/scripts/`. Screenshots use synthetic ROM or idle UI only. No commercial ROM, BIOS or user saves are included. The numerical suite is not a game compatibility percentage. Four unresolved HBlank failures are not reclassified.

## Remaining acceptance and decisions
Xvfb is not a full desktop window manager. Internal mode cycling was exercised, not compositor-driven fullscreen geometry. Physical gamepad capture/hotplug, speaker/audio latency, native GTK chooser interactions, real desktop scaling/high DPI, real-game visual/performance sweep, and complete old/new save and TAS cross-version roundtrip need target hardware testing. No performance-equivalence guarantee from a synthetic boot loop; unchanged core/presentation path and diagnostic smoke are evidence only. Theme is sampled at launch; no live system-theme watch. Optional Cairo uses direct Xlib surface text rather than the reference SDL texture cache. Existing GBA commands remain, but no NES-specific tools were added. Core hashes and tests are independent of source archive hash. No GitHub changes.
