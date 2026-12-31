// Renders the troop sheets: 16 directions down, 8 poses across (stand, 4 walking, ready, strike, recover). Seen from 45 degrees above, sun from the upper left.
// Local axes: x forward, y to the soldier's left, z up. A man is 29 units tall. Build: g++ -O3 -march=native -ffast-math -fopenmp soldiers.cpp -o soldiers
#include <cmath>
#include <vector>
#include <string>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}V operator+(V o)const{return{x+o.x,y+o.y,z+o.z};}V operator-(V o)const{return{x-o.x,y-o.y,z-o.z};}V operator*(F k)const{return{x*k,y*k,z*k};}V operator*(V o)const{return{x*o.x,y*o.y,z*o.z};}};
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline F len(V a){return sqrtf(dot(a,a));}static inline V norm(V a){return a*(1/max(1e-6f,len(a)));}static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline F cl(F v,F a=0,F b=1){return v<a?a:v>b?b:v;}static inline V mix(V a,V b,F t){return a*(1-t)+b*t;}
F h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffff)/65535.f;}
F ns(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);F u=p.x-x,v=p.y-y,w=p.z-z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);auto L=[](F a,F b,F t){return a+(b-a)*t;};return L(L(L(h3(x,y,z),h3(x+1,y,z),u),L(h3(x,y+1,z),h3(x+1,y+1,z),u),v),L(L(h3(x,y,z+1),h3(x+1,y,z+1),u),L(h3(x,y+1,z+1),h3(x+1,y+1,z+1),u),v),w);}
enum{SKIN,HAIR,CLOTH,WEAVE,WOOD,OBS,GOLD,FEATH,SHIELD,JAG,HORSE,LEATH,BONE,PAINT};
struct Pr{int k,m;V a,b,u,v,w;F r,s;V c,c2;V bc;F br;F hi=99;}; // 0 cone, 1 ellipsoid (axes u v w), 2 box (axes u v w), 4 ellipsoid shell between two planes
typedef vector<Pr> S;S cur;
F prim(const Pr&o,V p){switch(o.k){case 0:{V ba=o.b-o.a,pa=p-o.a;F bb=dot(ba,ba),h=cl(dot(pa,ba)/bb);return len(pa-ba*h)-(o.r+(o.s-o.r)*h);}
 case 1:case 4:{V q=p-o.a;V e(dot(q,o.u),dot(q,o.v),dot(q,o.w));V i(e.x/o.b.x,e.y/o.b.y,e.z/o.b.z);F k0=len(i),k1=len(V(i.x/o.b.x,i.y/o.b.y,i.z/o.b.z));F d=k0*(k0-1)/max(1e-5f,k1);if(o.k==4)d=max(d,max(max(e.x-o.r,-o.r-e.x),max(o.s-e.z,e.z-o.hi)));return d;}
 case 2:{V q=p-o.a;V d(fabsf(dot(q,o.u))-o.b.x,fabsf(dot(q,o.v))-o.b.y,fabsf(dot(q,o.w))-o.b.z);V m(max(d.x,0.f),max(d.y,0.f),max(d.z,0.f));return len(m)+min(max(d.x,max(d.y,d.z)),0.f)-o.r;}
 case 3:{V n=o.u,q=p-o.a;F h=dot(q,n),d=len(q-n*h)-o.r;F e=fabsf(h)-o.s;return min(max(d,e),0.f)+len(V(max(d,0.f),max(e,0.f),0))-.12f;}}return 1e9;} // 3 disc
