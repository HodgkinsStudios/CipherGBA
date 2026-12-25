# CipherGBA — Build and installation

[Documentation index](README.md) · [User guide](FRONTEND.md)

The supported desktop platform is Linux x86-64 with X11 or XWayland. SDL2 is used for host audio. No alternative platform packages are maintained.

## Install a release

Download the Linux archive and SHA-256 checksum from [GitHub Releases](https://github.com/HodgkinsStudios/CipherGBA/releases). Verify the archive against the supplied checksum, extract it and keep the executable and shared core library together.

```bash
sudo apt install libx11-6 libxext6 zlib1g libsdl2-2.0-0 libgtk-3-0t64
./CipherGBA
```

Ubuntu 22.04 uses libgtk-3-0 instead of libgtk-3-0t64.

## Build from source

```bash
sudo apt update
sudo apt install -y build-essential cmake libx11-dev zlib1g-dev python3 libsdl2-2.0-0 libgtk-3-0t64
git clone https://github.com/HodgkinsStudios/CipherGBA.git
cd CipherGBA
./build.sh
./run.sh
```

For a portable build, use `CIPHERGBA_NATIVE_TUNING=OFF ./build.sh`. For a core-only CMake build, configure with `-DPIXELGBA_BUILD_GUI=OFF`.

See [user data and migration](USER_DATA.md) for save locations and [development](DEVELOPMENT.md) for technical guidance.
