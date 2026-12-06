#include <algorithm>
#include <array>
#include <climits>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <tuple>
#include <unordered_set>
#include <vector>
using namespace std;
struct Cell {string n,status,type; int x,y,X,Y,depth=0;};
struct Row {int y,p,x0; string orient; map<int,int> gaps;};
struct Choice {int d=INT_MAX,j=-1,x=0;};
vector<Row> rows;
void eraseGap(Row& r,int x,int X){
 auto it=r.gaps.upper_bound(x);
 if(it!=r.gaps.begin())--it;
 while(it!=r.gaps.end() && it->first<X){
  int a=it->first,b=it->second;
  if(b<=x){++it;continue;}
  it=r.gaps.erase(it);
  if(a<x)r.gaps.emplace(a,x);
  if(b>X){r.gaps.emplace(X,b);break;}
 }
}
int rowIndex(int y){return lower_bound(rows.begin(),rows.end(),y,[](const Row& a,int v){return a.y<v;})-rows.begin();}
Cell parse(const string& l){
 Cell c; size_t i=0; auto part=[&](){size_t j=l.find('\t',i);string a=l.substr(i,j==string::npos?j:j-i);i=j==string::npos?l.size():j+1;return a;};
 c.n=part();c.status=part();c.type=part();c.x=stoi(part());c.y=stoi(part());c.X=stoi(part());c.Y=stoi(part());return c;
}
int main(int argc,char** argv){
 if(argc!=5)throw runtime_error("rows gp pre_dpl moves");
 int x,y,X,Y,p;string o,l;
 map<int,Row> byy;
 ifstream rfile(argv[1]);
 while(rfile>>x>>y>>X>>Y>>p>>o){auto& r=byy[y];r.y=y;r.p=p;r.x0=x;r.orient=o;r.gaps[x]=X;}
 for(auto &kv:byy)rows.push_back(move(kv.second));
 if(rows.size()<2)throw runtime_error("no rows");
 int h=rows[1].y-rows[0].y;
 unordered_set<string> gp;
 ifstream fin(argv[2]);while(getline(fin,l))gp.emplace(l.substr(0,l.find('\t')));
 vector<Cell> cells,blocks,selected;
 ifstream before(argv[3]);while(getline(before,l)){auto c=parse(l);if(c.type=="BLOCK")blocks.push_back(c);cells.push_back(move(c));}
 long long other=0,skipped=0;int maxd=0;
 for(auto &c:cells){
  const string leaf=c.n.substr(c.n.find_last_of("/.")+1);
  bool repair=!gp.count(c.n) && (leaf.rfind("wire",0)==0 || leaf.rfind("load_slew",0)==0 || leaf.rfind("fanout",0)==0);
  if(repair && c.status=="PLACED" && c.Y-c.y==h)
    for(auto &b:blocks)c.depth=max(c.depth,min({c.X-b.x,b.X-c.x,c.Y-b.y,b.Y-c.y}));
  if(c.depth>0){selected.push_back(move(c));continue;}
  // Protect all surviving original footprints for this warm start, even off grid.
  for(int j=rowIndex(c.y-h+1);j<(int)rows.size() && rows[j].y<c.Y;j++){
   auto& r=rows[j];int a=r.x0+(int)floor((c.x-r.x0)/(double)r.p)*r.p;
   int b=r.x0+(int)ceil((c.X-r.x0)/(double)r.p)*r.p;
   eraseGap(r,a,b);
  }
  ++other;
 }
 sort(selected.begin(),selected.end(),[](auto& a,auto& b){return tie(a.depth,a.y,a.x,a.n)<tie(b.depth,b.y,b.x,b.n);});
 ofstream out(argv[4]);long long sum=0;
 for(auto &c:selected){
  int w=c.X-c.x;int hi=rowIndex(c.y),lo=hi-1;Choice best;
  while(lo>=0 || hi<(int)rows.size()){
   int j=(hi<(int)rows.size() && (lo<0 || rows[hi].y-c.y<=c.y-rows[lo].y))?hi++:lo--;
   auto& r=rows[j];int dy=abs(r.y-c.y);if(dy>best.d)break;
   int ideal=r.x0+(int)lround((c.x-r.x0)/(double)r.p)*r.p;
   auto right=r.gaps.lower_bound(ideal),left=right;
   while(left!=r.gaps.begin()){
    --left; int a=left->first,b=left->second;
    if(dy+max(0,c.x-b)>best.d)break;
    if(b-a<w)continue; int sx=clamp(ideal,a,b-w),d=dy+abs(sx-c.x);
    if(d<best.d)best={d,j,sx};break;
   }
   for(;right!=r.gaps.end();++right){
    int a=right->first,b=right->second;if(dy+max(0,a-c.x)>best.d)break;
    if(b-a<w)continue;int sx=clamp(ideal,a,b-w),d=dy+abs(sx-c.x);
    if(d<best.d)best={d,j,sx};break;
   }
  }
  if(best.j<0){++skipped;continue;}
  auto& r=rows[best.j];eraseGap(r,best.x,best.x+w);
  out<<c.n<<'\t'<<best.x<<'\t'<<r.y<<'\t'<<r.orient<<'\n';sum+=best.d;maxd=max(maxd,best.d);
 }
 cout<<"fixed/untouched "<<other<<" selected "<<selected.size()<<" skipped "<<skipped<<" mean_L1_nm "<<sum/(double)(selected.size()-skipped)<<" max_L1_nm "<<maxd<<'\n';
}
