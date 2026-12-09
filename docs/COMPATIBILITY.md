# Compatibility and real-game testing

Game Boy Advance software uses a wide range of CPU/PPU/APU behaviors, cartridge save types and peripheral features. **No comprehensive per-title compatibility certification is currently included in the repository.** A successful ROM load or a short headless boot does not establish full playability.

Launch an owned ROM with `./bin/CipherGBA --rom /path/to/game.gba` and optionally `--bios /path/to/gba_bios.bin`. Record title-screen, gameplay, audio, input and save behavior separately.

Private cartridges, user saves and firmware should never be committed to this repository or packaged in releases. See [Accuracy](ACCURACY.md) for the separate numerical hardware test suite and [Platform validation](PLATFORM_ACCEPTANCE.md) for manual acceptance.
