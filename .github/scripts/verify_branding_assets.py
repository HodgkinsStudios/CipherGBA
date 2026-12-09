#!/usr/bin/env python3
"""ROM-free integration test for the one canonical cross-platform icon source."""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[2]
ICON=ROOT/'assets/branding/ciphergba_icon.png'


def check(condition,msg):
    if not condition:raise AssertionError(msg)


def main():
    sys.path.insert(0,str(ROOT/'packaging/linux'))
    from resize_png import load_rgb_or_rgba
    width,height,channels,_=load_rgb_or_rgba(ICON)
    check((width,height)==(1254,1254),'Canonical GBA icon size changed')
    check(channels==3,'Canonical input should be high-resolution RGB PNG')
    readme=(ROOT/'README.md').read_text(encoding='utf-8')
    check('assets/branding/ciphergba_icon.png' in readme,'README does not use canonical artwork')
    x11=(ROOT/'CipherGBA_Frontend/src/AppX11.cpp').read_text(encoding='utf-8')
    for section in ('File','Input','Configure','System','Record','Audio','TAS','Cheats','Help'):
        check('{"'+section+'"' in x11, 'Menu missing: '+section)
    check('kAboutArtwork' in x11,'About artwork missing')
    check('fastForward_' not in x11,'Fast-forward must remain absent')
    for old in ('ciphergba_logo.png','ciphergba_readme_banner.png'):
        check(not (ROOT/'assets/branding'/old).exists(),'Old branding asset retained: '+old)
        check(old not in readme,'README references retired branding: '+old)
    with tempfile.TemporaryDirectory(prefix='ciphergba-icon-') as tmp:
        out=Path(tmp)
        generated=ROOT/'packaging/branding/generate_embedded_artwork.py'
        hdr=out/'BrandArtwork.hpp'
        subprocess.run([sys.executable,str(generated),str(ICON),str(hdr)],check=True)
        code=hdr.read_text(encoding='utf-8')
        for label in ('kAboutArtwork','kIcon64','kIcon32'):
            check(label in code,'Generated header missing '+label)
        check('kAboutBanner' not in code,'Old banner embedded')
        bmp=out/'desktop.png'
        subprocess.run([sys.executable,str(ROOT/'packaging/linux/resize_png.py'),str(ICON),str(bmp)],check=True)
        x,y,_,_=load_rgb_or_rgba(bmp)
        check((x,y)==(256,256),'Linux icon must be exactly 256x256')
    print('PASS: one canonical CipherGBA art source, README, Linux 256px, embedded About/WM icons')


if __name__=='__main__':
    main()