F field(const S&s,V p,int*id=0){F d=1e9,sk=1e9;for(size_t i=0;i<s.size();i++){const Pr&o=s[i];F lo=len(p-o.bc)-o.br;if(lo>d&&lo>sk)continue;F e=prim(o,p);if(o.m==SKIN||o.m==HORSE){F h=max(.9f-fabsf(e-sk),0.f)/.9f;F n=min(e,sk)-h*h*.9f*.25f;if(e<sk&&n<d&&id&&e<d)*id=i;sk=n;}else if(e<d){d=e;if(id&&e<sk)*id=i;}}return min(d,sk);}
int nearest(const S&s,V p){F d=1e9;int id=0;for(size_t i=0;i<s.size();i++){F e=prim(s[i],p);if(e<d){d=e;id=i;}}return id;}
F hit(const S&s,V o,V d,F mx){F t=0;for(int i=0;i<90;i++){F e=field(s,o+d*t);if(e<.02f)return t;t+=e*.9f;if(t>mx)break;}return -1;}
void add(Pr p){if(p.k==0){p.bc=(p.a+p.b)*.5f;p.br=len(p.b-p.a)*.5f+max(p.r,p.s);}else if(p.k==3){p.bc=p.a;p.br=p.r+p.s+.3f;}else{p.bc=p.a;p.br=p.k==2?len(p.b)+p.r:max(p.b.x,max(p.b.y,p.b.z));}cur.push_back(p);}
void C(V a,V b,F r,F s,int m,V c,V c2=V()){add({0,m,a,b,{},{},{},r,s,c,c2,{},0});}
void frameOf(V d,V hint,V&u,V&v,V&w){u=norm(d);v=norm(cross(hint,u));w=cross(u,v);}
void E(V a,V e,int m,V c,V dir=V(1,0,0),V hint=V(0,0,1)){V u,v,w;frameOf(dir,hint,u,v,w);add({1,m,a,e,u,v,w,0,0,c,c,{},0});}
void Bx(V a,V h,V dir,V hint,F r,int m,V c,V c2=V()){V u,v,w;frameOf(dir,hint,u,v,w);add({2,m,a,h,u,v,w,r,0,c,c2,{},0});}
void D(V a,V n,F r,F th,int m,V c,V c2){V u,v,w;frameOf(n,V(0,.02,1),u,v,w);add({3,m,a,{},u,v,w,r,th,c,c2,{},0});}
void Shell(V a,V e,F half,F low,int m,V c,V c2,V dir=V(1,0,0),F hi=99){V u,v,w;frameOf(dir,V(0,0,1),u,v,w);add({4,m,a,e,u,v,w,half,low,c,c2,{},0,hi});}
const V SK(.40,.205,.105),SK2(.46,.24,.125),HR(.022,.017,.015),COT(.80,.74,.60),RED(.55,.055,.035),GRN(.03,.30,.10),QTZ(.02,.42,.16),TUR(.03,.40,.42),GLD(.86,.58,.12),WD(.33,.18,.085),WD2(.42,.25,.12),BLK(.012,.012,.018),WHT(.86,.82,.72),JG(.72,.42,.10),HB(.23,.105,.05);
V joint(V a,V b,F l1,F l2,V bend){V d=b-a;F L=min(len(d),l1+l2-.05f);d=norm(d);F x=(L*L+l1*l1-l2*l2)/(2*L),h=sqrtf(max(0.f,l1*l1-x*x));V p=norm(bend-d*dot(bend,d));return a+d*x+p*h;}
void leg(V hip,V foot,V bend,F side,V sk){V k=joint(hip,foot+V(0,0,1.1),7.6,7.5,bend);C(hip,k,2.15,1.45,SKIN,sk);C(k,foot+V(-.2,0,1.3),1.4,.85,SKIN,sk);E((k+foot+V(-.5,0,1))*.5+V(-.35,0,1.2),V(1.2,1.1,2.4),SKIN,sk);
 C(foot+V(-.6,0,.55),foot+V(2.2,side*.15,.45),.85,.7,SKIN,sk);D(foot+V(.7,0,.12),V(0,0,1),1.7,.2,LEATH,V(.2,.1,.05),V());V an=foot+(k-foot)*.27;D(an,k-foot,1.32,.45,GOLD,GLD,V());}
V arm(V sh,V hand,V bend,V sk,V cuff){V e=joint(sh,hand,5.6,5.3,bend);E(sh,V(1.75,1.7,1.75),SKIN,sk);C(sh,e,1.45,1.12,SKIN,sk);C(e,hand,1.15,.8,SKIN,sk);E(hand,V(1.12,1.0,1.12),SKIN,sk);V w=hand+(e-hand)*.3;D(w,e-hand,1.18,.62,GOLD,cuff,V());V b=sh+(e-sh)*.55;D(b,e-sh,1.5,.35,GOLD,GLD,V());return e;}
void feather(V a,V dir,V face,F L,F wd,V c,V tip){dir=norm(dir);V bend=V(0,0,-1);for(int i=0;i<3;i++){F t=(i+.5f)/3;V p=a+dir*(L*t)+bend*(t*t*L*.10f);Bx(p,V(L/6+.12f,wd*(i==2?.8f:1.f),.1),dir+bend*(t*.2f),face,.12,FEATH,i==2?tip:c,V());}}
void torso(V hip,V chest,V sk,bool paint){V ax=chest-hip;E(hip+V(0,0,.6),V(2.35,3.0,2.3),SKIN,sk);E(hip+ax*.5,V(2.05,2.75,3.2),SKIN,sk);E(chest,V(2.5,3.75,3.1),SKIN,sk);for(F s:{-1.f,1.f})E(chest+V(1.15,s*1.6,.3),V(1.35,1.75,1.5),SKIN,sk*1.05);C(chest+V(0,-3.2,1.6),chest+V(0,3.2,1.6),1.35,1.35,SKIN,sk);C(chest+V(0,0,2),chest+V(.3,0,4.6),1.3,1.2,SKIN,sk);if(paint)for(F s:{-1.f,1.f})Bx(chest+V(2.45,s*1.5,-.2),V(.15,1.0,.22),V(1,0,0),V(0,0,1),.1,PAINT,RED);}
void loin(V hip,F sw,V trim){Shell(hip,V(3.05,3.85,4.6),9,-2.5,CLOTH,COT,trim,V(1,0,0),2.0);Shell(hip,V(3.3,4.05,4.8),9,.9,CLOTH,trim,trim,V(1,0,0),2.1);E(hip+V(3.2,0,1.3),V(.8,1.5,1.0),CLOTH,trim);
 Bx(hip+V(3.5+sw*.25,0,-3.6),V(5.0,1.85,.16),V(-.03+sw*.1,0,-1),V(1,0,0),.2,CLOTH,COT,trim);Bx(hip+V(-3.2+sw*.25,0,-2.6),V(3.9,2.0,.16),V(-.12+sw*.1,0,-1),V(1,0,0),.2,CLOTH,COT,trim);}
