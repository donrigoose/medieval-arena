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
enum M{WOOD,CUT,IRON,ROPE,STONE,FEATHER,CLOTH,SHIELD,STEEL,HIDE,HAY,GOLD,ASH,LINEN};
struct Pr{int k;V a,b;double r,s;int m;V c,c2;double q;}; // k0 capped cone, 1 sphere/ellipsoid, 2 box (axis x=b dir), 3 torus
typedef vector<Pr> S;
double cone(V p,V a,V b,double ra,double rb){double rba=rb-ra,baba=dot(b-a,b-a),papa=dot(p-a,p-a),paba=dot(p-a,b-a)/baba,x=sqrt(max(0.,papa-paba*paba*baba)),cax=max(0.,x-((paba<.5)?ra:rb)),cay=fabs(paba-.5)-.5,k=rba*rba+baba,f=cl((rba*(x-ra)+paba*baba)/k),cbx=x-ra-f*rba,cby=paba-f,s=(cbx<0&&cay<0)?-1:1;return s*sqrt(min(cax*cax+cay*cay*baba,cbx*cbx+cby*cby*baba));}
double box(V q,V b){V d(fabs(q.x)-b.x,fabs(q.y)-b.y,fabs(q.z)-b.z);V m(max(d.x,0.),max(d.y,0.),max(d.z,0.));return len(m)+min(max(d.x,max(d.y,d.z)),0.);}
double prim(const Pr&o,V p){if(o.k==0)return cone(p,o.a,o.b,o.r,o.s);
 if(o.k==1){V q=p-o.a;V e(q.x/o.b.x,q.y/o.b.y,q.z/o.b.z);double k0=len(e),k1=len(V(q.x/(o.b.x*o.b.x),q.y/(o.b.y*o.b.y),q.z/(o.b.z*o.b.z)));return k0*(k0-1)/max(1e-6,k1);}
 if(o.k==2){double c=cos(o.r),s=sin(o.r),c2=cos(o.s),s2=sin(o.s);V q=p-o.a;V w(c*q.x+s*q.y,-s*q.x+c*q.y,q.z);V u(c2*w.x+s2*w.z,w.y,-s2*w.x+c2*w.z);return box(u,o.b);}
 if(o.k==4){double c=cos(o.r),s=sin(o.r);V q=p-o.a;V u(c*q.x+s*q.y,-s*q.x+c*q.y,q.z);double L=sqrt(o.b.x*o.b.x+o.b.z*o.b.z);return max(max((fabs(u.x)*o.b.z+u.z*o.b.x-o.b.x*o.b.z)/L,fabs(u.y)-o.b.y),-u.z);}
 V n=norm(o.b);V q=p-o.a;double h=dot(q,n);double d=len(q-n*h)-o.r;return sqrt(d*d+h*h)-o.s;}
