// Inspect top-level interconnect in an OpenROAD-written DEF. Unknown routing
// syntax is an error: callers may only credit a scan with a #SUMMARY line.
// g++ -O2 -std=c++17 def_route_shorts.cpp -o def_route_shorts
// zstd -dc 6_final.def.zst | ./def_route_shorts asap7_tech_1x_201209.lef
#include <boost/geometry.hpp>
#include <boost/geometry/index/rtree.hpp>
#include <algorithm>
#include <array>
#include <charconv>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string_view>
#include <tuple>
#include <unordered_map>
#include <vector>

namespace bg = boost::geometry;
namespace bgi = boost::geometry::index;
using namespace std;
using Word = string_view;
using Tokens = vector<Word>;
using Rect = array<int, 4>;

static void require(bool condition, const string &message) {
    if (!condition) throw runtime_error(message);
}

static int integer(Word s) {
    int n;
    auto r = from_chars(s.data(), s.data()+s.size(), n);
    require(r.ec == errc{} && r.ptr == s.data()+s.size(), "expected integer: " + string(s));
    return n;
}

// Parentheses in escaped DEF identifiers are not delimiters. The OpenROAD
// writer separates coordinate parentheses from their neighbors by spaces.
static Tokens tokenize(const string &line) {
    Tokens t;
    for (size_t a=0; a<line.size();) {
        a = line.find_first_not_of(" \r\n\t", a);
        if (a == string::npos) break;
        auto b = line.find_first_of(" \r\n\t", a);
        if (b == string::npos) b = line.size();
        t.emplace_back(line.data()+a, b-a);
        a = b;
    }
    return t;
}

struct Cursor {
    const Tokens &t;
    size_t i;
    bool end() const { return i == t.size(); }
    Word peek() const { return end() ? Word{} : t[i]; }
    Word pop() { require(!end(), "unexpected end of record"); return t[i++]; }
    bool take(Word s) { if (peek()!=s) return false; ++i; return true; }
    void want(Word s) { require(take(s), "expected " + string(s) + ", got " + string(peek())); }
    int number() { return integer(pop()); }
};

struct Pattern {
    int nx=1, ny=1, dx=0, dy=0, w=0, h=0;
};
struct Piece { string layer; Rect r; Pattern p; };
struct Shape { Rect r; int owner, pat; };
struct Layer { bool routing=false; int width=0; vector<Shape> shapes; };
struct Found { int rank=0; Rect intersection{}; };

static pair<int,int> transform(int x, int y, Word orientation) {
    if (orientation=="N") return {x,y};
    if (orientation=="W") return {-y,x};
    if (orientation=="S") return {-x,-y};
    if (orientation=="E") return {y,-x};
    if (orientation=="FN") return {-x,y};
    if (orientation=="FS") return {x,-y};
    if (orientation=="FW") return {y,x};
    if (orientation=="FE") return {-y,-x};
    throw runtime_error("unknown DEF orientation " + string(orientation));
}

static Rect located(const Rect &r, int x, int y, Word orient) {
    auto a=transform(r[0],r[1],orient), b=transform(r[2],r[3],orient);
    return {x+min(a.first,b.first), y+min(a.second,b.second),
            x+max(a.first,b.first), y+max(a.second,b.second)};
}

static Rect rectangle(Cursor &c) {
    c.want("("); int x0=c.number(), y0=c.number(); c.want(")");
    c.want("("); int x1=c.number(), y1=c.number(); c.want(")");
    return {x0,y0,x1,y1};
}