void skull(V h,V sk){E(h,V(2.35,2.1,2.75),SKIN,sk);C(h+V(2.0,0,.2),h+V(2.75,0,-.45),.42,.5,SKIN,sk);C(h+V(1.2,0,-1.9),h+V(1.75,0,-1.9),1.05,.9,SKIN,sk);for(F s:{-1.f,1.f}){E(h+V(2.05,s*.85,.35),V(.3,.36,.24),BONE,WHT);E(h+V(2.25,s*.85,.33),V(.22,.18,.2),OBS,BLK);E(h+V(-.1,s*2.1,-.2),V(.6,.3,.8),SKIN,sk);D(h+V(0,s*2.45,-1.0),V(0,1,0),.62,.2,GOLD,TUR,V());}}
void collar(V c){for(int i=0;i<13;i++){F a=i*2*M_PI/13;C(c+V(cosf(a)*2.5+.3,sinf(a)*3.1,1.9-.7*cosf(a)),c+V(cosf(a)*3.0+.3,sinf(a)*3.7,1.0-.9*cosf(a)),.5,.42,GOLD,i%2?GLD:TUR);}E(c+V(3.0,0,-.6),V(.4,.8,.8),GOLD,GLD);}
void tepoz(V butt,V dir,F L,V side){dir=norm(dir);V n=butt+dir*(L-11.5);C(butt,n,.62,.62,WOOD,WD2);C(n-dir*1.6,n+dir*.4,.95,.95,LEATH,RED);V c=n+dir*5.4;Bx(c,V(5.0,1.35,.26),dir,cross(dir,side),.24,WOOD,WD2*1.1);C(n+dir*10.2,n+dir*13.0,1.15,.08,OBS,BLK);V u,v,w;frameOf(dir,cross(dir,side),u,v,w);for(int i=0;i<6;i++)for(F s:{-1.f,1.f}){V p=n+dir*(1.1+i*1.65)+v*(s*1.55);C(p,p+v*(s*1.35)+dir*.35,.78,.12,OBS,BLK);}}
void macua(V hand,V dir,V side){dir=norm(dir);C(hand-dir*2.4,hand+dir*2.6,.6,.6,WOOD,WD2);C(hand-dir*2.9,hand-dir*2.2,.85,.85,LEATH,RED);V c=hand+dir*7.6;Bx(c,V(5.0,1.35,.36),dir,cross(dir,side),.28,WOOD,WD2*1.1);V u,v,w;frameOf(dir,cross(dir,side),u,v,w);for(int i=0;i<6;i++)for(F s:{-1.f,1.f}){V p=hand+dir*(3.4+i*1.72)+v*(s*1.6);C(p,p+v*(s*1.25),.82,.16,OBS,BLK);}}
void chimalli(V at,V n,F r,bool fringe){n=norm(n);D(at,n,r,.35,SHIELD,RED,GLD);E(at+n*.45,V(.5,1.1,1.1),GOLD,GLD,n,V(0,.02,1));V u,v,w;frameOf(n,V(0,.02,1),u,v,w);if(fringe)for(int i=0;i<9;i++){F a=(i-4)*.27f;V rim=at-w*(cosf(a)*r*.93f)+v*(sinf(a)*r*.93f);V cs[3]={GRN,WHT,RED};Bx(rim-w*(1.9f-.5f*fabsf(a)),V(2.0f-.5f*fabsf(a),.62,.14),w*-1-n*.1,n,.14,FEATH,cs[i%3],V());}}
struct Walk{F r,l,bob,rl,ll;};Walk walkOf(int f){Walk W[5]={{.4,-.4,0,0,0},{0,0,0,2.6,0},{5,-4.6,-.7,0,1.2},{0,0,0,0,2.6},{-4.6,5,-.7,1.2,0}};return W[f<5?f:0];}
void legs(V hip,F r,F l,F rl,F ll,V sk){leg(hip+V(0,-1.6,-.4),V(r,-1.9,rl),V(1,-.12,.1),-1,sk);leg(hip+V(0,1.6,-.4),V(l,1.9,ll),V(1,.12,.1),1,sk);}
void hairTop(V h){E(h+V(-.55,0,.75),V(2.35,2.45,2.5),HAIR,HR);E(h+V(-1.3,0,-1.2),V(1.4,2.2,2.2),HAIR,HR);}
void spearman(int f){Walk W=walkOf(f);bool ft=f>4;F th=f==6?1.f:f==7?.45f:0;F lean=ft?1.5f+th*1.6f:f?.7f:0;V hip(ft?-.4f+th:0,0,(ft?13.2f:14.4f)+W.bob),chest=hip+V(lean,0,6.6-.12f*lean);F tw=ft?.9f:0;
 if(ft)legs(hip,-4.6,4.4+th*1.2,0,0,SK);else legs(hip,W.r,W.l,W.rl,W.ll,SK);torso(hip,chest,SK,true);loin(hip,W.r*.12f+th,GRN);collar(chest);V hd=chest+V(.5+lean*.15f,0,6.3);skull(hd,SK);hairTop(hd);
 D(hd+V(0,0,1.15),V(-.1,0,1),2.62,.5,CLOTH,RED,GLD);for(int i=0;i<7;i++){F a=(i-3)*.34f;feather(hd+V(-1.5,sinf(a)*2.0,1.5),V(-.55,sinf(a)*1.0,1.0*cosf(a)+.15),V(1,0,.3),5.4-.45f*abs(i-3),.62,i%2?QTZ:GRN,i%2?RED:TUR);}E(hd+V(2.3,0,1.35),V(.5,.8,.8),GOLD,GLD);
 V rs=chest+V(-tw*.6,-3.7,1.5),ls=chest+V(tw*.6,3.7,1.5);
 if(ft){V hR=chest+V(-1.6+th*6.2,-3.9,-2.6+th*1.2),d=norm(V(1,.10,-.02));arm(rs,hR,V(-1,-.7,-.5),SK,GLD);tepoz(hR-d*(12.5),d,37,V(0,0,1));V hL=chest+V(4.6+th*.5,3.0,-1.8);arm(ls,hL,V(-.2,1,-.8),SK,GLD);chimalli(hL+V(1.1,.4,0),V(1,.32,.12),5.0,true);}
 else{V hR=chest+V(1.6+W.l*.12f,-5.6,-1.5);arm(rs,hR,V(-.4,-1,-1),SK,GLD);V d=norm(V(.05+W.l*.006f,-.02,1));tepoz(V(hR.x-d.x*hR.z,hR.y-d.y*hR.z,.4+max(0.f,W.bob)),d,38,V(1,0,0));V hL=chest+V(1.6-W.l*.1f,5.2,-3.2);arm(ls,hL,V(-.6,.9,-.8),SK,GLD);chimalli(hL+V(.4,1.2,0),V(.45,1,.12),5.0,true);}}