vector<V> BC;vector<double> BR; // a ball round each piece (barricades only), to skip the far ones
double field(const S&s,V p,int*id=0){double d=1e9;for(size_t i=0;i<s.size();i++){if(!BR.empty()){V q=p-BC[i];double m=d+BR[i];if(dot(q,q)>m*m)continue;}double e=prim(s[i],p);if(e<d){d=e;if(id)*id=i;}}return d;}
double hit(const S&s,V o,V d,double mx){double t=0;for(int i=0;i<130;i++){double e=field(s,o+d*t);if(e<.012)return t;t+=e*.92;if(t>mx)break;}return -1;}
V tex(const Pr&o,V p,V n){double g=fb(p*.9);V c=o.c;
 switch(o.m){case WOOD:{V ax=norm(o.k==0?o.b-o.a:V(cos(o.r),sin(o.r),0));double u=dot(p-o.a,ax);V r=p-o.a-ax*u;double gr=ns(V(r.x*2.4+7*o.a.x,r.y*2.4+o.a.y,u*.17+r.z*1.4)),fi=ns(V(r.x*7,r.y*7+o.a.x,u*.4));c=c*(.55+.62*gr)*(.8+.4*fi);if(gr<.27)c=c*.62;break;}
 case CUT:c=c*(.85+.3*ns(p*3));break;case IRON:c=c*(.65+.6*g);if(fb(p*1.7)>.6)c=c*.7+V(.36,.17,.07)*.3;break;case STEEL:c=c*(.8+.35*g);break;case ROPE:c=c*(.7+.5*fabs(sin((p.x+p.y+p.z)*4)));break;case STONE:c=c*(.65+.6*fb(p*.8));break;
 case CLOTH:c=c*(.85+.2*ns(p*1.2));break;
 case LINEN:{ // plain canvas: sewn panels, weather stains, and one coloured border
  double sag=1;if(o.k==4){double cc=cos(o.r),ss=sin(o.r);V q=p-o.a;double y=-ss*q.x+cc*q.y;double f=fabs(y/7.5-floor(y/7.5)-.5);if(f>.47)sag=.8;if(p.z<2.6&&fabs(y)<o.b.y-.3)c=o.c2;}
  else{double a=atan2(p.y-o.a.y,p.x-o.a.x)*o.q/(2*M_PI);double f=fabs(a-floor(a)-.5);if(f>.468)sag=.8;V q=p-o.a;double h=p.z-o.a.z,H=o.b.z-o.a.z;if(o.s<o.r*.5){if(h<H*.13)c=o.c2;}else if(h<1.6)c=o.c*.72;}
  c=c*sag*(.84+.22*fb(p*.28))*(.94+.1*ns(p*3.4));if(fb(p*.17+V(3,9,1))>.6)c=c*V(.93,.9,.84);break;}
 case SHIELD:{V nn=norm(o.b-o.a),x=norm(cross(nn,V(.13,.31,.94))),y=cross(nn,x);V q=p-(o.a+o.b)*.5;double u=dot(q,x),v=dot(q,y),R=max(o.r,o.s);if(o.q==1){if(fabs(u)<R*.2||fabs(v)<R*.2)c=o.c2;}else if(o.q==2){if(fabs(u-v)<R*.27||fabs(u+v)<R*.27)c=o.c2;}else if(o.q==3){if(u*v>0)c=o.c2;}if(u*u+v*v>R*R*.76)c=V(.3,.28,.25);c=c*(.72+.4*fb(p*1.1));if(ns(p*V(1.8,6,1.8))>.8)c=c*.55+V(.42,.28,.15)*.35;break;}
 case HIDE:c=c*(.7+.5*fb(p*.6));break;case HAY:c=c*(.55+.8*ns(V(p.x*3,p.y*3,p.z*9)));break;case ASH:c=c*(.5+.8*fb(p*1.3));break;default:c=c*(.85+.25*g);}return c;}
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
int main(int ac,char**av){string n=av[1];double x0=atof(av[2]),y0=atof(av[3]),x1=atof(av[4]),y1=atof(av[5]);double px=3;sd=17;
 V blue(.13,.25,.62),gold(.88,.68,.2),red(.68,.11,.1),wh(.9,.87,.79),sky(.32,.62,.86);
 if(n=="palisade"){for(int i=0;i<9;i++){double x=-36+i*9;logp(V(x,R(-.6,.6),-2),V(x+R(-1.2,1.2),R(-1,1),R(37,44)),R(4.2,4.9),8);}for(double z:{13.,27.}){C(V(-41,5,z),V(41,5,z+R(-1,1)),1.7,1.7,WOOD,LOG2);for(int i=0;i<9;i++)T(V(-36+i*9,1.5,z),V(0,0,1),4.9,.6,ROPE,RP);}}
 if(n=="palisade2"){sd=91;for(int i=0;i<9;i++){double x=-36+i*9;double h=i==6?22:R(35,45);logp(V(x,R(-.8,.8),-2),V(x+R(-1.8,1.8),R(-1.5,1.5),h),R(4.1,5),i==6?1.5:8);}for(double z:{13.,27.}){C(V(-41,5,z),V(41,5,z+R(-1.5,1.5)),1.7,1.7,WOOD,LOG2);}arrow(V(-14,-4.5,21),V(-.25,-1,.45),15);arrow(V(9,-4.5,16),V(.2,-1,.35),15);arrow(V(24,-4,27),V(.1,-1,.6),14);shield(V(-28,-6.5,8),V(0,-1,.35),7.5,LOG2,DK,3);}
 if(n=="stakes"){C(V(-34,0,9),V(34,0,9),2.1,2.1,WOOD,LOG);for(int i=0;i<7;i++){double x=-30+i*10;double s=i%2?1:-1;logp(V(x,s*13,0),V(x+R(-2,2),-s*11,21),1.7,6);T(V(x,0,9.8),V(1,0,0),2.7,.55,ROPE,RP);}}
 if(n=="spikes"){for(int i=0;i<6;i++){double x=-26+i*10.5+R(-1.5,1.5);logp(V(x,6,-1),V(x+R(-3,3),-9+R(-2,2),R(16,21)),1.9,7);}Sp(V(0,6,-3),V(33,7,5.4),STONE,V(.42,.33,.22));}
 if(n=="torch"){C(V(0,0,-1),V(0,0,34),1.35,1.05,WOOD,LOG);for(int i=0;i<6;i++){double a=i*M_PI/3;C(V(0,0,32),V(cos(a)*3.4,sin(a)*3.4,38),.4,.4,IRON,FE);}T(V(0,0,34.5),V(0,0,1),2.1,.45,IRON,FE);T(V(0,0,38),V(0,0,1),3.4,.5,IRON,FE);Sp(V(0,0,35.5),V(2.5,2.5,3),ASH,V(.16,.1,.06));Sp(V(0,0,-1.4),V(4.5,4.5,2.8),STONE,RK*.8);}
 if(n=="brazier"){for(int i=0;i<3;i++){double a=i*2*M_PI/3+.5;C(V(cos(a)*6,sin(a)*6,0),V(-cos(a)*2,-sin(a)*2,17),.7,.7,IRON,FE);}C(V(0,0,12),V(0,0,17),3.5,6.2,IRON,FE*.9);T(V(0,0,17),V(0,0,1),6.2,.8,IRON,FE);Sp(V(0,0,16.5),V(5.4,5.4,2.2),ASH,V(.17,.1,.06));}
 if(n=="arrowA")arrow(V(0,0,0),V(-.5,-.25,1));if(n=="arrowB")arrow(V(0,0,0),V(.55,-.1,1));if(n=="arrowC")arrow(V(0,0,0),V(.12,.55,.95));if(n=="arrowD")arrow(V(0,0,0),V(-.15,-.65,.9));
 if(n=="volley"){sd=5;for(int i=0;i<8;i++)arrow(V(R(-24,24),R(-17,17),0),V(-.42+R(-.13,.13),-.2+R(-.1,.1),1),R(14,18));}
 if(n=="volley2"){sd=44;for(int i=0;i<6;i++)arrow(V(R(-20,20),R(-14,14),0),V(.45+R(-.13,.13),.25+R(-.1,.1),1),R(14,18));arrow(V(5,-8,.6),V(1,.3,.02),16);}
 V cs[3][2]={{blue,gold},{wh,red},{sky,wh}};int kd[3]={3,1,2};const char*cn[3]={"french","english","scottish"};for(int i=0;i<3;i++){if(n==string("shield-")+cn[i])shield(V(0,0,1.2),V(.22,-.12,1),8.5,cs[i][0],cs[i][1],kd[i]);if(n==string("tent-")+cn[i]){V tr[3]={V(.12,.2,.5),V(.55,.09,.09),V(.25,.48,.68)};pav(V(0,0,0),18,13,25,V(.83,.77,.64),tr[i],14);}}
 if(n=="tent-ming"){V tr(.80,.50,.04);pav(V(0,0,0),18,14,17,V(.80,.73,.60),tr,16);T(V(0,0,14),V(0,0,1),19.4,.8,CLOTH,V(.55,.06,.04));Sp(V(0,0,31.4),V(1.8,1.8,1.8),GOLD,V(.88,.62,.16));}
 if(n=="shield-ming"){V nn=norm(V(.22,-.12,1));V at(0,0,1.2);V u=norm(cross(nn,V(0,1,0)));shield(at,nn,8.5,V(.66,.46,.18),V(.55,.06,.04),0);for(double q:{2.6,4.6,6.4})T(at+nn*1.1,nn,q,.42,ROPE,V(.74,.53,.22));T(at+nn*.9,nn,8.1,.55,CLOTH,V(.55,.06,.04));}
 if(n=="tent-aztec"){ // a round hut: white plaster, a red and green band, and a steep thatched roof
  V W(.86,.81,.68);C(V(0,0,0),V(0,0,14),17,16.6,STONE,W);T(V(0,0,2.4),V(0,0,1),17,.7,CLOTH,V(.5,.06,.05));T(V(0,0,12),V(0,0,1),16.9,.8,CLOTH,V(.04,.33,.12));for(int i=0;i<16;i++){double a=i*M_PI/8+.1;B(V(cos(a)*16.9,sin(a)*16.9,7.4),V(.45,1.7,1.7),a,0,CLOTH,i%2?V(.5,.06,.05):V(.8,.55,.14));}
  C(V(0,-15.2,0),V(0,-15.0,10.5),4.4,3.4,HIDE,V(.07,.05,.04));C(V(0,0,12.4),V(0,0,34),21.5,2.2,HAY,V(.62,.45,.19));C(V(0,0,20.5),V(0,0,37),14.2,1.4,HAY,V(.70,.52,.23));T(V(0,0,20.3),V(0,0,1),14.2,.6,ROPE,V(.42,.3,.15));T(V(0,0,33),V(0,0,1),3.9,.8,CLOTH,V(.5,.06,.05));
  for(int i=0;i<5;i++){double a=(i-2)*.42;C(V(0,0,36),V(sin(a)*7,.6,36+cos(a)*10),.9,.35,FEATHER,i%2?V(.5,.06,.05):V(.04,.36,.14));}
  C(V(-26,-6,0),V(-26,-6,20),.7,.6,WOOD,LOG2);B(V(-22.4,-6,15.5),V(3.2,.35,4),.1,0,CLOTH,V(.05,.34,.13));}
 if(n=="shield-aztec"){V nn=norm(V(.22,-.12,1));V at(0,0,1.4);shield(at,nn,8,V(.52,.06,.05),V(.86,.62,.16),2);T(at+nn*1.1,nn,5,.45,GOLD,V(.05,.42,.42));for(int i=0;i<7;i++){double a=-1.57+(i-3)*.27;V d(cos(a),sin(a),0);C(at+d*7.6,at+d*13.2+V(0,0,-.8),1.0,.5,FEATHER,i%3==0?V(.04,.34,.12):i%3==1?V(.85,.8,.7):V(.52,.06,.05));}}
 if(n=="tent"){ridge(V(0,0,0),.42,12,17,17,V(.77,.7,.56),V(.5,.42,.3));}
 if(n=="sword"){V d=norm(V(-.25,-.2,1));C(V(0,0,-1),d*15,.55,.95,STEEL,ST);C(d*15-V(4,1,-.6),d*15+V(4,1,-.6),.75,.75,GOLD,V(.6,.47,.2));C(d*15,d*20,.75,.7,WOOD,DK);Sp(d*21,V(1.3,1.3,1.3),GOLD,V(.7,.55,.22));}
 if(n=="helmet"){Sp(V(0,0,2),V(4.6,4.3,5.6),STEEL,ST*.85);T(V(0,0,2.3),V(.1,-.2,1),4.9,.8,STEEL,ST*.8);C(V(0,-4.1,5),V(0,-5,-1),.8,.7,STEEL,ST*.7);}
 if(n=="barrel"){for(double x:{0.,14.}){double y=x?-6:0;C(V(x,y,0),V(x,y,7.5),5.2,6.4,WOOD,LOG2);C(V(x,y,7.5),V(x,y,15),6.4,5.2,WOOD,LOG2);for(double z:{2.4,12.6})C(V(x,y,z-.7),V(x,y,z+.7),6.05,6.05,IRON,FE);C(V(x,y,14.5),V(x,y,15.3),4.6,4.6,CUT,PALE*.8);}}
 if(n=="cart"){B(V(0,0,11),V(19,9.5,.9),.25,0,WOOD,LOG2);for(double s:{-1.,1.}){double c=cos(.25),q=sin(.25);V o(-q*s*9.5,c*s*9.5,15);B(o,V(19,.7,3.6),.25,0,WOOD,LOG);wheel(V(-q*s*12-2*c,c*s*12-2*q,9),V(-q,c,0),9);}C(V(18,4.6,10),V(40,10,2),.9,.8,WOOD,LOG);C(V(18,-1,10),V(41,3,2),.9,.8,WOOD,LOG);for(int i=0;i<6;i++)Sp(V(R(-13,12),R(-5,6),14),V(R(5,7),R(4,6),R(3.5,5)),HAY,V(.78,.62,.28));}
 if(n=="fire"){for(int i=0;i<10;i++){double a=i*M_PI/5;Sp(V(cos(a)*9,sin(a)*9,.6),V(R(2.2,3),R(2,2.7),R(1.8,2.5)),STONE,RK*R(.7,1));}for(int i=0;i<5;i++){double a=i*2*M_PI/5+.3;C(V(cos(a)*7,sin(a)*7,.8),V(-cos(a)*1.5,-sin(a)*1.5,6.5),1.35,1.1,WOOD,DK*.75);}Sp(V(0,0,0),V(7,7,1.2),ASH,V(.12,.1,.09));}
 if(n=="catapult"){for(double s:{-1.,1.}){C(V(-24,s*8,5),V(24,s*8,5),1.9,1.9,WOOD,LOG);C(V(-3,s*8,5),V(1,s*8,30),1.6,1.5,WOOD,LOG2);C(V(17,s*8,5),V(1,s*8,29),1.4,1.4,WOOD,LOG2);for(double x:{-18.,18.})wheel(V(x,s*11,6),V(0,1,0),6);}C(V(-18,-9,5),V(-18,9,5),1.5,1.5,WOOD,LOG);C(V(18,-9,5),V(18,9,5),1.5,1.5,WOOD,LOG);C(V(1,-10,29),V(1,10,29),2,2,WOOD,LOG);C(V(-4,-9,8),V(-4,9,8),2.8,2.8,ROPE,RP);C(V(-4,0,8),V(-31,0,20),1.8,1.5,WOOD,LOG2);C(V(-31,0,20),V(-32,0,24),3,5,WOOD,DK);Sp(V(-32,0,25),V(4,4,4),STONE,RK);}
 if(n=="stones"){for(int i=0;i<7;i++)Sp(V(R(-8,8),R(-6,6),i<5?3:7.5),V(3.8,3.8,3.8),STONE,RK*R(.8,1.05));}
 if(n.rfind("bar",0)==0){ // a barricade: sharpened logs lashed to a rail and pointed at the enemy, on a low bank of earth. ax,ay: half its length on the map; ox,oy: where the enemy comes from
  double ax=atof(av[6]),ay=atof(av[7]),ox=atof(av[8]),oy=atof(av[9]);V A(ax,-ay/.70711,0),O=norm(V(ox,-oy/.70711,0));double L=len(A);V u=A*(1/L);O=norm(O-u*dot(O,u));sd=(unsigned)(fabs(ax)*31+fabs(ay)*57+ox*13+oy*7+99);for(int i=0;i<9;i++)R(0,1);V Z(0,0,1);
  for(double t=-L+2;t<=L-1;t+=6.5)Sp(u*(t+R(-1,1))+O*R(-1.5,2.5)+Z*-1.8,V(R(6,8.5),R(6,8.5),R(3.4,4.8)),STONE,V(.36,.275,.18)*R(.85,1.12));
  for(double t=-L;t<L-.1;){double e=min(L,t+R(52,64));if(L-e<18)e=L;C(u*(t-2)+O*1.5+Z*(11.6+R(-.5,.5)),u*(e+2)+O*1.5+Z*(11.6+R(-.5,.5)),2.0,1.8,WOOD,LOG2);t=e;}
  int k=0;for(double t=-L+2.5;t<=L-2;t+=R(6.2,7.6),k++){V b=u*(t+R(-.8,.8));bool up=k%4==2;double f=up?R(5,8):R(13,17),z=up?R(25,30):R(19,24);logp(b-O*(up?1.5:R(6,8))-Z*1.5,b+O*f+u*R(-1.6,1.6)+Z*z,R(1.75,2.25),6.5);if(k%2==0)T(b+O*1.7+Z*11.6,u,2.5,.6,ROPE,RP);}
  for(double t=-L+9;t<=L-6;t+=27)C(u*t-O*13-Z,u*(t+1)+O*1+Z*12.5,1.6,1.4,WOOD,LOG);}
 #include "camps.inc"
 if(n.rfind("bar",0)==0&&ac>6)for(auto&o:cur){if(o.k==0){BC.push_back((o.a+o.b)*.5);BR.push_back(len(o.a-o.b)*.5+max(o.r,o.s));}else if(o.k==1){BC.push_back(o.a);BR.push_back(max(o.b.x,max(o.b.y,o.b.z)));}else{BC.push_back(o.a);BR.push_back(o.r+o.s);}}
 int W=(int)((x1-x0)*px),Hh=(int)((y1-y0)*px);vector<unsigned char>out(W*Hh*4);double e=M_PI/4;V rt(1,0,0),up(0,sin(e),cos(e)),fw(0,cos(e),-sin(e));V L=norm(V(-.82,.5,.95));
 #pragma omp parallel for schedule(dynamic,4)
 for(int j=0;j<Hh;j++)for(int i=0;i<W;i++){V c;double a=0;for(int k=0;k<9;k++){double sx=x0+(i+(k%3+.5)/3)/px,sy=-(y0+(j+(k/3+.5)/3)/px);V o=rt*sx+up*sy-fw*160;double t=hit(cur,o,fw,340);double tg=-o.z/fw.z;if(t>0&&t<tg){V p=o+fw*t;int id=0;field(cur,p,&id);double h=.02;V n=norm(V(field(cur,p+V(h,0,0))-field(cur,p-V(h,0,0)),field(cur,p+V(0,h,0))-field(cur,p-V(0,h,0)),field(cur,p+V(0,0,h))-field(cur,p-V(0,0,h))));double sh=hit(cur,p+n*.08,L,120)>0?0:1,df=max(0.,dot(n,L))*sh;double ao=1;for(int q=1;q<4;q++)ao-=(q*1.1-field(cur,p+n*(q*1.1)))*.16/q;ao=cl(ao*(p.z<3?.72+.093*p.z:1),.25,1);const Pr&O=cur[id];V al=tex(O,p,n);V li=V(1.28,1.18,.98)*df+V(.4,.47,.56)*(.62+.38*n.z)*ao*.92+V(.12,.13,.05)*(1-n.z)*.5*ao;V co=al*li;if(O.m==IRON||O.m==STEEL||O.m==GOLD){V hv=norm(L-fw);double s=pow(max(0.,dot(n,hv)),O.m==IRON?18:42)*sh;co=co+V(1,.97,.9)*s*(O.m==IRON?.28:.75);}c=c+co;a+=1;}
   else{V p=o+fw*tg;double s=hit(cur,p+V(0,0,.05),L,140)>0?.5:0,d=field(cur,p);s=max(s,.32*exp(-max(0.,d)*.42));c=c+V(.07,.085,.045)*s;a+=s;}}
  if(a>0){c=c*(1/a);a/=9;}auto g=[&](double v){return (unsigned char)(255*pow(cl(v),1/1.9));};unsigned char*q=&out[(j*W+i)*4];q[0]=g(c.x);q[1]=g(c.y);q[2]=g(c.z);q[3]=(unsigned char)(255*cl(a));}
 FILE*f=fopen((n+".rgba").c_str(),"wb");fwrite(&W,4,1,f);fwrite(&Hh,4,1,f);fwrite(out.data(),1,out.size(),f);fclose(f);}
