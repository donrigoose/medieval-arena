// Looks at a height map the way the castles are seen: standing things rise up the screen by 0.707 of their height. Ground keeps its map position at height 0.
// cliff in.bin out.bin SX0 SY0 W H PX : in = nx ny x0 y0 cell, then height, rock share, block tone, hollow. out = rock r g b, rock share, ground x, ground y, ground light
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;struct V{float x,y,z;V operator+(V o)const{return{x+o.x,y+o.y,z+o.z};}V operator*(float k)const{return{x*k,y*k,z*k};}};float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}V nrm(V a){return a*(1/sqrtf(max(1e-9f,dot(a,a))));}
float cl(float v,float a=0,float b=1){return v<a?a:v>b?b:v;}float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
float ns(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float u=p.x-x,v=p.y-y,w=p.z-z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);auto L=[](float a,float b,float t){return a+(b-a)*t;};return L(L(L(h3(x,y,z),h3(x+1,y,z),u),L(h3(x,y+1,z),h3(x+1,y+1,z),u),v),L(L(h3(x,y,z+1),h3(x+1,y,z+1),u),L(h3(x,y+1,z+1),h3(x+1,y+1,z+1),u),v),w);}
float fb(V p){return .5f*ns(p)+.27f*ns(p*2.1f)+.15f*ns(p*4.3f)+.08f*ns(p*8.7f);}
struct Cell{float gap,t;V n;};Cell wor(V p){int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);float a=9,b=9;int bx=0,by=0,bz=0;for(int k=-1;k<2;k++)for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){int x=X+i,y=Y+j,z=Z+k;float dx=x+.15f+.7f*h3(x,y,z)-p.x,dy=y+.15f+.7f*h3(x+71,y,z)-p.y,dz=z+.15f+.7f*h3(x,y+53,z)-p.z,d=dx*dx+dy*dy+dz*dz;if(d<a){b=a;a=d;bx=x;by=y;bz=z;}else if(d<b)b=d;}return{sqrtf(b)-sqrtf(a),h3(bx+5,by+9,bz+2),V{h3(bx+1,by,bz+7)-.5f,h3(bx,by+3,bz+11)-.5f,h3(bx+13,by,bz)-.5f}};}
int main(int c,char**a){FILE*f=fopen(a[1],"rb");float hd[5];fread(hd,4,5,f);int nx=hd[0],ny=hd[1];float x0=hd[2],y0=hd[3],ce=hd[4];vector<float>A[4];for(auto&v:A){v.resize(nx*ny);fread(v.data(),4,nx*ny,f);}fclose(f);float X0=atof(a[3]),Y0=atof(a[4]);int W=atoi(a[5]),H=atoi(a[6]);float px=atof(a[7]);const float K=.70711f;
 auto at=[&](int k,float x,float y){float u=cl((x-x0)/ce,0,nx-1.001f),v=cl((y-y0)/ce,0,ny-1.001f);int i=u,j=v;u-=i;v-=j;const float*p=&A[k][j*nx+i];return (p[0]*(1-u)+p[1]*u)*(1-v)+(p[nx]*(1-u)+p[nx+1]*u)*v;};
 float zt=-99,zb=99;for(float z:A[0]){zt=max(zt,z);zb=min(zb,z);}zt+=.5f;zb-=.5f;V L=nrm(V{-.60f,.34f,.66f}),SL=nrm(V{-.66f,-.34f,.80f});/* y points south here */vector<float>o((size_t)W*H*7);
 #pragma omp parallel for schedule(dynamic,8)
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){float x=X0+(i+.5f)/px,sy=Y0+(j+.5f)/px,z=zt,pz=zt;bool ok=0;for(;z>zb;z-=.55f){if(at(0,x,sy+K*z)>=z){ok=1;break;}pz=z;}float lo=z,hi=pz;for(int k=0;k<7;k++){float m=(lo+hi)/2;if(at(0,x,sy+K*m)>=m)lo=m;else hi=m;}z=lo;float y=sy+K*z;
  const float e=.7f;float gx=(at(0,x+e,y)-at(0,x-e,y))/(2*e),gy=(at(0,x,y+e)-at(0,x,y-e))/(2*e);V n=nrm(V{-gx,-gy,1});float rk=at(1,x,y),tone=at(2,x,y),hol=at(3,x,y);
  float sh=0;for(float t=1.2f;t<85;t+=1.3f){float hh=at(0,x+SL.x*t,y+SL.y*t)-(z+.35f+SL.z*t);if(hh>0){sh=max(sh,cl(hh/1.4f));if(sh>=1)break;}}
  V p{x,y,z*1.0f};V wq{x/8.5f+ns(p*.13f)*1.6f,y/8.5f,z/12.f+ns(p*.11f)*1.2f};Cell c1=wor(wq),c2=wor(V{x/3.3f+9,y/3.3f,z/4.2f});float q0=fb(p*.33f),qx=fb(V{x+.5f,y,z}*.33f)-q0,qy=fb(V{x,y+.5f,z}*.33f)-q0,qz=fb(V{x,y,z+.5f}*.33f)-q0;V m=nrm(n+c1.n*.62f+c2.n*.42f+V{qx,qy,qz}*-3.2f);
  float lay=.5f+.5f*sinf((z*.9f+x*.10f+y*.06f+4*ns(p*.06f))*1.0f),crack=cl(1-c1.gap/.10f)*.62f+cl(1-c2.gap/.10f)*.30f;float d=cl(dot(m,L));float col=(.84f+.26f*c1.t+.12f*(c2.t-.5f)+.10f*tone)*(.90f+.14f*lay)*(.80f+.40f*q0);
  float sky=.5f+.5f*m.z,s=(.34f+.20f*sky)*(1-hol*.55f)+.80f*d*(1-.72f*sh);s*=(1-crack*.55f);float st=ns(p*.05f);
  float*q=&o[((size_t)j*W+i)*7];q[0]=207*col*s*(1+.04f*st);q[1]=197*col*s;q[2]=178*col*s*(1-.05f*st);q[3]=cl(rk);q[4]=x;q[5]=y;q[6]=(.52f+.48f*cl(dot(n,L)/L.z,0,1.35f))*(1-.48f*sh)*(1-hol*.5f);
  float moss=cl((n.z-.74f)*4+(fb(p*.21f+V{7,3,1})-.5f)*3.2f-.25f-crack*.4f);q[3]*=1-moss*.85f;}
 f=fopen(a[2],"wb");fwrite(o.data(),4,o.size(),f);fclose(f);}
