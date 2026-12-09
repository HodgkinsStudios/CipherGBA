# CipherGBA 0.4.0

Linux-only desktop release featuring a redesigned CipherSMS-inspired interface. The existing GBA emulation core is unchanged.

- Nine-menu desktop layout, five save-state slots, individual audio-channel controls and recording options.
- Three display modes with ESC cycling; recording controls respect active capture state.
- Linux x86_64 package; Windows, macOS, Flatpak and AppImage builds are no longer maintained in this version.

## Installation

Extract the Linux tarball, keep the executable and shared core library together, and launch `./CipherGBA`. On Ubuntu install the runtime dependencies with `sudo apt install libx11-6 libxext6 zlib1g libsdl2-2.0-0 libgtk-3-0`.

The historical accuracy baseline is 6,994/6,998 scored checks in each BIOS mode; four HBlank checks remain unresolved. This release does not claim a new complete accuracy run or full real-device acceptance. ROMs and BIOS images are not included.
