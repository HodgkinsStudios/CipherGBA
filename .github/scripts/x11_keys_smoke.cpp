#include <X11/Xlib.h>
#include <X11/keysym.h>
#include <cstdio>
#include <cstring>
#include <unistd.h>
extern "C" int XTestFakeKeyEvent(Display*, unsigned int, int, unsigned long);
extern "C" int XTestFakeButtonEvent(Display*, unsigned int, int, unsigned long);
int main(int argc,char**argv){
 Display* d=XOpenDisplay(nullptr);if(!d)return 1;Window root=DefaultRootWindow(d),rr,pp,*children=nullptr,w=0;unsigned n=0;
 for(int retry=0;retry<40&&!w;++retry){XQueryTree(d,root,&rr,&pp,&children,&n);for(unsigned i=0;i<n;i++){char* name=nullptr;if(XFetchName(d,children[i],&name)&&name){if(!strcmp(name,"CipherGBA"))w=children[i];XFree(name);}}if(children)XFree(children);if(!w)usleep(100000);}
 if(!w)return 2;XSetInputFocus(d,w,RevertToParent,CurrentTime);XSync(d,False);
 for(int i=1;i<argc;i++){
  if(!strcmp(argv[i],"close")){XEvent e{};e.xclient.type=ClientMessage;e.xclient.window=w;e.xclient.message_type=XInternAtom(d,"WM_PROTOCOLS",False);e.xclient.format=32;e.xclient.data.l[0]=XInternAtom(d,"WM_DELETE_WINDOW",False);XSendEvent(d,w,False,NoEventMask,&e);}
  else if(!strncmp(argv[i],"click:",6)){int x,y;if(sscanf(argv[i]+6,"%d,%d",&x,&y)!=2)return 3;XEvent e{};e.xbutton.type=ButtonPress;e.xbutton.window=w;e.xbutton.root=root;e.xbutton.button=1;e.xbutton.x=x;e.xbutton.y=y;e.xbutton.same_screen=True;XSendEvent(d,w,False,ButtonPressMask,&e);}
  else{const char* key=argv[i];bool ctrl=!strncmp(key,"Ctrl+",5),shift=!strncmp(key,"Shift+",6);if(ctrl)key+=5;if(shift)key+=6;auto k=XKeysymToKeycode(d,XStringToKeysym(key));auto c=XKeysymToKeycode(d,ctrl?XK_Control_L:XK_Shift_L);if(!k)return 4;if(ctrl||shift)XTestFakeKeyEvent(d,c,True,0);XTestFakeKeyEvent(d,k,True,0);XTestFakeKeyEvent(d,k,False,0);if(ctrl||shift)XTestFakeKeyEvent(d,c,False,0);}
  XSync(d,False);usleep(150000);
 }XCloseDisplay(d);
}