class Scanner {
public:
    string lef;
    int dbu=0;
    map<string,Layer,less<>> layers;
    map<string,vector<Piece>,less<>> vias;
    map<string,map<string,int,less<>>,less<>> rules;
    vector<Pattern> patterns{{}};
    unordered_map<string,int> net_ids;
    vector<string> names;
    size_t n_shapes=0, via_uses=0;
    int net_id(Word name) {
        auto inserted=net_ids.emplace(string(name),int(names.size()));
        if (inserted.second) names.emplace_back(name);
        return inserted.first->second;
    }
    int scaled(Word s) const {
        double n=stod(string(s))*dbu;
        require(abs(n-round(n))<1e-6, "LEF shape off DEF database grid " + string(s));
        return int(lround(n));
    }
    void read_tech() {
        ifstream in(lef); require(bool(in), "cannot read technology LEF");
        string line,layer,via,vl;
        while (getline(in,line)) {
            auto t=tokenize(line); if (t.empty()) continue;
            if (!via.empty()) {
                if (t[0]=="END" && t.at(1)==via) via.clear();
                else if (t[0]=="LAYER") vl=t.at(1);
                else if (t[0]=="RECT") {
                    Rect r;
                    for(int j=0;j<4;j++) r[j]=scaled(t.at(j+1));
                    vias[via].push_back({vl,r,{}});
                } else if(t[0]=="POLYGON" || t[0]=="VIARULE")
                    throw runtime_error("unsupported tech via " + via);
            } else if (!layer.empty()) {
                if (t[0]=="END" && t.at(1)==layer) layer.clear();
                else if(t[0]=="TYPE") layers[layer].routing=(t.at(1)=="ROUTING");
                else if(t[0]=="WIDTH" && t.size()>=3 && t[2]==";") layers[layer].width=scaled(t.at(1));
            } else if(line.rfind("LAYER ",0)==0) {
                layer=t.at(1); layers[layer];
            } else if(line.rfind("VIA ",0)==0) {
                via=t.at(1); vias[via];
            }
        }
    }
    void add(Word layer, Rect r, int owner, int pat=0) {
        auto it=layers.find(layer);
        require(it!=layers.end(), "unknown geometry layer " + string(layer));
        require(r[0]<=r[2] && r[1]<=r[3], "invalid rectangle");
        it->second.shapes.push_back({r,owner,pat});
        ++n_shapes;
    }
    map<array<int,6>,int> pattern_ids;
    void place_via(Word name, int x, int y, Word orient, int owner) {
        auto it=vias.find(name);
        require(it!=vias.end() && !it->second.empty(), "undefined via " + string(name));
        ++via_uses;
        for(const auto &piece:it->second) {
            auto p=piece.p;
            if(orient=="W" || orient=="E" || orient=="FE" || orient=="FW") {
                swap(p.nx,p.ny); swap(p.dx,p.dy); swap(p.w,p.h);
            }
            int pat=0;
            if(p.nx>1 || p.ny>1) {
                array<int,6> k{p.nx,p.ny,p.dx,p.dy,p.w,p.h};
                auto f=pattern_ids.emplace(k,int(patterns.size()));
                if(f.second) patterns.push_back(p);
                pat=f.first->second;
            }
            add(piece.layer,located(piece.r,x,y,orient),owner,pat);
        }
    }
    void via_def(const Tokens &t) {
        Cursor c{t,2};
        string name(t.at(1));
        auto &pieces=vias[name]; pieces.clear();
        int w=0,h=0,sx=0,sy=0,nx=1,ny=1,ox=0,oy=0;
        array<int,4> enc{},offset{};
        string lower,cut,upper;
        while(c.take("+")) {
            Word key=c.pop();
            if(key=="RECT") {
                string l(c.pop());
                if(c.take("MASK")) c.number();
                pieces.push_back({l,rectangle(c),{}});
            } else if(key=="VIARULE") c.pop();
            else if(key=="CUTSIZE") {w=c.number();h=c.number();}
            else if(key=="CUTSPACING") {sx=c.number();sy=c.number();}
            else if(key=="ROWCOL") {ny=c.number();nx=c.number();}
            else if(key=="ENCLOSURE") for(auto &n:enc)n=c.number();
            else if(key=="OFFSET") for(auto &n:offset)n=c.number();
            else if(key=="ORIGIN") {ox=c.number();oy=c.number();}
            else if(key=="LAYERS") {lower=c.pop();cut=c.pop();upper=c.pop();}
            else throw runtime_error("unknown via definition field " + string(key));
        }
        c.want(";");
        if(w) {
            require(w>0 && h>0 && nx>=1 && ny>=1 && !upper.empty(),"invalid generated via");
            int spanx=w+(nx-1)*(w+sx), spany=h+(ny-1)*(h+sy);
            int x0=ox-spanx/2,y0=oy-spany/2,x1=x0+spanx,y1=y0+spany;
            pieces.push_back({cut,{x0,y0,x1,y1},{nx,ny,w+sx,h+sy,w,h}});
            for(int k : {0,2}) {
                pieces.push_back({k==0?lower:upper,
                    {x0-enc[k]+offset[k],y0-enc[k+1]+offset[k+1],
                     x1+enc[k]+offset[k],y1+enc[k+1]+offset[k+1]},{}});
            }
        }
        require(!pieces.empty(),"empty via definition");
    }
    void ndr(const Tokens &t) {
        auto &rule=rules[string(t.at(1))];
        for(size_t i=2;i<t.size();i++) if(t[i]=="LAYER") {
            require(t.at(i+2)=="WIDTH","unsupported nondefault layer rule");
            rule[string(t.at(i+1))]=integer(t.at(i+3));
        }
    }
    void pins(const Tokens &t) {
        int owner=-1,x=0,y=0;
        string orient="N";
        vector<Piece> boxes;
        auto flush=[&] {
            require(owner>=0,"pin has no net");
            for(const auto &p:boxes) add(p.layer,located(p.r,x,y,orient),owner);
            boxes.clear(); x=y=0; orient="N";
        };
        Cursor c{t,2};
        while(!c.end()) {
            if(c.take(";")) {flush();break;}
            c.want("+");
            Word k=c.pop();
            if(k=="NET") owner=net_id(c.pop());
            else if(k=="PORT") flush();
            else if(k=="LAYER") {
                string layer(c.pop());
                while(c.peek()=="MASK" || c.peek()=="SPACING" || c.peek()=="DESIGNRULEWIDTH") {
                    c.pop();c.number();
                }
                boxes.push_back({layer,rectangle(c),{}});
            } else if(k=="PLACED" || k=="FIXED" || k=="COVER") {
                c.want("(");x=c.number();y=c.number();c.want(")");orient=c.pop();
            } else if(k=="POLYGON" || k=="VIA") throw runtime_error("unsupported pin geometry " + string(k));
            else while(!c.end() && c.peek()!="+" && c.peek()!=";") c.pop();
        }
    }
    static bool is_orientation(Word o) {
        return o=="N"||o=="S"||o=="E"||o=="W"||o=="FN"||o=="FS"||o=="FE"||o=="FW";
    }
    // Resolve wire width again on the far side of a via. ASAP7 M3 and M4,
    // for example, have different default widths.
    int wire_width(Word layer, Word rule) const {
        auto it=layers.find(layer);
        if(it==layers.end()) throw runtime_error("undefined routing layer " + string(layer));
        if(!rule.empty()) {
            auto ri=rules.find(rule);
            require(ri!=rules.end(),"unknown NDR "+string(rule));
            auto wi=ri->second.find(layer);
            if(wi!=ri->second.end()) return wi->second;
        }
        return it->second.width;
    }
    Word other_metal(Word name, Word entry) const {
        Word result;
        bool starts_on_entry=false;
        for(const auto &p:vias.find(name)->second) {
            if(!layers.at(p.layer).routing) continue;
            if(p.layer==entry) starts_on_entry=true;
            else {
                require(result.empty() || result==p.layer, "ambiguous via landing");
                result=p.layer;
            }
        }
        require(starts_on_entry && !result.empty(), "via " + string(name)
                + " has no opposite routing layer from " + string(entry));
        return result;
    }
    void route(Cursor &c, Word rule, bool special, int owner) {
        Word layer=c.pop();
        int special_width=special?c.number():0;
        if(c.take("TAPER")) rule={};
        if(c.take("TAPERRULE")) rule=c.pop();
        int width=special?special_width:wire_width(layer,rule);
        if(c.peek()=="+" && c.i+1<c.t.size() && c.t[c.i+1]=="SHAPE") {
            c.i+=2;c.pop();
        }
        int x=0,y=0,ext=0;
        bool point=false;
        while(!c.end() && c.peek()!="NEW" && c.peek()!=";" && c.peek()!="+") {
            if(c.take("MASK") || c.take("STYLE")) {c.number();continue;}
            if(c.take("(")) {
                auto ax=c.pop(),ay=c.pop();
                if(!point && (ax=="*" || ay=="*")) throw runtime_error("relative first route point");
                int xx=ax=="*"?x:integer(ax), yy=ay=="*"?y:integer(ay);
                bool explicit_ext=c.peek()!=")";
                int end=explicit_ext?c.number():(special?0:width/2); c.want(")");
                if(point) {
                    require(width>0 && width%2==0,"unsupported zero or odd route width");
                    auto half=width/2;
                    Rect r;
                    if(y==yy) {
                        r={x<=xx?x-ext:xx-end,y-half,x<=xx?xx+end:x+ext,y+half};
                    } else if(x==xx) {
                        r={x-half,y<=yy?y-ext:yy-end,x+half,y<=yy?yy+end:y+ext};
                    } else throw runtime_error("non-Manhattan route");
                    add(layer,r,owner);
                }
                x=xx;y=yy;ext=end;point=true;
            } else if(c.take("RECT")) {
                require(point,"RECT patch without origin"); c.want("(");
                Rect r; for(int j=0;j<4;j++) r[j]=c.number()+(j%2?y:x);
                c.want(")"); add(layer,r,owner);
            } else {
                require(point,"via without origin"); Word name=c.pop();
                Word o=is_orientation(c.peek())?c.pop():Word("N");
                int nx=1,ny=1,dx=0,dy=0;
                if(c.take("DO")) {
                    nx=c.number();c.want("BY");ny=c.number();c.want("STEP");dx=c.number();dy=c.number();
                }
                for(int a=0;a<nx;a++) for(int b=0;b<ny;b++) place_via(name,x+a*dx,y+b*dy,o,owner);
                // A terminal via needs no subsequent layer. A continuing
                // path may stack several vias at one point before its wire.
                if(c.peek()!="NEW" && c.peek()!=";" && c.peek()!="+") {
                    layer=other_metal(name,layer);
                    width=special?special_width:wire_width(layer,rule);
                    ext=special?0:width/2;
                }
            }
        }
        require(point,"empty routing path");
    }
    void nets(const Tokens &t, bool special) {
        int owner=net_id(t.at(1)); Word rule{};
        Cursor c{t,2};
        while(!c.end()) {
            if(!c.take("+")) {c.pop();continue;}
            Word k=c.pop();
            if(k=="ROUTED" || k=="FIXED" || k=="COVER" || k=="SHIELD") {
                if(k=="SHIELD") c.pop();
                do {route(c,rule,special,owner);} while(c.take("NEW"));
            } else if(k=="NONDEFAULTRULE") rule=c.pop();
            else if(k=="RECT") {
                auto layer=c.pop();
                if(c.take("MASK")) c.number();
                add(layer,rectangle(c),owner);
            } else if(k=="POLYGON" || k=="VIA" || k=="SUBNET" || k=="NOSHIELD")
                throw runtime_error("unsupported net geometry "+string(k));
        }
    }

