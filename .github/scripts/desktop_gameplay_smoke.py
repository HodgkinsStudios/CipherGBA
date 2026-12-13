import os,sys,time,subprocess,shutil
from pathlib import Path
from Xlib import X, XK, display, protocol
from Xlib.ext import xtest
from PIL import Image
# Usage: xvfb-run -a python3 SCRIPT /path/to/CipherGBA /path/to/fresh-output-directory
base=Path(sys.argv[2]).resolve(); base.mkdir(parents=True,exist_ok=True); binary=Path(sys.argv[1]).resolve(); out=base/'gameplay';out.mkdir(exist_ok=False)
subprocess.run([sys.executable,str(Path(__file__).with_name('create_smoke_rom.py')),str(base/'smoke.gba')],check=True); shutil.copy2(binary,out/'CipherGBA'); d=display.Display(); root=d.screen().root
home=out/'home';home.mkdir();data=home/'.local/share/HodgkinsStudios/CipherGBA'
p=subprocess.Popen([str(out/'CipherGBA'),'--rom',str(base/'smoke.gba')],env={**os.environ,'HOME':str(home),'SDL_AUDIODRIVER':'dummy','GTK_THEME':'Adwaita'},stderr=open(out/'stderr.log','w'))
def wait():time.sleep(.12);d.sync();assert p.poll() is None, 'process died'
def getwin():
 for _ in range(40):
  for w in root.query_tree().children:
   if w.get_wm_name()=='CipherGBA':return w
  time.sleep(.1)
 raise RuntimeError('no window')
try:
 w=getwin();w.set_input_focus(X.RevertToParent,X.CurrentTime);d.sync();wait()
 def shot(name):
  g=w.get_geometry();im=w.get_image(0,0,g.width,g.height,X.ZPixmap,0xffffffff);Image.frombytes('RGB',(g.width,g.height),im.data,'raw','BGRX').save(out/(name+'.png'));print(name,g.width,g.height,flush=True)
 def key(s,ctrl=False):
  c=d.keysym_to_keycode(XK.string_to_keysym(s)); cc=d.keysym_to_keycode(XK.string_to_keysym('Control_L'))
  if ctrl:xtest.fake_input(d,X.KeyPress,cc)
  xtest.fake_input(d,X.KeyPress,c);xtest.fake_input(d,X.KeyRelease,c)
  if ctrl:xtest.fake_input(d,X.KeyRelease,cc)
  d.sync();wait()
 def click(x,y):
  w.send_event(protocol.event.ButtonPress(time=X.CurrentTime,root=root,window=w,child=X.NONE,root_x=x,root_y=y,event_x=x,event_y=y,state=0,detail=1,same_screen=1),event_mask=X.ButtonPressMask);d.sync();wait()
 def prefs():
  key('F1',True)
  for i in range(3):key('Right')
  key('Return')
 shot('game');key('F5');key('F9');key('F8');key('F7');shot('paused');key('F7');key('F6');key('F5')
 assert len(list((data/'states').glob('*.cgs')))==2;assert list((data/'screenshots').glob('*.png'))
 def tools(branch,action=0):
  key('F1',True);key('Left');key('Left')
  for _ in range(branch):key('Down')
  key('Return')
  for _ in range(action):key('Down')
  key('Return')
 tools(0);time.sleep(.4);tools(0,0);time.sleep(.4) # first enabled row is Stop while active
 assert list((data/'recordings').glob('*.avi')),list((data/'recordings').iterdir())
 tools(1);time.sleep(.4);tools(1,1);assert list((data/'tas').glob('*.cgtas'))
 tools(1,1);time.sleep(.2) # when idle second enabled row is playback
 tools(2);shot('cheats');click(60,581)
 for ch in 'RAW:02000000:01:8':
  if ch==':':
   c=d.keysym_to_keycode(XK.string_to_keysym('semicolon'));shift=d.keysym_to_keycode(XK.string_to_keysym('Shift_L'));xtest.fake_input(d,X.KeyPress,shift);xtest.fake_input(d,X.KeyPress,c);xtest.fake_input(d,X.KeyRelease,c);xtest.fake_input(d,X.KeyRelease,shift);d.sync();wait()
  else:key(ch.lower())
 key('Return');shot('cheat-added');assert list((data/'cheats').glob('*.txt'));print(list((data/'cheats').glob('*.txt'))[0].read_text());key('Escape')
 key('Escape');shot('fullscreen-aspect');key('Escape');shot('fullscreen-stretched');key('Escape');shot('windowed')
 w.send_event(protocol.event.ClientMessage(window=w,client_type=d.intern_atom('WM_PROTOCOLS'),data=(32,[d.intern_atom('WM_DELETE_WINDOW'),0,0,0,0])));d.sync();assert p.wait(timeout=5)==0
 assert not (out/'CipherGBA_Data').exists()
 print('PASS: ROM, save/load state, screenshot, AVI, TAS, cheat entry, mode cycling and close')
finally:
 if p.poll() is None:p.kill();p.wait()