void dart(V tail,V dir,F L){dir=norm(dir);C(tail,tail+dir*L,.34,.34,WOOD,V(.62,.45,.24));C(tail+dir*L,tail+dir*(L+2.3),.55,.06,OBS,BLK);V v=norm(cross(dir,V(.1,.3,1))),w=cross(dir,v);for(V q:{v,v*-1,w,w*-1})Bx(tail+dir*1.7+q*.55,V(1.5,.42,.05),dir,cross(dir,q),.07,FEATH,&q==0?WHT:(dot(q,w)>.5?RED:WHT),V());}
void atlatl(V grip,V dir){dir=norm(dir);C(grip-dir*1.6,grip+dir*8.2,.62,.5,WOOD,WD);C(grip+dir*8.2,grip+dir*8.5+V(0,0,.9),.42,.3,BONE,WHT);D(grip+dir*1.3,dir,1.0,.35,LEATH,RED,V());D(grip+dir*4.8,dir,.85,.4,GOLD,TUR,V());}
void thrower(int f){Walk W=walkOf(f);bool ft=f>4;F lean=f==5?.4f:f==6?-1.7f:f==7?3.0f:f?.7f:0;V hip(f==6?-1.f:f==7?1.2f:0,0,(ft?13.3f:14.4f)+W.bob),chest=hip+V(lean,0,6.6-.1f*fabsf(lean));F tw=f==6?1.6f:f==7?-1.5f:f==5?.7f:0;
 if(ft)legs(hip,f==7?-5.6:-4.4,f==7?5.4:4.2,f==7?1.0:0,0,SK2);else legs(hip,W.r,W.l,W.rl,W.ll,SK2);torso(hip,chest,SK2,false);loin(hip,W.r*.12f,RED);V hd=chest+V(.5+lean*.12f,0,6.3);skull(hd,SK2);hairTop(hd);
 C(hd+V(-1.0,0,2.9),hd+V(-1.5,0,4.6),.95,1.25,HAIR,HR);D(hd+V(-1.15,0,3.3),V(-.3,0,1),1.12,.35,CLOTH,RED,GLD);for(F s:{-1.f,1.f})feather(hd+V(-1.5,s*.4,3.6),V(-.9,s*.65,.75),V(.4,0,1),4.4,.5,s>0?QTZ:RED,WHT);D(hd+V(0,0,.95),V(-.08,0,1),2.58,.32,CLOTH,TUR,GLD);Bx(hd+V(2.2,0,.2),V(.12,1.5,.42),V(1,0,0),V(0,0,1),.16,PAINT,V(.02,.02,.03));
 C(chest+V(1.9,3.0,2.2),chest+V(1.6,-2.5,-4.2),.5,.5,LEATH,V(.2,.1,.05));C(chest+V(-2.0,3.0,2.2),chest+V(-2.0,-2.5,-4.2),.5,.5,LEATH,V(.2,.1,.05)); // the strap of the dart case
 {V q0=chest+V(-3.0,-2.2,-4.8),q1=chest+V(-3.4,1.6,4.2);C(q0,q1,1.35,1.55,JAG,JG);for(int i=0;i<4;i++){V o=q1+V(((i&1)?.5f:-.5f),((i&2)?.5f:-.5f),0);V d=norm(q1-q0);C(o,o+d*2.4,.25,.25,WOOD,WD2);Bx(o+d*3.3,V(1.1,.45,.08),d,V(1,0,0),.08,FEATH,i%2?WHT:RED,V());}}
 V rs=chest+V(-tw,-3.7,1.5),ls=chest+V(tw,3.7,1.5);
 if(!ft){V hR=chest+V(1.2+W.l*.35f,-4.7,-5.2);arm(rs,hR,V(-1,-.6,-.3),SK2,GLD);atlatl(hR,V(.75,-.12,-.35));V hL=chest+V(1.8+W.r*.3f,4.8,-3.8);arm(ls,hL,V(-1,.7,-.4),SK2,GLD);V d=norm(V(.93,.05,.36));dart(hL-d*9,d,18);V d2=norm(V(.93,.09,.33));dart(hL-d2*8.4+V(0,.7,.2),d2,18);}
 else if(f<7){F b=f==6?1:0;V hR=chest+V(-3.6-b*2.8,-5.3,4.8+b*.4);arm(rs,hR,V(-.3,-1,-.5),SK2,GLD);V d=norm(V(1,.13,.14+b*.05f));atlatl(hR,V(-1,-.13,-.02));dart(hR-V(1,.13,0)*8.3+V(0,0,.95),d,24);V hL=chest+V(8.0,3.8,2.4+b);arm(ls,hL,V(0,.6,-1),SK2,GLD);}
 else{V hR=chest+V(8.2,-1.6,2.2);arm(rs,hR,V(0,-1,-.3),SK2,GLD);atlatl(hR,V(.86,.3,.42));V hL=chest+V(-3.0,5.6,-3.2);arm(ls,hL,V(-.8,.5,-.5),SK2,GLD);}}
