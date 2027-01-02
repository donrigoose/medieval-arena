// The four home bases, one landmark for each kingdom. Made from props.cpp by art/landmarks/build.py; the models are in models.inc.
// Small ray tracer for battlefield props. Same view and light as the towers: seen from above at 45 degrees, sun from the upper left.
#include <cmath>
#include <vector>
#include <string>
#include <cstdio>
#include <functional>
#include <algorithm>
using namespace std;
struct V{double x,y,z;V(double a=0,double b=0,double c=0):x(a),y(b),z(c){}V operator+(V o)const{return{x+o.x,y+o.y,z+o.z};}V operator-(V o)const{return{x-o.x,y-o.y,z-o.z};}V operator*(double k)const{return{x*k,y*k,z*k};}V operator*(V o)const{return{x*o.x,y*o.y,z*o.z};}};
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}double len(V a){return sqrt(dot(a,a));}V norm(V a){return a*(1/max(1e-9,len(a)));}V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
double cl(double v,double a=0,double b=1){return v<a?a:v>b?b:v;}
double h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.0;}
double ns(V p){int x=floor(p.x),y=floor(p.y),z=floor(p.z);double u=p.x-x,v=p.y-y,w=p.z-z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);auto L=[](double a,double b,double t){return a+(b-a)*t;};
 return L(L(L(h3(x,y,z),h3(x+1,y,z),u),L(h3(x,y+1,z),h3(x+1,y+1,z),u),v),L(L(h3(x,y,z+1),h3(x+1,y,z+1),u),L(h3(x,y+1,z+1),h3(x+1,y+1,z+1),u),v),w);}
double fb(V p){return .55*ns(p)+.3*ns(p*2.1)+.15*ns(p*4.3);}
enum M{WOOD,CUT,IRON,ROPE,STONE,FEATHER,CLOTH,SHIELD,STEEL,HIDE,HAY,GOLD,ASH,LINEN,BRICK,SLATE,ROCK,PLASTER,PLANK};
struct Pr{int k;V a,b;double r,s;int m;V c,c2;double q;}; // k0 capped cone, 1 sphere/ellipsoid, 2 box (axis x=b dir), 3 torus
typedef vector<Pr> S;
double cone(V p,V a,V b,double ra,double rb){double rba=rb-ra,baba=dot(b-a,b-a),papa=dot(p-a,p-a),paba=dot(p-a,b-a)/baba,x=sqrt(max(0.,papa-paba*paba*baba)),cax=max(0.,x-((paba<.5)?ra:rb)),cay=fabs(paba-.5)-.5,k=rba*rba+baba,f=cl((rba*(x-ra)+paba*baba)/k),cbx=x-ra-f*rba,cby=paba-f,s=(cbx<0&&cay<0)?-1:1;return s*sqrt(min(cax*cax+cay*cay*baba,cbx*cbx+cby*cby*baba));}
double box(V q,V b){V d(fabs(q.x)-b.x,fabs(q.y)-b.y,fabs(q.z)-b.z);V m(max(d.x,0.),max(d.y,0.),max(d.z,0.));return len(m)+min(max(d.x,max(d.y,d.z)),0.);}
double prim(const Pr&o,V p){if(o.k==0)return cone(p,o.a,o.b,o.r,o.s);
 if(o.k==1){V q=p-o.a;V e(q.x/o.b.x,q.y/o.b.y,q.z/o.b.z);double k0=len(e),k1=len(V(q.x/(o.b.x*o.b.x),q.y/(o.b.y*o.b.y),q.z/(o.b.z*o.b.z)));return k0*(k0-1)/max(1e-6,k1);}
 if(o.k==2){double c=cos(o.r),s=sin(o.r),c2=cos(o.s),s2=sin(o.s);V q=p-o.a;V w(c*q.x+s*q.y,-s*q.x+c*q.y,q.z);V u(c2*w.x+s2*w.z,w.y,-s2*w.x+c2*w.z);return box(u,o.b);}
 if(o.k==4){double c=cos(o.r),s=sin(o.r);V q=p-o.a;V u(c*q.x+s*q.y,-s*q.x+c*q.y,q.z);double L=sqrt(o.b.x*o.b.x+o.b.z*o.b.z);return max(max((fabs(u.x)*o.b.z+u.z*o.b.x-o.b.x*o.b.z)/L,fabs(u.y)-o.b.y),-u.z);}
 if(o.k==6){double c=cos(o.r),s=sin(o.r);V q=p-o.a;V u(fabs(c*q.x+s*q.y),fabs(-s*q.x+c*q.y),q.z);double h=o.b.z,ix=o.b.x*(1-o.s)/h,iy=o.b.y*(1-(o.q>=0?o.q:o.s))/h;return max(max((u.x+ix*u.z-o.b.x)/sqrt(1+ix*ix),(u.y+iy*u.z-o.b.y)/sqrt(1+iy*iy)),max(-u.z,u.z-h));}
 if(o.k==7){double d=cone(p,o.a,o.b,o.r,o.s);if(d>9)return d*.8-2;V w=p+V(o.q,0,0);double cr=fabs(ns(w*V(.16,.16,.07))-.5);return (d-(fb(w*.11)-.5)*11-(1-min(1.,cr*7))*-1.6-(fabs(ns(w*.3)-.5)-.25)*3)*.55;}
 V n=norm(o.b);V q=p-o.a;double h=dot(q,n);double d=len(q-n*h)-o.r;return sqrt(d*d+h*h)-o.s;}
