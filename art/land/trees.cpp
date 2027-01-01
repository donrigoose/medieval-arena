// Trees for the battlefield, in the same view as the castles and soldiers: 45 degrees from the south, sun at the upper left.
// Each is a trunk, branches and thousands of single leaves. trees NAME SEED KIND(0 broadleaf, 1 spruce, 2 bush, 3 pine) HEIGHT WIDTH HUE PX  ->  NAME.rgba and NAME.sh (the shadow on the ground)
#include <cmath>
#include <vector>
#include <string>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
struct V{float x,y,z;V operator+(V o)const{return{x+o.x,y+o.y,z+o.z};}V operator-(V o)const{return{x-o.x,y-o.y,z-o.z};}V operator*(float k)const{return{x*k,y*k,z*k};}};
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}float len(V a){return sqrtf(dot(a,a));}V nrm(V a){return a*(1/max(1e-6f,len(a)));}V crs(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
unsigned long long sd=1;float U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>20&0xffffff)/16777216.f;}float R(float a,float b){return a+(b-a)*U();}
V dir(){float z=R(-1,1),a=R(0,6.2832f),r=sqrtf(1-z*z);return{r*cosf(a),r*sinf(a),z};}float cl(float v,float a=0,float b=1){return v<a?a:v>b?b:v;}
struct Q{V p,n,c;float r,asp,ang,ao;int leaf;};vector<Q> q; // x right, y north, z up
void stick(V a,V b,float ra,float rb,V c){float L=len(b-a);int m=max(2,(int)(L/.25f));V ax=nrm(b-a),u=nrm(crs(ax,V{.3f,.9f,.1f})),w=crs(ax,u);for(int i=0;i<=m;i++){float t=(float)i/m,r=ra+(rb-ra)*t;int k=max(6,(int)(r*22));for(int j=0;j<k;j++){float g=R(0,6.2832f);V n=u*cosf(g)+w*sinf(g);float bark=.62f+.5f*fabsf(sinf(g*7+t*3))*R(.7f,1.1f);q.push_back({a+(b-a)*t+n*r,n,c*bark,.34f,1,0,1,0});}}}
int main(int ac,char**av){string nm=av[1];sd=88172645463325252ull+atoi(av[2])*7919331ull;for(int i=0;i<20;i++)U();int kind=atoi(av[3]);float H=atof(av[4]),W=atof(av[5]),hue=atof(av[6]),px=atof(av[7]);
 V bark=kind==3?V{.44f,.25f,.15f}:V{.215f,.175f,.135f};V base=V{.175f,.262f,.078f};if(kind==1)base=V{.105f,.215f,.105f};if(kind==3)base=V{.16f,.27f,.12f};base=V{base.x*(1+hue*.55f),base.y*(1+hue*.14f),base.z*(1-hue*.25f)};
 auto leaf=[&](V p,V n,float r,float ao,float t){V c=base*t;q.push_back({p,nrm(n),c,r,R(.45f,.75f),R(0,3.14f),ao,1});};
 if(kind==0||kind==2){ // crown of leafy puffs carried on branches
  float z0=kind==2?0:H*.20f,cz=(z0+H)/2+(kind==2?-H*.05f:H*.02f),rz=(H-z0)/2,rw=W/2;vector<V>c;vector<float>cr;int want=kind==2?14:95;
  for(int k=0;k<20000&&(int)c.size()<want;k++){V d=dir();float lob=1+.16f*sinf(atan2f(d.y,d.x)*3+hue*9+H)+.10f*sinf(atan2f(d.y,d.x)*5+d.z*4+W);float f=powf(U(),.36f)*.90f*lob;float z=d.z*f;float wide=z<0?1.f-.18f*z*z:1-.16f*z;V p{d.x*f*rw*wide,d.y*f*rw*wide,cz+z*rz};float r=(kind==2?R(.22f,.34f):R(.13f,.25f))*rw;bool ok=1;for(size_t i=0;i<c.size();i++)if(len(p-c[i])<(r+cr[i])*.50f)ok=0;if(ok){c.push_back(p);cr.push_back(r);}}
  if(kind==0){V b{R(-1,1),R(-1,1),0},m{R(-2,2),R(-1,1),H*.34f},t{R(-3,3),R(-2,2),H*.68f};float tr=W*.050f;stick(b,m,tr*1.15f,tr*.8f,bark);stick(m,t,tr*.8f,tr*.35f,bark);for(int i=0;i<4;i++){float a=R(0,6.28f);stick(b+V{0,0,3.f},V{cosf(a)*tr*1.7f,sinf(a)*tr*1.7f,-.6f},tr*.55f,tr*.25f,bark);}
   for(size_t i=0;i<c.size();i++)if(U()<.75f){V f=m+(t-m)*R(0,.9f);if(f.z<c[i].z+6)stick(f,c[i],tr*.38f,tr*.1f,bark);}}
  for(size_t i=0;i<c.size();i++){float r=cr[i],tone=R(.80f,1.18f);int n=(int)(r*r*(kind==2?34:34))+20;V sq{R(.85f,1.35f),R(.85f,1.35f),R(.50f,.78f)},tl{R(-.25f,.25f),R(-.25f,.25f),0};for(int k=0;k<n;k++){V d=dir();float s=r*(.42f+.78f*powf(U(),.8f))*(1+.30f*sinf(d.x*5+i)*sinf(d.y*6+i*2+d.z*4));V p=c[i]+V{d.x*s*sq.x,d.y*s*sq.y,d.z*s*sq.z+(d.x*tl.x+d.y*tl.y)*s-.10f*s*(1-d.z*d.z)};if(p.z<.3f)continue;V o{p.x/rw,p.y/rw,(p.z-cz)/rz};float in=0;for(size_t j=0;j<c.size();j++)if(j!=i){float e=len(p-c[j])/cr[j];if(e<1)in=max(in,1-e);}float ao=cl(.16f+.84f*len(o),.16f,1)*cl(.66f+.44f*d.z,.34f,1.05f)*(1-.35f*in)*cl(.70f+.34f*o.z,.42f,1.05f);V nn=d*.70f+nrm(o)*.55f+dir()*.65f;leaf(p,nn,R(.55f,1.0f),ao,tone*R(.70f,1.28f));}}}
 if(kind==1){ // spruce: drooping tiers
  stick(V{0,0,0},V{0,0,H*.96f},W*.040f,.25f,bark);int T=17;for(int i=0;i<T;i++){float t=(float)i/(T-1),z=H*(.12f+.86f*powf(t,.92f)),r=W*.5f*powf(1-t,.82f)+1;int m=max(5,(int)(r*.95f)+3);for(int j=0;j<m;j++){float a=6.2832f*(j+R(-.3f,.3f))/m+i*1.7f,L=r*R(.78f,1.08f),dr=L*.36f,tone=R(.82f,1.18f);V u{cosf(a),sinf(a),0},w{-u.y,u.x,0};int n=(int)(L*15);for(int k=0;k<n;k++){float f=powf(U(),.6f),sp=(1-f*.82f)*L*.27f;V p=u*(L*f)+w*(R(-1,1)*sp)+V{0,0,z-dr*f*f*1.1f+R(-.9f,.5f)+L*.05f};leaf(p,V{u.x*.7f,u.y*.7f,.75f}+dir()*.45f,R(.5f,.85f),cl(.34f+.66f*f,.3f,1)*cl(.72f+.35f*t,.6f,1),tone*R(.78f,1.22f)*(f>.85f?1.18f:1));}}}}
 if(kind==3){ // Scots pine: bare red trunk and flat clouds of needles
  V t{R(-4,4),R(-3,3),H*.9f},m{R(-3,3),0,H*.5f};stick(V{0,0,0},m,W*.050f,W*.038f,bark*.8f);stick(m,t,W*.038f,W*.014f,bark*1.15f);for(int i=0;i<11;i++){float a=R(0,6.28f),f=R(.50f,1.02f),L=W*.5f*R(.35f,.9f)*(1.25f-f*.75f);if(i==0){f=1.03f;L=1;}V b=m+(t-m)*cl((f-.5f)/.4f,0,1);V c{b.x+cosf(a)*L,b.y+sinf(a)*L,H*f+R(-2,3)};stick(b-V{0,0,4},c,W*.016f,.3f,bark);float r=W*R(.17f,.25f),tone=R(.85f,1.15f);int n=(int)(r*r*34);for(int k=0;k<n;k++){V d=dir();float s=r*(.55f+.5f*powf(U(),.6f));V p=c+V{d.x*s*1.15f,d.y*s*1.15f,d.z*s*.5f+1};leaf(p,d*.9f+dir()*.45f+V{0,0,.25f},R(.5f,.8f),cl(.6f+.42f*d.z,.34f,1)*cl(.6f+.4f*s/r),tone*R(.8f,1.2f));}}}
 const float E=.70711f;V L=nrm(V{-.72f,.16f,.95f}); // light; its shadow on the ground runs to the right and a little down
 V Lu=nrm(crs(V{0,1,0},L)),Lv=crs(L,Lu);const int N=700;float ls=N/(H*2.3f+W);vector<float>sm(N*N,-1e9f);auto lx=[&](V p){return dot(p,Lu)*ls+N*.5f;};auto ly=[&](V p){return (dot(p,Lv))*ls+N*.5f;};
 for(auto&o:q){int X=(int)lx(o.p),Y=(int)ly(o.p),r=max(1,(int)(o.r*ls*.8f));for(int y=-r;y<=r;y++)for(int x=-r;x<=r;x++){int a=X+x,b=Y+y;if(a>=0&&b>=0&&a<N&&b<N)sm[b*N+a]=max(sm[b*N+a],dot(o.p,L));}}
 float x0=-W*.62f-3,x1=W*.62f+H*.75f,y0=-(H*E+W*.36f)-4,y1=W*.5f+H*.25f;int ss=3,w=(int)((x1-x0)*px),h=(int)((y1-y0)*px),w2=w*ss,h2=h*ss;float k=px*ss;vector<float>zb(w2*h2,-1e9f);vector<V>col(w2*h2,V{0,0,0});vector<unsigned char>on(w2*h2,0);
 for(auto&o:q){float sx=(o.p.x-x0)*k,sy=(-(o.p.y+o.p.z)*E-y0)*k,dep=-o.p.y*E+o.p.z*E;
  float li=0;int X=(int)lx(o.p),Y=(int)ly(o.p),c=0;float me=dot(o.p,L);for(int y=-3;y<=3;y+=2)for(int x=-3;x<=3;x+=2){int a=X+x,b=Y+y;if(a>=0&&b>=0&&a<N&&b<N){li+=sm[b*N+a]<me+2.0f;c++;}}li/=max(1,c);
  float nl=dot(o.n,L),sky=.5f+.5f*o.n.z,tr=o.leaf?cl(-nl)*.22f:0;float s=(.30f+.24f*sky)*o.ao+(.98f*cl(nl)+tr)*(.10f+.90f*li)*(.45f+.55f*o.ao);V cc{o.c.x*s*1.16f+.02f*s,o.c.y*s*1.10f,o.c.z*s*.92f+.012f};
  float r=o.r*k,ca=cosf(o.ang),sa=sinf(o.ang),asp=o.leaf?o.asp:1;int ir=(int)r+1;for(int y=-ir;y<=ir;y++)for(int x=-ir;x<=ir;x++){float u=(ca*x+sa*y)/r,v=(-sa*x+ca*y)/(r*asp);if(u*u+v*v>1)continue;int a=(int)sx+x,b=(int)sy+y;if(a<0||b<0||a>=w2||b>=h2)continue;float d=dep-(u*u+v*v)*.2f;if(d>zb[b*w2+a]){zb[b*w2+a]=d;col[b*w2+a]=cc;on[b*w2+a]=1;}}}
 auto g=[&](float v){return (unsigned char)(255*powf(cl(v),1/1.9f));};vector<unsigned char>out(w*h*4);for(int y=0;y<h;y++)for(int x=0;x<w;x++){V c{0,0,0};int a=0;for(int j=0;j<ss;j++)for(int i=0;i<ss;i++){int t=(y*ss+j)*w2+x*ss+i;if(on[t]){c=c+col[t];a++;}}unsigned char*o=&out[(y*w+x)*4];if(a){c=c*(1.f/a);o[0]=g(c.x);o[1]=g(c.y);o[2]=g(c.z);}o[3]=255*a/(ss*ss);}
 FILE*f=fopen((nm+".rgba").c_str(),"wb");float hd[4]={(float)w,(float)h,x0,y0};fwrite(hd,4,4,f);fwrite(out.data(),1,out.size(),f);fclose(f);
 vector<unsigned char>sh(w*h,0);for(auto&o:q){float t=o.p.z/L.z;V p=o.p-L*t;int X=(int)((p.x-x0)*px),Y=(int)((-p.y*E-y0)*px),r=max(1,(int)(o.r*px));for(int y=-r;y<=r;y++)for(int x=-r;x<=r;x++){int a=X+x,b=Y+y;if(a>=0&&b>=0&&a<w&&b<h)sh[b*w+a]=255;}}
 f=fopen((nm+".sh").c_str(),"wb");fwrite(hd,4,4,f);fwrite(sh.data(),1,sh.size(),f);fclose(f);}