void horse(int f){F ph=f==0?0:f==1?.0f:f==2?.25f:f==3?.5f:f==4?.75f:.1f;bool go=f>0;F bob=go?sinf(ph*4*M_PI)*.6f:0;V o(0,0,bob);
 E(o+V(-5.4,0,17),V(5.0,4.1,4.7),HORSE,HB);E(o+V(.4,0,16.4),V(7.6,3.95,4.3),HORSE,HB);E(o+V(6.4,0,17.2),V(4.2,3.7,4.7),HORSE,HB);C(o+V(8.0,0,19.0),o+V(13.6,0,26.2),3.3,2.0,HORSE,HB);E(o+V(13.8,0,26.6),V(2.3,1.75,2.1),HORSE,HB);C(o+V(14.4,0,26.4),o+V(19.0,0,22.6),1.75,1.05,HORSE,HB);E(o+V(19.1,0,22.4),V(1.35,1.2,1.2),HORSE,HB*.5);
 for(F s:{-1.f,1.f}){C(o+V(13.1,s*1.0,28.2),o+V(13.3,s*1.35,30.4),.65,.15,HORSE,HB);E(o+V(15.6,s*1.5,26.1),V(.42,.3,.42),OBS,BLK);C(o+V(13.6,s*1.95,25.2),o+V(17.6,s*1.35,22.6),.3,.3,LEATH,RED);C(o+V(17.4,s*1.3,22.8),o+V(5.4,s*2.0,24.6),.2,.2,LEATH,V(.2,.1,.05));}
 for(int i=0;i<9;i++){F t=i/8.f;V p=o+V(13.0,0,28.4)*(1-t)+V(6.8,0,21.6)*t+V(-.9,0,.3);C(p,p+V(-1.6,(i%2?.9f:-.9f),-1.3),.85,.35,HAIR,HR);}
 C(o+V(-10.0,0,19.2),o+V(-12.6,0,17.0),1.0,1.2,HAIR,HR);C(o+V(-12.6,0,17.0),o+V(-13.6-(go?1.6:0),0,9.6),1.25,.5,HAIR,HR);
 for(int q=0;q<4;q++){F s=q%2?1:-1;bool fr=q<2;F p=ph+(fr?0:.5f)+(q%2?.5f:0);F sw=go?sinf(p*2*M_PI)*5.0f:(q==0?.8f:q==3?-.8f:0),li=go?max(0.f,cosf(p*2*M_PI))*2.4f:0;V top=o+V(fr?6.8:-6.4,s*2.2,14.2),ft=V((fr?7.0f:-7.0f)+sw,s*2.3f,.9f+li);V k=joint(top,ft,7.0,7.2,fr?V(1,0,0):V(-1,0,.1));C(top,k,fr?1.9:2.3,1.05,HORSE,HB);C(k,ft,1.0,.8,HORSE,q%3?WHT*.8:HB*.7);C(ft+V(0,0,.3),ft+V(.5,0,-.6),.95,1.15,OBS,V(.05,.04,.03));}
 // woven blanket, feathers in the mane, paint on the shoulder
 Shell(o+V(-.8,0,16.6),V(8.4,4.55,5.0),3.9,-2.6,WEAVE,RED,GLD);for(int i=0;i<3;i++)feather(o+V(13.0,0,28.2),V(-.6+.15f*i,(i-1)*.5f,1),V(1,0,0),4.2,.5,i==1?RED:QTZ,WHT);
 for(F s:{-1.f,1.f}){D(o+V(8.0,s*3.75,17.6),V(.25,s,.12),1.5,.14,PAINT,WHT,V());D(o+V(8.03,s*3.85,17.6),V(.25,s,.12),.95,.16,PAINT,RED,V());for(int i=0;i<4;i++)feather(o+V(-3.6+i*1.9,s*4.5,14.3),V(-.1,s*.05,-1),V(0,s,0),2.8,.55,i%2?GRN:WHT,i%2?GRN:RED);}}
