#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <string>
#include <vector>

struct Row {
    int y, h, pitch, phase;
    std::string orient;
    std::map<int,int> gaps;
    int gridFloor(int x) const { return phase + int(std::floor(double(x-phase)/pitch))*pitch; }
    void reserve(int lo, int hi) {
        lo=gridFloor(lo); hi=gridFloor(hi+pitch-1);
        auto i=gaps.upper_bound(lo);
        if(i!=gaps.begin()) --i;
        while(i!=gaps.end() && i->first<hi) {
            auto [a,b]=*i;
            if(b<=lo) { ++i; continue; }
            i=gaps.erase(i);
            if(a<lo) gaps.emplace(a,lo);
            if(b>hi) { gaps.emplace(hi,b); break; }
        }
    }
    void candidate(int tx,int w,int dy,int& best,int& x,int& y) const {
        auto q=gaps.upper_bound(tx);
        auto score=[&](int lo,int hi) {
            if(hi-lo<w) return;
            int px=std::clamp(gridFloor(tx+pitch/2),lo,hi-w);
            int cost=dy+std::abs(px-tx);
            if(cost<best) {best=cost; x=px; y=this->y;}
        };
        for(auto a=q;a!=gaps.end() && a->first-tx+dy<best;++a) score(a->first,a->second);
        while(q!=gaps.begin()) {
            --q;
            if(tx-q->second+dy>=best) break;
            score(q->first,q->second);
        }
    }
};
struct Rect {int x,y,w,h;};
int main(int argc,char** argv) {
    if(argc!=3) return 2;
    std::ifstream f(argv[1]); std::ofstream out(argv[2]);
    std::map<int,Row> rows;
    std::vector<Rect> obstacles,cells;
    char op;
    while(f>>op) {
        if(op=='R'){
            int x,y,p,n,h; std::string orient;
            f>>x>>y>>p>>n>>h>>orient;
            if(p<=0 || h<=0 || n<=0) return 3;
            auto [r,inserted]=rows.try_emplace(y,Row{y,h,p,x%p,orient,{}});
            if(r->second.pitch!=p || r->second.phase!=x%p || r->second.orient!=orient) return 4;
            r->second.gaps.emplace(x,x+p*n);
        } else {
            Rect a; f>>a.x>>a.y>>a.w>>a.h;
            (op=='F'?obstacles:cells).push_back(a);
        }
    }
    if(rows.empty() || cells.empty()) return 5;
    for(auto a:obstacles){
        auto r=rows.lower_bound(a.y);
        if(r!=rows.begin()) --r;
        for(;r!=rows.end() && r->first<a.h;++r) if(r->first+r->second.h>a.y) r->second.reserve(a.x,a.w);
    }
    std::vector<int> order(cells.size());
    for(int i=0;i<int(cells.size());++i) order[i]=i;
    std::stable_sort(order.begin(),order.end(),[&](int a,int b){return cells[a].w>cells[b].w;});
    long long sum=0; int far=0;
    for(int id:order) {
        auto c=cells[id]; int x=0,y=0,best=std::numeric_limits<int>::max()/2;
        auto hi=rows.lower_bound(c.y),lo=hi;
        bool below=lo!=rows.begin();
        if(below) --lo;
        while(true) {
            int above=hi==rows.end()?std::numeric_limits<int>::max()/2:hi->first-c.y;
            int under=below?c.y-lo->first:std::numeric_limits<int>::max()/2;
            if(std::min(above,under)>=best) break;
            if(above<=under) {
                if(hi->second.h==c.h) hi->second.candidate(c.x,c.w,above,best,x,y);
                ++hi;
            } else {
                if(lo->second.h==c.h) lo->second.candidate(c.x,c.w,under,best,x,y);
                if(lo==rows.begin()) below=false; else --lo;
            }
        }
        if(best==std::numeric_limits<int>::max()/2) {std::cerr<<"No seat for "<<id<<" width "<<c.w<<" height "<<c.h<<"\n";return 6;}
        auto &row=rows.at(y); row.reserve(x,x+c.w);
        out<<id<<' '<<x<<' '<<y<<' '<<row.orient<<'\n';
        sum+=best; far=std::max(far,best);
    }
    std::cout<<"preseated "<<cells.size()<<" cells across "<<rows.size()<<" row heights; displacement (DBU) average "<<sum/cells.size()<<" max "<<far<<"\n";
}
