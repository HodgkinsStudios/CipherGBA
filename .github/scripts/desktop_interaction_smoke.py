import os,sys,time,subprocess,shutil
from pathlib import Path
from Xlib import X, XK, display, protocol
from Xlib.ext import xtest
from PIL import Image
# Usage: xvfb-run -a python3 SCRIPT /path/to/CipherGBA /path/to/fresh-output-directory
base=Path(sys.argv[2]).resolve(); base.mkdir(parents=True,exist_ok=True); binary=Path(sys.argv[1]).resolve(); out=base/('fallback' if os.getenv('CIPHERGBA_DISABLE_CAIRO') else 'desktop');out.mkdir(exist_ok=False)
shutil.copy2(binary,out/'CipherGBA'); d=display.Display(); root=d.screen().root
home=out/'home';home.mkdir();data=home/'.local/share/HodgkinsStudios/CipherGBA'
p=subprocess.Popen([str(out/'CipherGBA')],env={**os.environ,'HOME':str(home),'SDL_AUDIODRIVER':'dummy','GTK_THEME':'Adwaita'},stderr=open(out/'stderr.log','w'))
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
 shot('idle-light');prefs();shot('preferences-light')
 click(250,219);shot('preferences-dark')
 conf=data/'config/desktop.conf';assert conf.read_text().split()[-2:]==['2','1'],conf.read_text()
 click(60,180);shot('audio-dark');click(60,212);click(250,155);shot('controller-dark')
 click(650,133);click(310,581);click(65,581)
 mapping=data/'config/input.map';assert mapping.exists(), 'not saved';assert 'CipherGBA_INPUT_V7' in mapping.read_text(),mapping.read_text();assert 'A 122 B -1 1' in mapping.read_text()
 shot('preferences-return');key('Escape');w.configure(width=640,height=480);d.sync();wait();prefs();shot('small-general');click(60,180);shot('small-audio');click(60,212);click(250,155);shot('small-controller');key('Escape');key('Escape')
 key('F1',True);key('Left');key('Return');shot('small-shortcuts');key('Escape');key('F1',True);key('Left');key('Down');key('Return');shot('small-about');key('Escape')
 key('F1',True);key('Left');key('Left');key('Down');key('Down');key('Return');shot('small-cheat-menu');key('Return');shot('small-cheats');key('Escape')
 w.send_event(protocol.event.ClientMessage(window=w,client_type=d.intern_atom('WM_PROTOCOLS'),data=(32,[d.intern_atom('WM_DELETE_WINDOW'),0,0,0,0])));d.sync();assert p.wait(timeout=5)==0
 assert not (out/'CipherGBA_Data').exists()
 print('PASS: UI navigation, theme persistence, controller V7 unassignment, 640x480 panels, graceful close')
finally:
 if p.poll() is None:p.kill();p.wait()