void rider(int f){horse(f);F ph=f<5?(f?(f-1)*.25f:0):.1f;F bob=f?sinf(ph*4*M_PI)*.6f:0;bool ft=f>4;F th=f==6?1.f:f==7?.6f:0;V hip(-.8,0,22.4+bob),chest=hip+V(ft?-.2f+th*2.6f:.4f,0,6.6-th*.5f);
 for(F s:{-1.f,1.f}){V hp=hip+V(.4,s*2.0,-.6),fo=hip+V(2.6,s*5.2,-12.4);V k=joint(hp,fo,7.6,7.2,V(1,s*.35,.2));C(hp,k,2.2,1.5,SKIN,SK);C(k,fo,1.45,.9,SKIN,SK);C(fo+V(-.5,0,-.3),fo+V(2.0,0,-.5),.85,.7,SKIN,SK);D(k+(fo-k)*.62,fo-k,1.45,.9,JAG,JG,V());}
 torso(hip,chest,SK,true);loin(hip,0,RED);collar(chest);V hd=chest+V(.6,0,6.2);skull(hd,SK);
 // a jaguar's head worn as a hood, its pelt down his back
 E(hd+V(-.7,0,1.2),V(3.0,2.9,2.9),JAG,JG);E(hd+V(-1.5,0,-1.6),V(2.0,2.8,3.0),JAG,JG);C(hd+V(1.4,0,2.6),hd+V(3.9,0,2.2),1.9,1.35,JAG,JG);E(hd+V(5.0,0,2.35),V(.55,.7,.5),OBS,BLK);for(F s:{-1.f,1.f}){C(hd+V(-.6,s*1.9,3.3),hd+V(-.9,s*2.5,4.9),.95,.45,JAG,JG);E(hd+V(2.5,s*1.15,3.6),V(.5,.45,.45),OBS,V(.03,.16,.05));C(hd+V(3.9,s*.75,1.4),hd+V(3.95,s*.75,.2),.32,.08,BONE,WHT);}
 Bx(chest+V(-2.9,0,-2.4),V(5.4,3.2,.25),V(-.22,0,-1),V(1,0,0),.35,JAG,JG);C(chest+V(-3.6,0,-7.5),chest+V(-6.6,0,-11.5),.8,.55,JAG,JG);for(int i=0;i<5;i++){F a=(i-2)*.36f;feather(hd+V(-2.4,sinf(a)*1.2,3.2),V(-.95,sinf(a)*.9,1.0*cosf(a)),V(.8,0,.6),6.6-.5f*abs(i-2),.66,i%2?RED:QTZ,i%2?GLD:GRN);}
 V rs=chest+V(ft&&!th?-1.0:0,-3.7,1.5),ls=chest+V(0,3.7,1.5);V hL=chest+V(3.4,4.8,-3.4);arm(ls,hL,V(-.5,1,-.6),SK,GLD);chimalli(hL+V(.6,1.2,.3),V(.5,1,.15),4.4,true);
 V hR,d;if(!ft){hR=chest+V(2.0,-5.6,-1.8);d=norm(V(.32,-.10,1));}else if(f==5){hR=chest+V(-1.6,-6.4,6.6);d=norm(V(-.55,-.15,1));}else if(f==6){hR=chest+V(5.6,-7.4,-1.6);d=norm(V(.93,-.12,-.5));}else{hR=chest+V(3.4,-6.4,-4.2);d=norm(V(.5,-.2,-.85));}
 arm(rs,hR,V(-.5,-1,-.4),SK,GLD);macua(hR,d,ft?V(0,1,0):V(1,0,0));}