    void read_def(istream &in) {
        string section, line, record;
        int declared=0,count=0;
        bool ended=false,got_nets=false;
        size_t line_no=0;
        try {
            while(getline(in,line)) {
                ++line_no;
                if(!section.empty()) {
                    if(line.rfind("END ",0)==0) {
                        require(record.empty() && line.substr(4)==section,"unfinished section "+section);
                        require(declared==count,"wrong entry count for "+section);
                        section.clear();continue;
                    }
                    auto end=line.find_last_not_of(" \r\t");
                    if(end==string::npos) continue;
                    record.append(line);record.push_back(' ');
                    if(line[end]!=';') continue;
                    auto t=tokenize(record);
                    require(t.size()>=3 && t[0]=="-" && t.back()==";","invalid section entry");
                    if(section=="NETS" || section=="SPECIALNETS") nets(t,section=="SPECIALNETS");
                    else if(section=="PINS") pins(t);
                    else if(section=="VIAS") via_def(t);
                    else ndr(t);
                    ++count;record.clear();continue;
                }
                if(line.empty() || line[0]<'A' || line[0]>'Z') continue;
                if(line.rfind("UNITS ",0)==0) {
                    auto t=tokenize(line);
                    require(t.size()==5 && t[1]=="DISTANCE" && t[2]=="MICRONS","unexpected DEF units");
                    dbu=integer(t[3]);read_tech();
                } else if(line.rfind("NETS ",0)==0 || line.rfind("SPECIALNETS ",0)==0 ||
                          line.rfind("PINS ",0)==0 || line.rfind("VIAS ",0)==0 ||
                          line.rfind("NONDEFAULTRULES ",0)==0) {
                    auto t=tokenize(line); section=t[0]; declared=integer(t.at(1));count=0;
                    if(section=="NETS") got_nets=true;
                } else if(line=="END DESIGN") ended=true;
            }
            require(in.eof() && section.empty() && ended && got_nets && dbu>0 && n_shapes>0,
                    "incomplete DEF or no routed shapes");
        } catch(const exception &e) {
            throw runtime_error("line "+to_string(line_no)+" section "+section+": "+e.what());
        }
    }

