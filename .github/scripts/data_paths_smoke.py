#!/usr/bin/env python3
"""Verify real startup data layout and non-destructive legacy import in isolated homes."""
import os, pathlib, shutil, subprocess, sys, tempfile
binary = pathlib.Path(sys.argv[1]).resolve()
categories = ('bios','saves','config','states','tas','cheats','screenshots','recordings')
with tempfile.TemporaryDirectory(prefix='cgba-paths-') as tmp:
    base = pathlib.Path(tmp)
    install = base/'install with spaces'; install.mkdir()
    exe = install/'CipherGBA'; shutil.copy2(binary, exe)
    for lib in binary.parent.glob('libCipherGBA_Core.so*'):
        shutil.copy2(lib, install/lib.name)
    home = base/'home with spaces'; home.mkdir()
    cwd = base/'working'; cwd.mkdir()
    data = home/'.local/share/HodgkinsStudios/CipherGBA'
    env = {**os.environ, 'HOME': str(home), 'DISPLAY': '', 'SDL_AUDIODRIVER':'dummy', 'XDG_DATA_HOME': str(base/'ignored-xdg')}
    def run(*args):
        return subprocess.run([str(exe),*args],env=env,cwd=cwd,text=True,capture_output=True)
    assert run('--data-directory').stdout.strip() == str(data)
    assert run('--version').returncode == 0 and not data.exists()
    assert run('--help').returncode == 0 and not data.exists()
    # Deliberately no X display: initialization must finish before the display error.
    result = run(); assert result.returncode == 1 and 'X11/XWayland required' in result.stderr, result.stderr
    assert all((data/c).is_dir() for c in categories)
    assert not (install/'CipherGBA_Data').exists() and not list(cwd.iterdir()) and not (base/'ignored-xdg').exists()
    legacy = install/'CipherGBA_Data'
    for c in categories:
        (legacy/c/'nested').mkdir(parents=True)
        (legacy/c/'nested'/'sample').write_bytes(c.encode())
    (data/'states'/'nested').mkdir(); (data/'states'/'nested'/'sample').write_bytes(b'newer state')
    (legacy/'saves'/'symlink').symlink_to(legacy/'saves'/'nested'/'sample')
    result = run(); assert 'legacy data imported' in result.stderr, result.stderr
    for c in categories:
        assert (data/c/'nested'/'sample').read_bytes() == (b'newer state' if c=='states' else c.encode())
        assert (legacy/c/'nested'/'sample').read_bytes() == c.encode()
    assert not (data/'saves'/'symlink').exists()
    assert (data/'config'/'legacy-import-v1.done').is_file()
    (data/'saves'/'nested'/'sample').unlink(); result=run()
    assert not (data/'saves'/'nested'/'sample').exists() and 'legacy data imported' not in result.stderr
    # A non-directory at the intended root must fail closed, not use the install/CWD.
    bad = base/'bad-home'; bad.mkdir(); (bad/'.local').write_text('blocked'); env['HOME']=str(bad)
    result=run(); assert result.returncode==1 and 'X11/XWayland required' not in result.stderr, result.stderr
    assert not list(cwd.iterdir())
print('PASS: exact HOME root, no CLI writes, eight directories, legacy copy, conflicts, symlink skip, one-time import and blocked-root failure')