V tex(const Pr&o,V p,V n){V c=o.c;switch(o.m){case SKIN:c=c*(.88+.22f*ns(p*.9));break;case HAIR:c=c*(.7+.9f*ns(V(p.x*3,p.y*3,p.z*.6)));break;case CLOTH:{c=c*(.86+.2f*ns(p*1.1));if(o.k==2){F e=o.b.x-dot(p-o.a,o.u);if(e<1.0f)c=o.c2;else if(e<1.5f)c=GLD;}break;}
 case WEAVE:{F z=p.z,x=p.x-o.a.x;F b=fabsf(x);if(b>3.1f)c=GLD;else if(b>2.5f)c=GRN;else{F q=fabsf(fmodf(fabsf(z)*.62f,2.f)-1.f)*2.2f;c=b<q*.95f?(b<q*.45f?TUR:GLD):RED;}c=c*(.85+.2f*ns(p*2));break;}
 case WOOD:{V ax=o.k==0?norm(o.b-o.a):o.u;F u=dot(p-o.a,ax);V r=p-o.a-ax*u;c=c*(.68+.5f*ns(V(r.x*3,r.y*3,r.z*3+u*.25f)));break;}case OBS:break;
 case FEATH:{F v=dot(p-o.a,o.v);c=c*(fabsf(v)<.12f?1.5f:.8f+.35f*ns(p*3));break;}
 case SHIELD:{V q=p-o.a;F v=dot(q,o.v),w=dot(q,o.w),R=sqrtf(v*v+w*w)/o.r,a=atan2f(v,w);if(R>.88f)c=GLD;else if(R>.72f)c=TUR;else if(R>.64f)c=GLD;else{F st=fabsf(fmodf(a/(2*(F)M_PI)*8+16,1.f)-.5f);c=R<.36f+st*.5f?GLD:RED;if(R<.26f)c=GRN;}c=c*(.85+.2f*ns(p*2));break;}
 case JAG:{V q=p*.95f;F s=ns(q),s2=ns(q*2.1f+V(5,3,1));c=c*(.85+.3f*ns(p*.5));if(n.z<-.25f)c=mix(c,WHT,.5);F e=fabsf(s-.60f);if(e<.045f&&s2>.3f)c=V(.03,.018,.01);if(s2>.80f)c=V(.03,.018,.01);break;}
 case HORSE:{F s=ns(p*.17f+V(4.2,1.3,7.7));if(o.c.x>.2f&&s>.60f)c=WHT*.88f;c=c*(.8+.32f*ns(p*.7));break;}default:c=c*(.9+.2f*ns(p));}return c;}