vector<pair<V,double>> bb;void bounds(const S&s){for(auto&o:s){V c=o.a;double R=0;if(o.k==0||o.k==7){c=(o.a+o.b)*.5;R=len(o.b-o.a)*.5+max(o.r,o.s)+(o.k==7?12:0);}else if(o.k==1)R=max(o.b.x,max(o.b.y,o.b.z));else if(o.k==2)R=len(o.b);else if(o.k==3)R=o.r+o.s;else{c=o.a+V(0,0,o.b.z*.5);R=len(V(o.b.x,o.b.y,o.b.z*.5));}bb.push_back({c,R});}}
struct Bite{V a,b;double r;};vector<Bite> bites;size_t whole=0;int dm=0;V guts(.5,.45,.36); // damage: bites are broken out of the first `whole` pieces; what comes after them is rubble
double field(const S&s,V p,int*id=0){double d=1e9;for(size_t i=0;i<s.size();i++){if(i==whole)for(auto&b:bites){V ba=b.b-b.a,pa=p-b.a;double h=dot(ba,ba)>1e-6?cl(dot(pa,ba)/dot(ba,ba)):0,q=b.r-len(pa-ba*h);if(q<-b.r*.7)continue;q+=((fb(p*.2)-.5)*1.5*b.r*.55+(ns(p*V(.45,.45,.6))-.5)*3.2);q*=.6;if(q>d){d=q;if(id)*id=-1;}}if(len(p-bb[i].first)-bb[i].second>min(d,1e8)&&d<1e8)continue;double e=prim(s[i],p);if(e<d){d=e;if(id)*id=i;}}return d;}
double hit(const S&s,V o,V d,double mx){double t=0;for(int i=0;i<220;i++){double e=field(s,o+d*t);if(e<.012)return t;t+=e*.92;if(t>mx)break;}return -1;}
double bs=1; // size of the bricks
V tex(const Pr&o,V p,V n){double g=fb(p*.9);V c=o.c;
 switch(o.m){
 case BRICK:{double cc=cos(o.r),ss=sin(o.r);V q=p-o.a;double u,v=p.z,H=3.3*bs,W=6.4*bs;if(o.k==0){u=atan2(q.y,q.x)*max(o.r,o.s);}else{V l(cc*q.x+ss*q.y,-ss*q.x+cc*q.y,q.z),m(cc*n.x+ss*n.y,-ss*n.x+cc*n.y,n.z);u=fabs(m.x)>fabs(m.y)?l.y+3:l.x;if(n.z>.75){u=l.x;v=l.y;}if(bs>1&&o.k==6&&o.c2.y==1&&o.c2.z==0)u+=o.c2.x;}
  if(o.k==0&&n.z>.75){u=q.x;v=q.y;}
  int row=floor(v/H);double fu=u/W+(row&1)*.5;int col=floor(fu);double b=h3(col,row,o.k==6&&bs>1?3:(int)(o.a.x*7+o.a.y*3)),gu=(fu-col)*W,gv=v-row*H;c=c*(.8+.34*b);if(b>.86)c=c*V(1.08,.98,.82);c=c*(.82+.32*fb(p*(.7/bs)));if(gu<.42*bs||gv<.42*bs)c=c*.62;c=c*(.93+.14*fb(p*(.09/bs)));break;}
 case SLATE:{V q=p-o.a;double u=fabs(n.x)>fabs(n.y)?q.y:q.x;if(o.k==0)u=atan2(q.y,q.x)*7;double v=p.z*1.25,H=1.9,W=2.5;int row=floor(v/H);double fu=u/W+(row&1)*.5;int col=floor(fu);double b=h3(col,row,5),gv=v-row*H,gu=(fu-col)*W;c=c*(.72+.5*b);if(gv<.4||gu<.26)c=c*.66;c=c*(.88+.2*fb(p*.3));break;}
 case ROCK:{double f=fb(p*V(.33,.33,.12)),st=ns(p*V(.9,.9,.16));c=c*(.45+.75*f)*(.75+.5*st);double g2=cl((n.z-.62)*4)*cl((fb(p*.16+V(5,2,0))-.4)*7);c=c*(1-g2)+V(.20,.27,.09)*(.6+.7*ns(p*1.3))*g2;break;}
 case PLASTER:{c=c*(.86+.18*fb(p*.5));double w=fb(V(p.x*.5,p.y*.5,p.z*.08));if(w>.56)c=c*V(.86,.83,.77);if(ns(p*1.1)>.86)c=c*.8;break;}
 case PLANK:{double f=p.x/3.2;int b=floor(f);c=c*(.78+.35*h3(b,2,9))*(.85+.25*ns(V(p.x*3,p.y*.3,1)));if(f-b<.1)c=c*.55;break;}
 case WOOD:{V ax=norm(o.k==0?o.b-o.a:V(cos(o.r),sin(o.r),0));double u=dot(p-o.a,ax);V r=p-o.a-ax*u;double gr=ns(V(r.x*2.4+7*o.a.x,r.y*2.4+o.a.y,u*.17+r.z*1.4)),fi=ns(V(r.x*7,r.y*7+o.a.x,u*.4));c=c*(.55+.62*gr)*(.8+.4*fi);if(gr<.27)c=c*.62;break;}
 case CUT:c=c*(.85+.3*ns(p*3));break;case IRON:c=c*(.65+.6*g);if(fb(p*1.7)>.6)c=c*.7+V(.36,.17,.07)*.3;break;case STEEL:c=c*(.8+.35*g);break;case ROPE:c=c*(.7+.5*fabs(sin((p.x+p.y+p.z)*4)));break;case STONE:c=c*(.65+.6*fb(p*.8));break;
 case CLOTH:c=c*(.85+.2*ns(p*1.2));break;
 case LINEN:{ // plain canvas: sewn panels, weather stains, and one coloured border
  double sag=1;if(o.k==4){double cc=cos(o.r),ss=sin(o.r);V q=p-o.a;double y=-ss*q.x+cc*q.y;double f=fabs(y/7.5-floor(y/7.5)-.5);if(f>.47)sag=.8;if(p.z<2.6&&fabs(y)<o.b.y-.3)c=o.c2;}
  else{double a=atan2(p.y-o.a.y,p.x-o.a.x)*o.q/(2*M_PI);double f=fabs(a-floor(a)-.5);if(f>.468)sag=.8;V q=p-o.a;double h=p.z-o.a.z,H=o.b.z-o.a.z;if(o.s<o.r*.5){if(h<H*.13)c=o.c2;}else if(h<1.6)c=o.c*.72;}
  c=c*sag*(.84+.22*fb(p*.28))*(.94+.1*ns(p*3.4));if(fb(p*.17+V(3,9,1))>.6)c=c*V(.93,.9,.84);break;}
 case SHIELD:{V nn=norm(o.b-o.a),x=norm(cross(nn,V(.13,.31,.94))),y=cross(nn,x);V q=p-(o.a+o.b)*.5;double u=dot(q,x),v=dot(q,y),R=max(o.r,o.s);if(o.q==1){if(fabs(u)<R*.2||fabs(v)<R*.2)c=o.c2;}else if(o.q==2){if(fabs(u-v)<R*.27||fabs(u+v)<R*.27)c=o.c2;}else if(o.q==3){if(u*v>0)c=o.c2;}if(u*u+v*v>R*R*.76)c=V(.3,.28,.25);c=c*(.72+.4*fb(p*1.1));if(ns(p*V(1.8,6,1.8))>.8)c=c*.55+V(.42,.28,.15)*.35;break;}
 case HIDE:c=c*(.7+.5*fb(p*.6));break;case HAY:c=c*(.55+.8*ns(V(p.x*3,p.y*3,p.z*9)));break;case ASH:c=c*(.5+.8*fb(p*1.3));break;default:c=c*(.85+.25*g);}return c;}
