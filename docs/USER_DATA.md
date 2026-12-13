# Per-user runtime data (v0.4.0)

The Linux application uses the absolute home directory plus `.local/share/HodgkinsStudios/CipherGBA`. If HOME is missing or relative, the account home is used. This is intentionally the fixed HodgkinsStudios layout rather than an XDG_DATA_HOME override. `CipherGBA --data-directory` prints the path without creating anything. Startup creates all eight subdirectories, even before a ROM is loaded. An inaccessible root causes startup to fail with a diagnostic instead of falling back to the installation or working directory.

| Subdirectory | Contents |
|---|---|
| `bios` | Imported optional `gba_bios.bin` |
| `saves` | Battery saves and core-generated backups/temporary files |
| `states` | Five save-state slots per game |
| `config` | Input mappings, appearance/status preferences, migration marker |
| `cheats` | Per-game cheat lists |
| `tas` | TAS input recordings |
| `screenshots` | Native-resolution PNG captures |
| `recordings` | AVI captures (default) |

A deliberately chosen custom recording output directory remains supported for the session. ROMs are opened from their existing locations, not copied. Build outputs and release archives remain in the build/project tree; they are not emulator user data.

## Upgrading

Back up the original `CipherGBA_Data` folder first. If it is next to the executable when the new application first encounters it, the application copies regular files from its eight known subdirectories, leaving all original files untouched. Existing destination files win; conflicts are logged to stderr. Legacy symlinks are skipped. The `config/legacy-import-v1.done` marker prevents repeat imports (and prevents deleted files from being resurrected). If a migration fails before completion, startup reports the error and retrying preserves any already imported files. Migration is once per user data root, not per installation. If the old folder is next to a different executable or an import has already happened, manually copy the desired files into the matching subdirectories, checking conflicts first. Never delete the old folder until you have verified your data. Older releases still look beside their executable; copy data back manually for rollback. V7 controller maps containing unassigned gamepad controls cannot be opened by older versions.
