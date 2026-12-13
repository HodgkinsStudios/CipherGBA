#pragma once
#include <X11/Xlib.h>
#include <dlfcn.h>
#include <algorithm>
#include <cctype>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <string>
namespace desktop {
// Exact palette from the supplied CipherNES desktop style; X11 RGB pixels.
struct Theme { unsigned long surface,panel,field,border,text,secondary,disabled,accent,selected,hover,success,danger,warning; };
inline constexpr Theme light{0xf5f5f5,0xffffff,0xfafafa,0xd1d3d6,0x252525,0x555a60,0x73767a,0x356cad,0xdce8f5,0xe9edf2,0x227046,0xa52f2f,0x8b5c19};
inline constexpr Theme dark{0x202020,0x292929,0x232323,0x414141,0xeeeeee,0xb2b7bd,0x91969b,0x7ca9de,0x314458,0x343434,0x7ec69b,0xf07d7d,0xe0b96f};
inline bool systemDark(){
 for(auto name:{"GTK_THEME","QT_STYLE_OVERRIDE","COLOR_SCHEME"}){const char* v=std::getenv(name);if(v&&*v){std::string s(v);std::transform(s.begin(),s.end(),s.begin(),[](unsigned char c){return char(std::tolower(c));});return s.find("dark")!=std::string::npos;}}
 void* gio=dlopen("libgio-2.0.so.0",RTLD_LAZY|RTLD_LOCAL);if(!gio)return false;
 auto getDefault=reinterpret_cast<void*(*)()>(dlsym(gio,"g_settings_schema_source_get_default"));
 auto lookup=reinterpret_cast<void*(*)(void*,const char*,int)>(dlsym(gio,"g_settings_schema_source_lookup"));
 auto hasKey=reinterpret_cast<int(*)(void*,const char*)>(dlsym(gio,"g_settings_schema_has_key"));
 auto create=reinterpret_cast<void*(*)(void*,void*,const char*)>(dlsym(gio,"g_settings_new_full"));
 auto read=reinterpret_cast<char*(*)(void*,const char*)>(dlsym(gio,"g_settings_get_string"));
 auto releaseSchema=reinterpret_cast<void(*)(void*)>(dlsym(gio,"g_settings_schema_unref"));
 auto unref=reinterpret_cast<void(*)(void*)>(dlsym(gio,"g_object_unref"));
 auto freeValue=reinterpret_cast<void(*)(void*)>(dlsym(gio,"g_free"));
 bool result=false;
 if(getDefault&&lookup&&hasKey&&create&&read&&releaseSchema&&unref&&freeValue){
  if(void* source=getDefault())if(void* schema=lookup(source,"org.gnome.desktop.interface",1)){
   if(hasKey(schema,"color-scheme"))if(void* settings=create(schema,nullptr,nullptr)){
    if(char* value=read(settings,"color-scheme")){result=std::string(value)=="prefer-dark";freeValue(value);}unref(settings);
   }releaseSchema(schema);
  }
 }
 // GIO registers global types and backends; keep its library loaded for the
 // process rather than unloading it beneath those registrations.
 return result;
}
struct Settings {
 int appearance=0; bool status=true;
 const Theme& theme() const {static const bool system=systemDark();return appearance==2||(appearance==0&&system)?dark:light;}
 void load(const std::filesystem::path& p){std::ifstream f(p);std::string magic;int a=0,s=1;if(f>>magic>>a>>s && magic=="CGBA_DESKTOP_1" && a>=0&&a<=2&&(s==0||s==1)){appearance=a;status=s!=0;}}
 bool save(const std::filesystem::path& p) const {auto tmp=p;tmp+=".tmp";std::ofstream f(tmp);f<<"CGBA_DESKTOP_1\n"<<appearance<<' '<<status<<'\n';f.close();if(!f)return false;std::error_code ec;std::filesystem::rename(tmp,p,ec);return !ec;}
};
struct Rect {int x,y,w,h; bool contains(int px,int py)const{return px>=x&&py>=y&&px<x+w&&py<y+h;}};
// Optional Cairo, dynamically loaded just like the reference. No extra build dependency.
class Text {
 struct Extents{double xb,yb,w,h,xa,ya;};
 void* lib_=nullptr;void* surf_=nullptr;void* cr_=nullptr;bool tried_=false;
 void*(*make_)(Display*,Drawable,Visual*,int,int)=nullptr;void*(*create_)(void*)=nullptr;
 void(*destroy_)(void*)=nullptr;void(*sdestroy_)(void*)=nullptr;void(*flush_)(void*)=nullptr;void(*dirty_)(void*)=nullptr;
 void(*font_)(void*,const char*,int,int)=nullptr;void(*size_)(void*,double)=nullptr;void(*ext_)(void*,const char*,Extents*)=nullptr;
 void(*rgb_)(void*,double,double,double)=nullptr;void(*move_)(void*,double,double)=nullptr;void(*show_)(void*,const char*)=nullptr;int(*status_)(void*)=nullptr;
 bool load(){if(tried_)return lib_;tried_=true;if(std::getenv("CIPHERGBA_DISABLE_CAIRO"))return false;lib_=dlopen("libcairo.so.2",RTLD_LAZY|RTLD_LOCAL);if(!lib_)return false;
#define SYM(m,n) m=reinterpret_cast<decltype(m)>(dlsym(lib_,n));if(!m){dlclose(lib_);lib_=nullptr;return false;}
 SYM(make_,"cairo_xlib_surface_create");SYM(create_,"cairo_create");SYM(destroy_,"cairo_destroy");SYM(sdestroy_,"cairo_surface_destroy");SYM(flush_,"cairo_surface_flush");SYM(dirty_,"cairo_surface_mark_dirty");SYM(font_,"cairo_select_font_face");SYM(size_,"cairo_set_font_size");SYM(ext_,"cairo_text_extents");SYM(rgb_,"cairo_set_source_rgb");SYM(move_,"cairo_move_to");SYM(show_,"cairo_show_text");SYM(status_,"cairo_status");
#undef SYM
 return true;}
 void font(int s){font_(cr_,"sans-serif",0,s>=20?1:0);size_(cr_,s);}
public:
 void clear(){if(cr_)destroy_(cr_);if(surf_)sdestroy_(surf_);cr_=surf_=nullptr;}
 ~Text(){clear();if(lib_)dlclose(lib_);}
 void reset(Display* d,Drawable p,int w,int h){clear();if(load()){surf_=make_(d,p,DefaultVisual(d,DefaultScreen(d)),w,h);cr_=create_(surf_);if(status_(cr_))clear();}}
 int width(const std::string& s,int sz=14){if(!cr_)return -1;font(sz);Extents e{};ext_(cr_,s.c_str(),&e);if(status_(cr_)){clear();return -1;}return int(e.xa+0.99);}
 bool draw(int x,int y,const std::string& s,unsigned long c,int sz){if(!cr_)return false;dirty_(surf_);font(sz);rgb_(cr_,((c>>16)&255)/255.,((c>>8)&255)/255.,(c&255)/255.);move_(cr_,x,y);show_(cr_,s.c_str());flush_(surf_);if(status_(cr_)){clear();return false;}return true;}
};
}