S shade;bool shaded(V p,V d){if(p.x<60||p.x>260)return false;double t=0;for(int i=0;i<160&&t<230;i++){V q=p+d*t;double e=1e9;for(auto&o:shade)e=min(e,prim(o,q));if(e<.05)return true;t+=max(.2,e*.92);}return false;}
S cur;void C(V a,V b,double r,double s,int m,V c){cur.push_back({0,a,b,r,s,m,c,c,0});}void Sp(V a,V e,int m,V c){cur.push_back({1,a,e,0,0,m,c,c,0});}void B(V a,V h,double yaw,double pit,int m,V c){cur.push_back({2,a,h,yaw,pit,m,c,c,0});}void T(V a,V n,double R,double r,int m,V c){cur.push_back({3,a,n,R,r,m,c,c,0});}
const V LOG(.45,.31,.19),LOG2(.52,.38,.24),PALE(.78,.62,.41),FE(.27,.27,.29),ST(.72,.75,.78),RP(.66,.55,.36),RK(.5,.49,.46),FT(.9,.88,.82),DK(.3,.2,.12);
unsigned sd=1;double R(double a,double b){sd=sd*1664525u+1013904223u;return a+(b-a)*((sd>>8)&0xffff)/65535.0;}
void logp(V a,V b,double r,double tip){V d=norm(b-a);C(a,b-d*tip,r,r*.95,WOOD,LOG*R(.85,1.15));C(b-d*tip,b,r*.95,.15,WOOD,PALE*R(.72,.9));}
void arrow(V at,V dir,double L=17,V c=FT){dir=norm(dir);V e=at+dir*L;C(at-dir*1,e,.42,.42,WOOD,LOG2*1.15);V s=norm(cross(dir,V(.3,.8,.2))),t=cross(dir,s);for(V w:{s,t,s*-1}){for(int i=0;i<4;i++){V o=e-dir*(.8+i*1.2);C(o,o+w*(1.5-.12*i)-dir*1.0,.36,.2,FEATHER,c);}}}
void wheel(V c,V ax,double r){T(c,ax,r,1.0,WOOD,LOG);T(c,ax,r+.7,.55,IRON,FE);ax=norm(ax);V u=norm(cross(ax,V(0,0,1))),v=cross(ax,u);for(int i=0;i<8;i++){double a=i*M_PI/4+.2;C(c,c+u*(cos(a)*r)+v*(sin(a)*r),.6,.6,WOOD,LOG2);}C(c-ax*1.8,c+ax*1.8,1.8,1.5,WOOD,DK);}
void shield(V at,V n,double r,V a,V b,int kind){n=norm(n);cur.push_back({0,at,at+n*1.1,r,r*.93,SHIELD,a,b,(double)kind});Sp(at+n*1.3,V(r*.24,r*.24,r*.24),STEEL,ST);}
void pav(V o,double r,double wall,double roof,V a,V trim,int st){cur.push_back({0,o,o+V(0,0,wall),r*.97,r*.93,LINEN,a,trim,(double)st});cur.push_back({0,o+V(0,0,wall-.6),o+V(0,0,wall+roof),r*1.1,.8,LINEN,a,trim,(double)st});
 V t=o+V(0,0,wall+roof);C(t-V(0,0,1),t+V(0,0,13),.6,.45,WOOD,LOG2);B(t+V(5.2,0,10.2),V(4.8,.35,2.3),.12,0,CLOTH,trim);
 for(int i=0;i<10;i++){double q=i*M_PI/5+.3;V e=o+V(cos(q)*r*1.6,sin(q)*r*1.6,0);C(o+V(cos(q)*r*1.08,sin(q)*r*1.08,wall),e,.2,.2,ROPE,RP);C(e,e+V(cos(q)*.8,sin(q)*.8,2.6),.5,.4,WOOD,LOG);}
 C(o+V(0,-r*.98,0),o+V(0,-r*.95,wall*.9),r*.24,.4,HIDE,V(.09,.07,.06));}