    // Generated DEF arrays can contain tens of thousands of cuts. Index their
    // outer box once, then test the actual cut intervals inside both boxes.
    static pair<int,int> interval(int lo,int hi,int a,int aw,int as,int an,
                                  int b,int bw,int bs,int bn) {
        int left_a=max(0,as?(lo-a-aw+as-1)/as:0);
        int left_b=max(0,bs?(lo-b-bw+bs-1)/bs:0);
        pair<int,int> touch{1,0};
        while(left_a<an && left_b<bn) {
            int aa=a+left_a*as, bb=b+left_b*bs;
            int l=max({aa,bb,lo}),r=min({aa+aw,bb+bw,hi});
            if(l<r) return {l,r};
            if(l==r) touch={l,r};
            if(aa+aw<bb+bw) ++left_a;
            else ++left_b;
            if(max(aa,bb)>hi) break;
        }
        return touch;
    }
    Rect intersection(const Shape &a,const Shape &b) const {
        Rect r{max(a.r[0],b.r[0]),max(a.r[1],b.r[1]),min(a.r[2],b.r[2]),min(a.r[3],b.r[3])};
        if(a.pat || b.pat) {
            auto pa=a.pat?patterns[a.pat]:Pattern{1,1,0,0,a.r[2]-a.r[0],a.r[3]-a.r[1]};
            auto pb=b.pat?patterns[b.pat]:Pattern{1,1,0,0,b.r[2]-b.r[0],b.r[3]-b.r[1]};
            auto x=interval(r[0],r[2],a.r[0],pa.w,pa.dx,pa.nx,b.r[0],pb.w,pb.dx,pb.nx);
            auto y=interval(r[1],r[3],a.r[1],pa.h,pa.dy,pa.ny,b.r[1],pb.h,pb.dy,pb.ny);
            r={x.first,y.first,x.second,y.second};
        }
        return r;
    }
    void inspect() {
        using Point=bg::model::point<int,2,bg::cs::cartesian>;
        using Box=bg::model::box<Point>;
        using Value=pair<Box,unsigned>;
        size_t found=0;
        cout<<"layer\tnet_a\tnet_b\tcontact\txlo\tylo\txhi\tyhi\n";
        for(auto &[layer,data]:layers) {
            auto &s=data.shapes;
            if(s.empty()) continue;
            vector<Value> values;
            values.reserve(s.size());
            for(unsigned i=0;i<s.size();i++) {
                const auto &r=s[i].r;
                values.emplace_back(Box{{r[0],r[1]},{r[2],r[3]}},i);
            }
            bgi::rtree<Value,bgi::rstar<16>> tree(values.begin(),values.end());
            map<pair<int,int>,Found> hits;
            for(auto &[box,i]:values) {
                auto &a=s[i];
                for(auto it=tree.qbegin(bgi::intersects(box));it!=tree.qend();++it) {
                    unsigned j=it->second;
                    if(j<=i || a.owner==s[j].owner) continue;
                    Rect r=intersection(a,s[j]);
                    if(r[0]>r[2] || r[1]>r[3]) continue;
                    int rank=1+int(r[0]<r[2])+int(r[1]<r[3]);
                    auto &f=hits[minmax(a.owner,s[j].owner)];
                    if(rank>f.rank || (rank==f.rank && r<f.intersection)) f={rank,r};
                }
            }
            for(const auto &[key,f]:hits) {
                cout<<layer<<"\t"<<names[key.first]<<"\t"<<names[key.second]<<"\t"
                    <<(f.rank==3?"area":f.rank==2?"edge":"point");
                for(int n:f.intersection) cout<<"\t"<<n;
                cout<<"\n";
            }
            cout<<"#LAYER\t"<<layer<<"\t"<<s.size()<<"\t"<<hits.size()<<"\n";
            found+=hits.size();
            vector<Shape>().swap(s);
        }
        cout<<"#SUMMARY\tdbu="<<dbu<<"\tshapes="<<n_shapes<<"\tvias="<<via_uses
            <<"\tnets="<<names.size()<<"\tpair_layers="<<found<<"\tcomplete=true\n";
    }
};

int main(int argc,char **argv) {
    try {
        require(argc==2,"usage: def_route_shorts technology.lef < routed.def");
        ios::sync_with_stdio(false);cin.tie(nullptr);
        Scanner s;s.lef=argv[1];s.read_def(cin);s.inspect();
        return 0;
    } catch(const exception &e) {
        cerr<<"def_route_shorts: "<<e.what()<<"\n";return 2;
    }
}
