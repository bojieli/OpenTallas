#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
struct Row {
  int y, pitch, phase, height;
  string orient;
  map<int,int> spans; // free [left,right), both in database units
  map<int,set<int>> starts; // only intervals wide enough for a specific master width
};
struct Cell {int id,x,y,w,h,rank;};
int main(int argc,char**argv) {
 if(argc!=3) return 2;
 ifstream in(argv[1]); ofstream out(argv[2]);
 map<int,Row> grid;
 vector<Cell> cells; vector<tuple<int,int,int,int>> blocks;
 set<int> widths;
 string tag;
 while(in>>tag){
   if(tag=="R"){
     int x,y,s,n,h; string o; in>>x>>y>>s>>n>>h>>o;
     Row &r=grid[y];
     if(r.pitch && (r.pitch!=s || r.height!=h || (x-r.phase)%s!=0 || r.orient!=o))
       throw runtime_error("incompatible site rows");
     r.y=y; r.pitch=s; r.phase=x%s; r.orient=o; r.height=h;
     r.spans[x]=x+s*n;
   }else if(tag=="F"){
     int l,b,r,t; in>>l>>b>>r>>t; blocks.emplace_back(l,b,r,t);
   }else if(tag=="C"){
     Cell c; c.id=cells.size(); in>>c.x>>c.y>>c.w>>c.h>>c.rank;
     cells.push_back(c); widths.insert(c.w);
   }else throw runtime_error("bad record");
 }
 if(grid.empty() || cells.empty()) return 2;
 int height=grid.begin()->second.height;
 for(auto [left,bot,right,top]:blocks){
   for(auto it=grid.upper_bound(bot-height);it!=grid.end() && it->first<top;++it){
     Row &r=it->second;
     int l=r.phase+r.pitch*int(floor(double(left-r.phase)/r.pitch));
     int h=r.phase+r.pitch*int(ceil(double(right-r.phase)/r.pitch));
     auto j=r.spans.lower_bound(l);
     if(j!=r.spans.begin()) --j;
     while(j!=r.spans.end() && j->first<h){
       auto [a,b]=*j++;
       if(b<=l) continue;
       r.spans.erase(a);
       if(a<l) r.spans[a]=l;
       if(b>h) r.spans[h]=b;
     }
   }
 }
 vector<Row*> rows;
 for(auto &[y,r]:grid){
   rows.push_back(&r);
   for(auto w:widths) {
     auto &idx=r.starts[w];
     for(auto [a,b]:r.spans) if(b-a>=w) idx.insert(idx.end(),a);
   }
 }
 stable_sort(cells.begin(),cells.end(),[](const Cell&a,const Cell&b){return a.rank<b.rank;});
 long long total=0; int maximum=0;
 for(const Cell &c:cells){
   int best=numeric_limits<int>::max(), bx=0, bs=0; Row *chosen=nullptr;
   auto consider=[&](Row &r){
     if(r.height!=c.h || c.w%r.pitch!=0) throw runtime_error("non-single-row cell");
     auto &idx=r.starts.at(c.w);
     int target=r.phase+r.pitch*int(round(double(c.x-r.phase)/r.pitch));
     auto test=[&](int a){
       int x=clamp(target,a,r.spans.at(a)-c.w);
       int d=abs(x-c.x)+abs(r.y-c.y);
       if(d<best){best=d; bx=x; bs=a; chosen=&r;}
     };
     auto it=idx.lower_bound(target);
     if(it!=idx.end()) test(*it);
     if(it!=idx.begin()) test(*prev(it));
   };
   int hi=lower_bound(rows.begin(),rows.end(),c.y,[](const Row* r,int y){return r->y<y;})-rows.begin(),lo=hi-1;
   while(true){
     int dl=lo>=0?c.y-rows[lo]->y:numeric_limits<int>::max();
     int dh=hi<int(rows.size())?rows[hi]->y-c.y:numeric_limits<int>::max();
     if(min(dl,dh)>=best) break;
     if(dl<=dh) consider(*rows[lo--]); else consider(*rows[hi++]);
   }
   if(!chosen) throw runtime_error("out of legal sites");
   Row &r=*chosen; int end=r.spans.at(bs); r.spans.erase(bs);
   for(auto w:widths){
     if(w>end-bs) break;
     auto &idx=r.starts.at(w); idx.erase(bs);
     if(bx-bs>=w) idx.insert(bs);
     if(end-bx-c.w>=w) idx.insert(bx+c.w);
   }
   if(bx>bs) r.spans[bs]=bx;
   if(bx+c.w<end) r.spans[bx+c.w]=end;
   out<<c.id<<' '<<bx<<' '<<r.y<<' '<<r.orient<<'\n';
   total+=best; maximum=max(maximum,best);
 }
 cout<<"seated "<<cells.size()<<" total displacement DBU "<<total<<" max "<<maximum<<endl;
}