void ridge(V o,double yaw,double w,double l,double h,V a,V trim){cur.push_back({4,o,V(w,l,h),yaw,0,LINEN,a,trim,0});double c=cos(yaw),q=sin(yaw);auto L=[&](double x,double y,double z){return o+V(c*x-q*y,q*x+c*y,z);};
 C(L(0,-l-1.5,h+.2),L(0,l+1.5,h+.2),.7,.7,WOOD,LOG2);C(L(0,-l-.6,0),L(0,-l-.6,h+3.5),.7,.6,WOOD,LOG2);
 C(L(0,-l+.1,0),L(0,-l+.35,h*.8),w*.36,.3,HIDE,V(.09,.07,.06));
 for(double s:{-1.,1.})for(double y:{-.9,0.,.9}){V e=L(s*w*1.45,l*y,0);C(L(s*w*.8,l*y,h*.2),e,.2,.2,ROPE,RP);C(e,e+V(0,0,2.4),.45,.4,WOOD,LOG);}}
int main(int ac,char**av){string n=av[1];double x0=atof(av[2]),y0=atof(av[3]),x1=atof(av[4]),y1=atof(av[5]);double px=ac>6?atof(av[6]):3;int SS=ac>7?atoi(av[7]):3;sd=17;
vector<string> jobs{n};bool wall=n.substr(0,4)=="wall";if(wall)jobs={"ming",n};
 for(string n:jobs){
#include "models.inc"
#include "campaign.inc"
  if(wall&&n=="ming"){for(Pr o:cur)if(!(fabs(o.a.x)>=36&&o.a.z<=24.5)){double k=1.75;o.a=o.a*k;if(o.k!=3)o.b=o.b*k;if(o.k==0||o.k==3||o.k==7){o.r*=k;o.s*=k;}shade.push_back(o);}cur.clear();} // the fort itself is drawn by the game; here it only throws its shadow on the wall
  else{
   if(wall){S k;for(auto&o:cur){V c=o.k==0?(o.a+o.b)*.5:o.a;double w=o.k==0?fabs(o.a.x-o.b.x)*.5:o.k==2||o.k==6?hypot(o.b.x,o.b.y):0;if(c.x+w>x0-95&&c.x-w<x1+45)k.push_back(o);}cur=k;} // the long wall is rendered a slice at a time
   if(n=="city"||n=="orleans"||n=="reims"||n=="troyes"||n=="chalons"||n=="patay"||n.substr(0,7)=="outwork"){S k;for(auto&o:cur){V c=(o.k==0||o.k==7)?(o.a+o.b)*.5:o.a;double w=(o.k==0||o.k==7)?fabs(o.a.x-o.b.x)*.5+max(o.r,o.s)+4:o.k==2||o.k==6?hypot(o.b.x,o.b.y):o.k==4?hypot(o.b.x,o.b.y):o.k==1?o.b.x:o.r+o.s;if(c.x+w>x0-130&&c.x-w<x1+12)k.push_back(o);}cur=k;} // a slice of the city needs only what stands in it or can throw a shadow on it
   dm=ac>8?atoi(av[8]):0;whole=cur.size();
#include "damage.inc"
  }
 }
 bounds(cur);
 int W=(int)((x1-x0)*px),Hh=(int)((y1-y0)*px);vector<unsigned char>out(W*Hh*4);double e=M_PI/4;V rt(1,0,0),up(0,sin(e),cos(e)),fw(0,cos(e),-sin(e));V L=norm(V(-.82,.5,.95));
 #pragma omp parallel for schedule(dynamic,4)
 for(int j=0;j<Hh;j++)for(int i=0;i<W;i++){V c;double a=0;for(int k=0;k<SS*SS;k++){double sx=x0+(i+(k%SS+.5)/SS)/px,sy=-(y0+(j+(k/SS+.5)/SS)/px);V o=rt*sx+up*sy-fw*340;double t=hit(cur,o,fw,700);double tg=-o.z/fw.z;if(t>0&&t<tg){V p=o+fw*t;int id=0;field(cur,p,&id);double h=.02;V n=norm(V(field(cur,p+V(h,0,0))-field(cur,p-V(h,0,0)),field(cur,p+V(0,h,0))-field(cur,p-V(0,h,0)),field(cur,p+V(0,0,h))-field(cur,p-V(0,0,h))));double sh=hit(cur,p+n*.12,L,190)>0||(!shade.empty()&&shaded(p+n*.12,L))?0:!shade.empty()&&p.x>0?cl((p.x-98)/42):1,df=max(0.,dot(n,L))*sh;double ao=1;for(int q=1;q<4;q++)ao-=(q*1.1-field(cur,p+n*(q*1.1)))*.16/q;ao=cl(ao*(p.z<3?.72+.093*p.z:1),.25,1);static const Pr cut{0,V(),V(),0,0,ROCK,V(),V(),0};const Pr&O=id<0?cut:cur[id];V al;if(id<0){al=guts*(.45+.75*fb(p*.45))*(.7+.55*ns(p*V(.8,.8,1.1)));}else{al=tex(O,p,n);if(dm&&(size_t)id<whole&&(O.m==BRICK||O.m==PLASTER||O.m==SLATE)){double cr=fabs(ns(p*V(.13,.13,.1)+V(4,1,7))-.5);if(cr<(dm>1?.02:.011))al=al*.42;al=al*(dm>1?.42+.62*fb(p*.06):.8+.3*fb(p*.06));}}V li=V(1.28,1.18,.98)*df+V(.4,.47,.56)*(.62+.38*n.z)*ao*.92+V(.12,.13,.05)*(1-n.z)*.5*ao;V co=al*li;if(O.m==IRON||O.m==STEEL||O.m==GOLD){V hv=norm(L-fw);double s=pow(max(0.,dot(n,hv)),O.m==IRON?18:42)*sh;co=co+V(1,.97,.9)*s*(O.m==IRON?.28:.75);}c=c+co;a+=1;}
   else{V p=o+fw*tg;double s=hit(cur,p+V(0,0,.05),L,210)>0?.5:0,d=field(cur,p);s=max(s,.32*exp(-max(0.,d)*.42));c=c+V(.07,.085,.045)*s;a+=s;}}
  if(a>0){c=c*(1/a);a/=SS*SS;}auto g=[&](double v){return (unsigned char)(255*pow(cl(v),1/1.9));};unsigned char*q=&out[(j*W+i)*4];q[0]=g(c.x);q[1]=g(c.y);q[2]=g(c.z);q[3]=(unsigned char)(255*cl(a));}
 FILE*f=fopen((n+".rgba").c_str(),"wb");fwrite(&W,4,1,f);fwrite(&Hh,4,1,f);fwrite(out.data(),1,out.size(),f);fclose(f);}
