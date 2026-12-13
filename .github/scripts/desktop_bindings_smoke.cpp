// Exercise backwards-compatible bindings plus V7 pad unassignment.
#include "pixelgba/Bindings.hpp"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
using namespace pixelgba;
int main(int argc,char** argv){
 if(argc!=2)return 2;
 namespace fs=std::filesystem;
 fs::path root=argv[1];fs::create_directories(root);auto file=root/"input.map";
 auto defaults=Bindings::defaults();Bindings parsed;std::string err;
 if(!defaults.save(file,err)||!Bindings::load(file,parsed,err)||parsed.keyboard!=defaults.keyboard||parsed.pad!=defaults.pad)return 1;
 std::ifstream f(file);std::string magic;std::getline(f,magic);if(magic!="CipherGBA_INPUT_V6")return 1;
 const std::string body((std::istreambuf_iterator<char>(f)),{});f.close();
 for(const char* legacy:{"PixelGBA_INPUT_V1","PixelGBA_INPUT_V2","PixelGBA_INPUT_V3","PixelGBA_INPUT_V4","CipherGBA_INPUT_V5","CipherGBA_INPUT_V6"}){
  {std::ofstream out(file);out<<legacy<<'\n'<<body;}
  if(!Bindings::load(file,parsed,err)||parsed.keyboard!=defaults.keyboard)return 1;
 }
 auto edited=defaults;edited.keyboard[0]=0;edited.pad[0].index=-1;
 if(!edited.save(file,err)||!Bindings::load(file,parsed,err)||parsed.keyboard!=edited.keyboard||parsed.pad!=edited.pad)return 1;
 {std::ifstream in(file);std::getline(in,magic);if(magic!="CipherGBA_INPUT_V7")return 1;}
 {std::ofstream out(file);out<<"CipherGBA_INPUT_V7\nA 0 B -2 1\n";}
 if(Bindings::load(file,parsed,err)||parsed.pad!=edited.pad)return 1;
 if(!defaults.save(file,err)||!Bindings::load(file,parsed,err)||parsed.pad!=defaults.pad)return 1;
 std::cout<<"PASS: V1-V6 import, V6 default round-trip, V7 unassignment, malformed-file rejection and default restore\n";
}
