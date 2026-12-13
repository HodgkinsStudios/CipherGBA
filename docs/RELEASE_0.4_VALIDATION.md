# CipherGBA v0.4.0 — release candidate validation

December 12, 2026 (Toronto), CP003. Local GNU C++17 Linux x86-64 portable Release with LTO and native CPU tuning disabled. CP002 checksum verified before extraction. GitHub has not been modified.

| Check | Result |
|---|---|
| Clean portable Release LTO build, CLI version/help | PASS |
| Per-user path, isolated HOME and CLI no-write behaviour | PASS |
| Eight directories, legacy copy, non-overwrite, one-time import, skipped symlinks and blocked-root failure | PASS |
| Actual X11 synthetic SRAM write, slots 1/2, state load, PNG, AVI, TAS, RAW cheat, theme and input | PASS |
| Original BIOS import into isolated HOME | PASS |
| Extracted Linux package: version, dynamic libraries, checksum and runtime path regression | PASS |
| CPU phase and persistence regression (SRAM, Flash64/128, EEPROM512/8K, states, TAS, AVI, PPU boundaries) | PASS |
| Branding, binding formats V1–V7 and standalone AVI stream check | PASS |
| Core files SHA-256 versus CP002 | 23/23 identical |
| Full numerical suite, HLE BIOS | 6,994/6,998 |
| Full numerical suite, supplied original BIOS | 6,994/6,998 |

The four HBlank disagreements remain unresolved. The separate visual-only Video category is not scored. See [accuracy](ACCURACY.md) and [CP003 numerical evidence](verification/CP003/suite-summary.json). No BIOS, ROMs or user data are distributed. No new game compatibility percentage is claimed.

CP003 used a native X11/XTest supplemental integration test for all eight storage categories; the Python Xlib/Pillow desktop interaction helpers were updated to isolate HOME but were not rerun locally because Python Xlib was unavailable. Those broader UI checks passed in CP002 ([report](CP002_REPORT.md)). The Ubuntu 22.04 GitHub Actions workflow now includes the storage tests and existing UI checks; it has not run remotely. The local binary is not a compatibility certification for Ubuntu 22.04. Window-manager fullscreen, native GTK chooser, physical gamepad/hotplug, physical audio, high-DPI and extended game performance remain target-device acceptance tasks. The project-wide license remains owner-selected; see THIRD_PARTY_NOTICES.md for file-specific license obligations.

See [user data](USER_DATA.md) for migration and rollback. Existing files win, the original directory is retained, and automatic migration happens once per user data root. No format changes from CP002. Existing unassigned-pad V7 mappings still require manual rollback to V6 for older executables.

Local reproducibility (supply a private BIOS only if available):

```sh
python3 .github/scripts/data_paths_smoke.py bin/CipherGBA
c++ -std=c++17 .github/scripts/x11_keys_smoke.cpp -lX11 -l:libXtst.so.6 -o /tmp/cgba-xkeys
xvfb-run -a -s '-screen 0 1280x800x24' python3 .github/scripts/runtime_paths_smoke.py bin/CipherGBA /tmp/cgba-xkeys
```