int main(int ac,char**av){string n=av[1],out=av[2];int N=atoi(av[3]);F px=atof(av[4]);int only=ac>5?atoi(av[5]):-1,od=ac>6?atoi(av[6]):0;F ox=ac>7?atof(av[7]):.46f,oy=ac>8?atof(av[8]):.60f;bool ground=ac<=9||atoi(av[9]);int SS=ac>10?atoi(av[10]):3;
 int cols=only>=0?1:8,rows=only>=0?1:16,W=N*cols,H=N*rows;vector<unsigned char>img((size_t)W*H*4);const F e=M_PI/4;
 for(int f=0;f<cols;f++){int fr=only>=0?only:f;cur.clear();if(n=="spear")spearman(fr);if(n=="archer")thrower(fr);if(n=="knight")rider(fr);
  if(n=="icon-atlatl"){V d=norm(V(1,0,.92));atlatl(V(-2.4,0,-4.6),norm(V(-1,0,-.55)));dart(V(-10.6,0,-8.3),d,19);}
  if(n=="icon-spear"){tepoz(V(-16,0,-15.5),norm(V(1,0,1)),37,norm(V(1,0,-1)));}
  F z=1;for(auto&o:cur)z=max(z,o.bc.z+o.br);S s=cur;bool flat=n.substr(0,4)=="icon";
  for(int r=0;r<rows;r++){F th=(only>=0?od:r)*(F)(2*M_PI)/16,c=cosf(th),q=-sinf(th);auto L2=[&](V p){return V(c*p.x+q*p.y,-q*p.x+c*p.y,p.z);};F tilt=flat?0:e;V rt=L2(V(1,0,0)),up=L2(V(0,sinf(tilt),cosf(tilt))),fw=L2(V(0,cosf(tilt),-sinf(tilt)));V Lg=L2(norm(V(-1,1.02,1.0))),Lk=L2(norm(flat?V(-.6,-.9,1):V(-.75,.05,1.0)));
   #pragma omp parallel for schedule(dynamic,2)
   for(int j=0;j<N;j++)for(int i=0;i<N;i++){V col;F al=0;for(int k=0;k<SS*SS;k++){F sx=(i+(k%SS+.5f)/SS-ox*N)/px,sy=-(j+(k/SS+.5f)/SS-oy*N)/px;V o=rt*sx+up*sy-fw*90;F tg=flat?1e9:-o.z/fw.z;F t=hit(s,o,fw,min(tg+1,190.f));if(t>0&&t<tg){V p=o+fw*t;F h=.03;V nn=norm(V(field(s,p+V(h,0,0))-field(s,p-V(h,0,0)),field(s,p+V(0,h,0))-field(s,p-V(0,h,0)),field(s,p+V(0,0,h))-field(s,p-V(0,0,h))));const Pr&O=s[nearest(s,p)];F sh=hit(s,p+nn*.12,Lk,50)>0?.25f:1.f,df=max(0.f,dot(nn,Lk))*sh;F ao=1;for(int g=1;g<4;g++)ao-=(g*.8f-field(s,p+nn*(g*.8f)))*.2f/g;ao=cl(ao,.3f,1);V a=tex(O,p,nn);V li=V(1.38,1.28,1.08)*df+V(.42,.48,.56)*(.62f+.38f*nn.z)*ao;V co=a*li;V hv=norm(Lk-fw);F sp=max(0.f,dot(nn,hv));if(O.m==OBS)co=co+V(.8,.88,1)*powf(sp,24)*.75f*sh;if(O.m==GOLD)co=co+V(1,.9,.6)*powf(sp,26)*.6f*sh;if(O.m==SKIN||O.m==HORSE)co=co+V(1,.85,.7)*powf(sp,14)*.10f*sh;col=col+co;al+=1;}
     else if(ground){V p=o+fw*tg;F ja=(k%SS-(SS-1)*.5f)*.075f,jb=(k/SS-(SS-1)*.5f)*.075f;V Lj=norm(Lg+rt*ja+cross(Lg,rt)*jb);F a=hit(s,p+V(0,0,.05),Lj,z*2.2f)>0?.40f:0;F bx=min(min(i,N-1-i),min(j,N-1-j));a*=cl(bx/7.f);V ctr(0,0,0);a=max(a,.30f*expf(-max(0.f,field(s,p))*.9f));al+=a;}}
    V cc=al>0?col*(1/al):V();auto g=[&](F v){return(unsigned char)(255*powf(cl(v),1/1.95f)+.5f);};unsigned char*Q=&img[((size_t)(r*N+j)*W+f*N+i)*4];Q[0]=g(cc.x);Q[1]=g(cc.y);Q[2]=g(cc.z);Q[3]=(unsigned char)(255*cl(al/(SS*SS)));}}}
 FILE*fo=fopen(out.c_str(),"wb");fwrite(&W,4,1,fo);fwrite(&H,4,1,fo);fwrite(img.data(),1,img.size(),fo);fclose(fo);}
