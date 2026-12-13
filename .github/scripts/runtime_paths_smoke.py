#!/usr/bin/env python3
# Usage: xvfb-run -a -s '-screen 0 1280x800x24' python3 runtime_paths_smoke.py BINARY X11_KEYS_HELPER [PRIVATE_BIOS]
# X11_KEYS_HELPER is compiled from x11_keys_smoke.cpp with -lX11 -l:libXtst.so.6.
import os,sys,subprocess,tempfile,struct,time
from pathlib import Path
binary=Path(sys.argv[1]).resolve()
helper=str(Path(sys.argv[2]).resolve())
bios=Path(sys.argv[3]).resolve() if len(sys.argv)>3 else None
with tempfile.TemporaryDirectory() as t:
 base=Path(t);home=base/'home';home.mkdir();cwd=base/'cwd';cwd.mkdir();rom=base/'sram.gba';b=bytearray(16384)
 struct.pack_into('<5I',b,0,0xe59f0008,0xe3a0105a,0xe5c01000,0xeafffffe,0x0e000000)
 b[0xa0:0xac]=b'PATHS TEST  ';b[0xac:0xb0]=b'PT03';b[0xb2]=0x96;b[0xbd]=(-sum(b[0xa0:0xbd])-0x19)&255;b[0x1e0:0x1e6]=b'SRAM_V';rom.write_bytes(b)
 data=home/'.local/share/HodgkinsStudios/CipherGBA';env={**os.environ,'HOME':str(home),'SDL_AUDIODRIVER':'dummy','GTK_THEME':'Adwaita'}
 def launch(*args):return subprocess.Popen([str(binary),*map(str,args)],env=env,cwd=cwd,stderr=subprocess.PIPE)
 def keys(*args):subprocess.run([helper,*args],check=True,timeout=20)
 p=launch('--rom',rom)
 try:
  keys('F5','F9','F8','F6','F5')
  keys('Ctrl+F1','Left','Left','Return','Return');time.sleep(.5)
  keys('Ctrl+F1','Left','Left','Return','Return');time.sleep(.3)
  keys('Ctrl+F1','Left','Left','Down','Return','Return');time.sleep(.4)
  keys('Ctrl+F1','Left','Left','Down','Return','Down','Return')
  keys('Ctrl+F1','Left','Left','Down','Down','Return','Return','click:60,581',*['Shift+semicolon' if ch==':' else ch.lower() for ch in 'RAW:02000000:01:8'],'Return','Escape')
  keys('Ctrl+F1','Right','Right','Right','Return','click:250,219','click:60,212','click:250,155','click:650,133','click:310,581','click:65,581','Escape','close')
  assert p.wait(timeout=10)==0,p.stderr.read()
 finally:
  if p.poll() is None:p.kill();p.wait()
 for folder,pattern in [('saves','*.sav'),('states','*.cgs'),('screenshots','*.png'),('recordings','*.avi'),('tas','*.cgtas'),('cheats','*.txt'),('config','desktop.conf'),('config','input.map')]:
  files=list((data/folder).glob(pattern));print(folder,[x.name for x in files],flush=True);assert files,(folder,pattern)
 assert list((data/'saves').glob('*.sav'))[0].read_bytes()[0]==0x5a
 assert len(list((data/'states').glob('*.cgs')))==2
 assert not list(cwd.iterdir());assert not (binary.parent/'CipherGBA_Data').exists()
 # Optionally verify BIOS import using a locally supplied firmware; never distribute it.
 if bios:
  p=launch('--bios',bios)
  try:keys('close');assert p.wait(timeout=10)==0,p.stderr.read()
  finally:
   if p.poll() is None:p.kill();p.wait()
  assert (data/'bios/gba_bios.bin').read_bytes()==bios.read_bytes()
  print('PASS: BIOS import in requested root')
 print('PASS: actual battery save, two states, PNG, AVI, TAS, cheat, theme and input in requested root; no install/CWD files')
