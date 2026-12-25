# CipherGBA 0.4.0

Linux release featuring an updated desktop interface and centralized per-user data storage. The GBA emulation core remains unchanged.

- Six menus, system/light/dark appearance, centralized preferences, keyboard navigation, redesigned controller and cheat panels, and branded startup screen.
- Retains five save-state slots, three display modes, individual audio channels, screenshots, AVI recording and TAS playback.
- All default runtime data is under `~/.local/share/HodgkinsStudios/CipherGBA/`. Existing executable-relative data is imported non-destructively once; see the [user data guide](docs/USER_DATA.md) for migration and rollback.
- Linux x86-64 package; Windows, macOS, Flatpak and AppImage builds are no longer maintained.

## Installation

Extract the Linux tarball, keep the executable and shared core library together, and launch `./CipherGBA`. On Ubuntu install runtime dependencies with `sudo apt install libx11-6 libxext6 zlib1g libsdl2-2.0-0 libgtk-3-0t64` (use `libgtk-3-0` on Ubuntu 22.04). Cairo is optional. Use `./CipherGBA --data-directory` to locate user data.

Both BIOS modes reproduced 6,994/6,998 numerical checks during release validation; four HBlank tests remain unresolved, with upstream reports of fragile expectations. This is not a game compatibility percentage or full physical-device acceptance. ROMs and BIOS images are not included.
