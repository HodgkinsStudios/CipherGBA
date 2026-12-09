# 0.4.0 release-candidate verification

Local environment: Debian 13 x86_64, GNU C++17, portable Release with LTO, native tuning disabled. No GitHub changes made.

| Check | Result |
| --- | --- |
| Release build and CLI version/help | PASS |
| CPU Thumb LDRH, HBlank polling and Timer0 latch | PASS |
| Battery protocols, state, TAS, AVI and PPU boundaries | PASS |
| Branding checks | PASS |
| ffprobe: 10 raw video frames, stereo PCM 32768 Hz | PASS |
| Package checksum, extracted executable version, shared-library resolution | PASS |
| Core file comparison with preceding frontend source (23 files) | Identical |

The existing accuracy baseline was not rerun. Real desktop interaction, physical gamepads, audio output and full compatibility testing are still pending. The local build is not an Ubuntu 22.04 compatibility certification; the GitHub workflow is configured for that environment but has not run. The virtual-display process did not exit on SIGTERM during the first timeout-based test, so the GUI smoke script checks window existence and forcibly cleans up its test process; graceful GUI shutdown is not established.

Virtual X11 window existence with synthetic ROM argument: PASS (not a gameplay or rendering assertion).
