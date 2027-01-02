 // Buildings of the campaign maps. Front is -y, as in models.inc, whose helpers these use
 auto hip=[&](V c,double x,double y,double h,V col){FR(c,V(x,y,h),.04,.04,SLATE,col);}; // four-sided roof
 auto cone_=[&](V c,double r,double h,V col){C(c,c+V(0,0,h),r,.3,SLATE,col);C(c+V(0,0,h-.5),c+V(0,0,h+5),.35,.25,GOLD,gild);Sp(c+V(0,0,h+2),V(.9,.9,.9),GOLD,gild);};
 auto cur_=[&](V a,V b,double h,double t,V w,V q){V d=b-a;double L=len(d),yaw=atan2(d.y,d.x);BX((a+b)*.5,V(L*.5,t,h*.5),BRICK,w,yaw);merl(a+V(0,0,h),b+V(0,0,h),max(2,(int)(L/6.5)),t*.5,q,3.8);};
 if(n=="chinon"||n=="city"){ // pale stone on a low ridge, blue slate roofs, and the tall thin clock tower over the gate
  V W(.95,.87,.70),Q(1.04,.97,.80),bl(.27,.33,.43);
  cur.push_back({7,V(-88,20,-9),V(88,20,-9),30,30,ROCK,V(.60,.54,.42),V(),5});
  cur_(V(-96,-12,0),V(-20,-22,0),24,3,W,Q);cur_(V(20,-22,0),V(96,-12,0),24,3,W,Q);cur_(V(-96,-12,0),V(-90,44,0),24,3,W,Q);cur_(V(96,-12,0),V(90,44,0),24,3,W,Q);cur_(V(-90,44,0),V(90,44,0),24,3,W,Q);
  // the royal lodgings behind the wall
  BX(V(-44,22,0),V(36,10,15),BRICK,Q);GB(V(-44,22,30),11.5,37,15,M_PI/2,SLATE,bl);for(int i=0;i<6;i++)win(-74+i*12,11.8,18,1.7,7);for(int i=0;i<3;i++){double x=-68+i*24;BX(V(x,12.5,28),V(3.4,2,5),BRICK,Q);GB(V(x,14,38),4.2,5,6,0,SLATE,bl);B(V(x,10.3,33),V(1.3,.5,2.6),0,0,HIDE,dark);}
  for(double x:{-72.,-30.}){BX(V(x,24,40),V(2.2,2.2,8),BRICK,V(.75,.5,.36));}
  BX(V(40,24,0),V(17,9,13),BRICK,Q);GB(V(40,24,26),10.5,18,13,M_PI/2,SLATE,bl*.95);for(int i=0;i<3;i++)win(30+i*10,14.8,14,1.6,7);
  // towers
  auto tow=[&](double x,double y,double r,double h,double k){C(V(x,y,0),V(x,y,h),r*1.07,r*.97,BRICK,W);C(V(x,y,h-1),V(x,y,h+3),r*1.02,r*1.16,BRICK,Q);cone_(V(x,y,h+3),r*1.22,r*k,bl);B(V(x,y-r*1.02,h*.55),V(.8,.6,2.8),0,0,HIDE,dark);B(V(x,y-r*1.06,h*.9),V(1.2,.7,2),0,0,HIDE,dark);};
  tow(-97,-12,12,34,2.1);tow(97,-12,12,34,2.1);tow(-58,-17,9.5,29,2.2);tow(58,-17,9.5,29,2.2);tow(-90,46,10,34,2.1);tow(72,34,14,46,1.9);
  // the clock tower and the gate through it
  BX(V(0,-24,0),V(21,8,14),BRICK,W);merl(V(-20,-31,28),V(20,-31,28),6,1.4,Q,3.8);BX(V(0,-20,0),V(11,7.5,33),BRICK,Q);for(double z:{30.,46.,60.})B(V(0,-20,z),V(11.8,8.3,.7),0,0,STONE,Q);
  B(V(0,-32.3,8),V(6,.8,8),0,0,HIDE,dark);C(V(0,-33,16),V(0,-31.6,16),6,6,HIDE,dark);arch(0,-33.1,16,7,Q);for(int i=-2;i<3;i++)C(V(i*2.3,-33.1,2),V(i*2.3,-33.1,20),.3,.3,IRON,V(.3,.2,.12));
  win(-4.5,-27.7,37,1.3,5);win(4.5,-27.7,37,1.3,5);C(V(0,-28.4,54),V(0,-27.3,54),5,5,GOLD,gild);C(V(0,-28.9,54),V(0,-27.8,54),4.1,4.1,PLASTER,V(.95,.92,.82));C(V(0,-29.1,54),V(0,-29.1,57.2),.35,.3,IRON,dark);C(V(0,-29.1,54),V(2.2,-29.1,53),.4,.3,IRON,dark);
  hip(V(0,-20,66),12.5,9,17,bl);BX(V(0,-20,79),V(2.6,2.2,3.5),WOOD,LOG2);hip(V(0,-20,86),3.6,3,8,bl);C(V(0,-20,92),V(0,-20,104),.45,.3,GOLD,gild);B(V(3.4,-20,101),V(3.2,.35,2.2),0,0,CLOTH,V(.13,.25,.62));
 }
 if(n=="city"){ // the walled town below the castle. The wall follows the line of the map; 0,0 is the map's 800,60
  for(Pr&o:cur){double k=1.42;V t(0,42,15);o.a=o.a*k;if(o.k!=3)o.b=o.b*k;if(o.k==0||o.k==3||o.k==7){o.r*=k;o.s*=k;if(o.k!=3)o.b=o.b+t;}o.a=o.a+t;} // the castle, larger, on its rock
  cur.push_back({7,V(-130,42,-14),V(130,42,-14),62,62,ROCK,V(.58,.52,.41),V(),17});
  V W(.86,.78,.62),Q(.95,.88,.72),rd(.53,.26,.16),rd2(.60,.33,.19),bl(.30,.35,.43);
  vector<V> L={V(-422,230,0),V(-413,33,0),V(-384,-70,0),V(-352,-137,0),V(-315,-184,0),V(-251,-211,0),V(-176,-222,0),V(-103,-229,0),V(-24,-243,0),V(30,-243,0),V(110,-243,0),V(190,-246,0),V(267,-248,0),V(330,-236,0),V(373,-221,0),V(426,-179,0),V(441,-110,0),V(447,-68,0),V(463,32,0),V(470,230,0)};
  auto edge=[&](double x){double y=1e9;for(size_t i=0;i+1<L.size();i++){double a=min(L[i].x,L[i+1].x),b=max(L[i].x,L[i+1].x);if(x>=a&&x<=b&&b-a>.1){double t=(x-L[i].x)/(L[i+1].x-L[i].x);y=min(y,L[i].y+(L[i+1].y-L[i].y)*t);}}return y;};
  for(size_t i=0;i+1<L.size();i++){if(i==8)continue;cur_(L[i],L[i+1],27,4,W,Q);}
  auto tw=[&](V c,double r,double h,bool red){C(c,c+V(0,0,h),r*1.08,r*.97,BRICK,W);C(c+V(0,0,h-1),c+V(0,0,h+4),r*1.03,r*1.17,BRICK,Q);C(c+V(0,0,h+4),c+V(0,0,h+4+r*1.9),r*1.25,.3,SLATE,red?rd:bl);B(c+V(0,-r*1.03,h*.5),V(1,.7,3.4),0,0,HIDE,dark);B(c+V(0,-r*1.08,h*.88),V(1.3,.7,2.2),0,0,HIDE,dark);};
  for(size_t i:{1,3,5,6,7,10,11,12,14,15,17,18})tw(L[i],13.5,37,i%3==0);
  // the town gate between two great towers
  tw(V(-27,-245,0),18,46,false);tw(V(33,-245,0),18,46,false);BX(V(3,-243,0),V(16,10,20),BRICK,W);merl(V(-11,-252,40),V(17,-252,40),5,1.5,Q,4.4);B(V(3,-253.2,10),V(9,.9,10),0,0,HIDE,dark);C(V(3,-254,20),V(3,-252.4,20),9,9,HIDE,dark);arch(3,-254.1,20,10.3,Q);for(int i=-3;i<4;i++)C(V(3+i*2.4,-254.1,3),V(3+i*2.4,-254.1,26),.35,.35,IRON,V(.3,.2,.12));B(V(3,-253.4,33.5),V(5,.5,5.5),0,0,CLOTH,V(.13,.25,.62));for(int i=-1;i<2;i+=2)Sp(V(3+i*2,-254,33.5),V(1,.4,1.6),GOLD,gild);
  // churches
  auto church=[&](double x,double y,double k,V rf,V sp){BX(V(x+14*k,y,0),V(25*k,9*k,13*k),PLASTER,Q);GB(V(x+14*k,y,26*k),10.6*k,26*k,14*k,M_PI/2,SLATE,rf);for(int i=0;i<4;i++)win(x-2*k+i*11*k,y-9.1*k,10*k,1.7*k,8*k);BX(V(x-16*k,y,0),V(8.5*k,8.5*k,23*k),BRICK,W);B(V(x-16*k,y,40*k),V(9.2*k,9.2*k,.8),0,0,STONE,Q);win(x-16*k,y-8.6*k,30*k,1.9*k,8*k);B(V(x-16*k,y-8.7*k,6*k),V(3.4*k,.7,6*k),0,0,HIDE,dark);hip(V(x-16*k,y,46*k),9.6*k,9.6*k,38*k,sp);C(V(x-16*k,y,83*k),V(x-16*k,y,94*k),.5,.4,GOLD,gild);};
  church(-196,-92,1.25,rd,bl);church(214,-118,1.1,bl,bl);church(300,20,1.0,rd,bl);
  // houses, row on row, with lanes between them and a broad street up to the castle
  sd=4711;double rows[]={-214,-186,-158,-130,-101,-72,-42,-10,24,60,98,138,180,222};int row=0;for(double ry:rows){row++;double x=-412+R(0,14);while(x<460){double w=R(8.5,12.5),l=R(9.5,12),h=R(11,17),gap=R(1.5,4);x+=w;double y=ry+R(-3,3),e=edge(x),e2=edge(x-16),e3=edge(x+16);bool ok=y-l>max(e,max(e2,e3))+17&&x>-405&&x<452;
    double street=3+(-10-y)*.0;if(fabs(x-street)<17&&y<0)ok=false;if(x>-172&&x<172&&y>-38&&y<150)ok=false;if(fabs(x+196)<46&&fabs(y+92)<25)ok=false;if(x+196>-10&&x<-140&&fabs(y+92)<25)ok=false;if(x>180&&x<262&&fabs(y+118)<24)ok=false;if(x>268&&x<345&&fabs(y-20)<22)ok=false;if(R(0,1)<.07)ok=false;
    double yaw=R(0,1)<.62?0:M_PI/2;V wl=R(0,1)<.5?V(.90,.83,.68)*R(.9,1.05):V(.80,.70,.54)*R(.9,1.08),rf=R(0,1)<.68?(R(0,1)<.5?rd:rd2)*R(.88,1.12):bl*R(.9,1.15);
    if(ok){if(yaw==0){BX(V(x,y,0),V(w,l,h*.5),PLASTER,wl);GB(V(x,y,h-.2),w*1.16,l*1.08,w*1.25,0,SLATE,rf);for(double q:{-.45,.45})B(V(x+q*w,y-l-.1,h*.62),V(1.1,.5,1.9),0,0,HIDE,dark);B(V(x-w*.1,y-l-.1,3),V(1.6,.5,3),0,0,HIDE,V(.16,.09,.05));if(R(0,1)<.4)for(double q:{-1.,1.})B(V(x+q*w*.5,y-l-.2,h+w*.28),V(.5,.4,w*.55),0,q*.7,WOOD,LOG);}
     else{BX(V(x,y,0),V(w,l,h*.5),PLASTER,wl);GB(V(x,y,h-.2),l*1.14,w*1.06,l*1.15,M_PI/2,SLATE,rf);for(double q:{-.5,0.,.5})B(V(x+q*w,y-l-.1,h*.6),V(1,.5,1.8),0,0,HIDE,dark);if(R(0,1)<.5)BX(V(x+w*.55,y+1,h),V(1.7,1.7,l*.85),BRICK,V(.62,.42,.31));}}
    x+=w+gap;}}
 }
 if(n.substr(0,5)=="stake"){ // one of the archers' stakes, lifted off the ground and driven in: stake<which><step 0 to 5>
  int v=n[5]-'0',f=n[6]-'0';double end[4]={104,77,97,70},Ln[4]={45,48,42,46},from=end[v]>90?176:4,t=f/5.;t=t*t*(3-2*t);double a=(from+(end[v]-from)*t)*M_PI/180,L=Ln[v],sink=f==5?5:f==4?2:0;V d(cos(a),-.10*sin(a),sin(a)),b=V(0,0,1.6-sink),bk=V(.40,.27,.155)*(v%2?1.12:.94),pale(.80,.64,.42);sd=900+v;
  V e=b+d*(L-11);C(b,b+d*(L*.5),2.75,2.55,WOOD,bk);C(b+d*(L*.5),e,2.55,2.3,WOOD,bk*1.06);C(e-d*.5,e+d*11.5,2.3,.12,PLASTER,pale);C(e-d*1.6,e+d*.2,2.42,2.34,WOOD,bk*.8); // bark below, fresh cut wood at the point
  for(double q:{.25,.47,.66}){V k=b+d*(L*q);Sp(k+V(R(-1.4,1.4),-2.2,R(-.5,.5)),V(.9,.7,.9),WOOD,bk*.62);}
  if(f>=3)for(int i=0;i<(f==5?17:8);i++){double q=R(0,6.28),w=R(.6,1)*(f==5?5.4:4);Sp(V(cos(q)*w,sin(q)*w*.8,.3),V(R(1.5,2.9),R(1.4,2.4),R(.9,f==5?2.5:1.5)),HIDE,V(.37,.265,.16)*R(.8,1.2));}
 }
 if(n=="patay"){ // the village of Patay: a church, farmhouses and barns along the road
  V Q(.90,.84,.72),W(.80,.74,.62),rd(.53,.26,.16),hay(.58,.46,.25),bl(.33,.35,.38);sd=77;
  {double x=-70,y=60;BX(V(x+26,y,0),V(34,13,17),PLASTER,Q);GB(V(x+26,y,34),15,36,17,M_PI/2,SLATE,rd);for(int i=0;i<4;i++)win(x+4+i*15,y-13.2,12,2.2,10);BX(V(x-22,y,0),V(12,12,32),BRICK,W);hip(V(x-22,y,64),13.5,13.5,46,bl);win(x-22,y-12.2,40,2.4,11);C(V(x-22,y,109),V(x-22,y,120),.5,.4,GOLD,gild);}
  double P_[][5]={{-210,20,20,0,1},{-150,-30,18,1,0},{-205,90,19,1,0},{-140,120,17,0,1},{40,110,18,0,0},{95,40,20,1,1},{160,-10,18,0,0},{215,60,19,1,1},{150,110,20,0,0},{-90,-45,15,0,1},{95,-50,17,0,1},{225,-45,16,1,0},{-20,150,17,1,1},{-235,-35,15,0,0}};
  for(auto&p:P_){double w=p[2],l=12,h=11;V c(p[0],p[1],0),rf=p[4]?hay*R(.9,1.1):rd*R(.9,1.15);if(p[3]){BX(c,V(l,w,h*.5),PLASTER,Q*R(.88,1.02));GB(c+V(0,0,h-.3),l*1.18,w*1.08,l*1.3,0,p[4]?HAY:SLATE,rf);}else{BX(c,V(w,l,h*.5),PLASTER,Q*R(.88,1.02));GB(c+V(0,0,h-.3),l*1.18,w*1.08,l*1.3,M_PI/2,p[4]?HAY:SLATE,rf);B(c+V(-w*.2,-l-.2,4),V(2.4,.6,4),0,0,HIDE,dark);for(double q:{-.65,.3,.7})B(c+V(w*q,-l-.2,6.5),V(1.3,.5,1.8),0,0,HIDE,dark);}}
 }
 if(n.substr(0,4)=="stag"){ // a red deer at full gallop, four steps of it
  int f=n[4]-'0';V c(.44,.27,.13),d(.33,.20,.10),li(.72,.60,.42),bo(.62,.50,.34);double a[4][4]={{-9,-6,9,12},{-3,0,3,5},{6,4,-6,-3},{1,-2,6,2}},up[4]={3,1,4,6};double z=up[f];
  Sp(V(0,0,z+19),V(11.5,4.6,5),HIDE,c);Sp(V(7.5,0,z+20),V(5.6,4.5,5.8),HIDE,c);Sp(V(-8.5,0,z+20),V(5.4,4.4,5.4),HIDE,c);Sp(V(-13.4,0,z+21.5),V(1.9,1.8,2.2),HIDE,li);
  C(V(10,0,z+22),V(17,0,z+33),3.7,2.3,HIDE,c);Sp(V(19.5,0,z+34.5),V(4.2,2.1,2.3),HIDE,c);Sp(V(23,0,z+33.6),V(1.9,1.4,1.5),HIDE,d);for(double s:{-1.,1.})Sp(V(16.6,s*2.8,z+36.4),V(1.9,1.1,1),HIDE,c);
  for(int i=0;i<4;i++){bool fr=i>1;double x=fr?8:-9,y=(i%2?1:-1)*2.4,t=a[f][i];V h(x,y,z+17),k(x+t*.55,y,z+9),e(x+t,y,fabs(t)>5?z+2.5:z*.3);C(h,k,2.5,1.25,HIDE,c);C(k,e,1.1,.85,HIDE,d);}
  for(double s:{-1.,1.}){V b(17,s*1.3,z+36.5),m(13.5,s*5.5,z+44),t(15.5,s*7.5,z+52);C(b,m,.95,.8,HIDE,bo);C(m,t,.8,.35,HIDE,bo);C(b+(m-b)*.35,V(20,s*4,z+42.5),.65,.25,HIDE,bo);C(m,V(18.5,s*6.5,z+48),.6,.25,HIDE,bo);C(m+(t-m)*.5,V(11.5,s*8.5,z+52),.6,.25,HIDE,bo);}
 }
 if(n.substr(0,9)=="tourelles"){ // the fort at the head of the bridge: two great towers and the gate between them. 1: fallen
  bool down=n=="tourelles1";V W(.80,.74,.62),Q(.90,.84,.71),bl(.29,.33,.40);double k=down?.72:1;
  for(double s:{-1.,1.}){double x=s*44;C(V(x,0,0),V(x,0,62*k),25,22.5,BRICK,W);for(double z:{20.,42.})if(z<60*k)T(V(x,0,z),V(0,0,1),24.4-z*.03,.9,STONE,Q);
   if(!down||s<0){double h=62*k;C(V(x,0,h-2),V(x,0,h+6),23,26.5,BRICK,Q);rmerl(V(x,0,h+6),25,13,Q,5.2);if(!down){C(V(x,0,h+6),V(x,0,h+42),21,.4,SLATE,bl);C(V(x,0,h+41),V(x,0,h+56),.5,.35,WOOD,LOG2);B(V(x+5,0,h+52),V(4.6,.35,2.8),.1,0,CLOTH,V(.9,.87,.79));B(V(x+5,-.5,h+52),V(4.6,.1,.6),.1,0,CLOTH,V(.68,.11,.1));B(V(x+5,-.5,h+52),V(.6,.1,2.8),.1,0,CLOTH,V(.68,.11,.1));}}
   for(double z:{14.,34.,50.})if(z<58*k){B(V(x,-24.6+z*.035,z),V(1.1,.9,3.6),0,0,HIDE,dark);B(V(x+s*12,-21.4,z),V(.9,2,3.2),s*.5,0,HIDE,dark);}}
  BX(V(0,0,0),V(24,13,19*k),BRICK,W);if(!down){merl(V(-22,-12,38),V(22,-12,38),7,1.6,Q,5);merl(V(-22,12,38),V(22,12,38),7,1.6,Q,5);}
  B(V(0,-13.2,11),V(9.5,1,11),0,0,HIDE,dark);C(V(0,-14,22),V(0,-12.4,22),9.5,9.5,HIDE,dark);arch(0,-14.1,22,10.8,Q);if(!down){for(int i=-3;i<4;i++)C(V(i*2.6,-14.1,2),V(i*2.6,-14.1,29),.4,.4,IRON,V(.3,.2,.12));for(double z:{6.,12.,18.,24.})C(V(-9,-14.1,z),V(9,-14.1,z),.35,.35,IRON,V(.3,.2,.12));}
  for(double s:{-1.,1.}){V a(s*68,2,0),b(s*112,26,0);cur_(a,b,down&&s>0?10:25,4,W,Q);C(V(s*114,28,0),V(s*114,28,30*k),11,10,BRICK,W);C(V(s*114,28,30*k),V(s*114,28,30*k+(down?3:18)),12.5,down?9:.4,down?BRICK:SLATE,down?Q:bl);}
  if(down){sd=7;for(int i=0;i<60;i++){double a=R(0,6.28),d=R(8,34);Sp(V(44+cos(a)*d,-8+sin(a)*d*.9,R(0,5)),V(R(2,5),R(2,4.5),R(1.6,4)),STONE,W*R(.7,1.05));}for(int i=0;i<7;i++){V a(R(20,70),R(-30,8),R(2,8));logp(a,a+V(R(-16,16),R(-12,12),R(2,10)),1.1,0);}}
 }
 if(n.substr(0,7)=="outwork"){ // the earthwork in front of the fort: a bank of earth and turf with a palisade on it. 1: its gate broken in
  bool down=n=="outwork1",wide=n=="outwork2";V E(.47,.36,.23),TF(.30,.37,.16);vector<V> L = {V(-214,150,0),V(-226,40,0),V(-196,-84,0),V(-128,-146,0),V(-31,-162,0),V(31,-162,0),V(128,-146,0),V(196,-84,0),V(226,40,0),V(214,150,0)};sd=23;
  for(size_t i=0;i+1<L.size();i++){if(i==4)continue;V a=L[i],b=L[i+1];C(a+V(0,0,-6),b+V(0,0,-6),19,19,ASH,E*1.25);C(a+V(0,2,-5),b+V(0,2,-5),16,16,HIDE,TF);V d=b-a;double m=len(d);int c=(int)(m/7.2);for(int j=0;j<c;j++){V p=a+d*((j+.5)/c);logp(p+V(0,0,6),p+V(R(-.8,.8),R(-.8,.8),R(33,39)),R(3.1,3.7),6);}V u=d*(1/m);C(a+V(0,2,20)+u*2,b+V(0,2,20)-u*2,1.2,1.2,WOOD,LOG2);C(a+V(0,2,29)+u*2,b+V(0,2,29)-u*2,1.2,1.2,WOOD,LOG2);
   for(int j=0;j<c/2;j++){V p=a+d*((j*2+1.)/c),o=norm(V(d.y,-d.x,0));logp(p+o*13+V(0,0,1),p+o*27+V(0,0,9),1.3,5);}}
  for(double s:{-1.,1.}){double x=s*33;for(double q:{-8.,8.})for(double r:{-8.,8.})C(V(x+q,-160+r,0),V(x+q*.9,-160+r*.9,42),2,1.8,WOOD,LOG);BX(V(x,-160,34),V(11,11,1),PLANK,V(.5,.35,.2));for(double q:{-1.,1.}){BX(V(x,-160+q*10.5,35),V(11,.9,4.5),PLANK,V(.48,.33,.19));BX(V(x+q*10.5,-160,35),V(.9,11,4.5),WOOD,LOG);}hip(V(x,-160,50),14.5,14.5,15,V(.40,.29,.18));for(double q:{-1.,1.})for(double r:{-1.,1.})C(V(x+q*9,-160+r*9,44),V(x+q*9,-160+r*9,51),.9,.9,WOOD,LOG);}
  if(wide){for(double s:{-1.,1.})B(V(s*20,-154,14),V(1.7,10,14),0,0,PLANK,V(.52,.36,.21));C(V(-22,-164,31),V(22,-164,31),2,2,WOOD,LOG);}else if(!down){for(double s:{-1.,1.})BX(V(s*10.5,-164,0),V(10,1.7,14),PLANK,V(.52,.36,.21));for(double z:{6.,22.})BX(V(0,-166.2,z),V(20,.8,1.3),IRON,FE);C(V(-22,-164,31),V(22,-164,31),2,2,WOOD,LOG);}
  else{for(int i=0;i<9;i++){V a(R(-18,18),R(-178,-150),R(.5,3));logp(a,a+V(R(-17,17),R(-9,9),R(0,6)),R(1.2,2),0);}B(V(-13,-154,3),V(9,13,.9),.5,.16,PLANK,V(.45,.31,.18));}
 }
 if(n=="longbridge"){ // the bridge of Orléans, its middle arches broken down and patched with planks
  V W(.70,.66,.58),Q(.80,.76,.67);double X=25;sd=31;
  for(double sgn:{-1.,1.}){double a=sgn<0?-305:38,b=sgn<0?-34:305,c=(a+b)*.5,l=(b-a)*.5;BX(V(0,c,0),V(X,l,2.8),BRICK,V(.60,.54,.45));for(double s:{-1.,1.}){BX(V(s*(X+2),c,0),V(2.4,l,5.6),BRICK,W);B(V(s*(X+2),c,11.6),V(3,l,.7),0,0,STONE,Q);for(double y=a+22;y<b-8;y+=44){C(V(s*(X+5),y,0),V(s*(X+5),y,9),9,7.6,BRICK,W);C(V(s*(X+5),y,9),V(s*(X+5),y,13),7.6,1,STONE,Q);}}}
  for(int i=0;i<16;i++){double y=-34+i*4.6;BX(V(R(-2,2),y,3.6),V(R(13,16),1.9,.5),PLANK,V(.58,.42,.25)*R(.8,1.15),R(-.05,.05));}for(double x:{-11.,11.})C(V(x,-40,2.6),V(x,44,2.6),1.6,1.6,WOOD,LOG);for(int i=0;i<26;i++){double s=i%2?1:-1;Sp(V(R(-X,X),s<0?-34+R(-5,6):38+R(-6,5),R(0,4)),V(R(2,4.5),R(2,4),R(1.5,3.5)),STONE,W*R(.75,1.05));}
  for(int i=0;i<60;i++)Sp(V(R(-X+3,X-3),(i%2?1:-1)*R(44,300),5.5),V(R(1.5,3),R(1.2,2.4),.5),STONE,V(.66,.60,.50)*R(.8,1.15));
 }
 if(n=="troyes"||n=="chalons"){ // a small walled town: a ring of wall with towers, a gate to the south, and a church among the roofs
  bool T_=n=="troyes";V W(.84,.77,.63),Q(.94,.87,.73),rd(.53,.26,.16),rd2(.60,.34,.19),bl(.30,.35,.43);double rx=T_?188:172,ry=T_?158:146;int N=14;sd=T_?311:622;
  auto tw=[&](V c,double r,double h,bool red){C(c,c+V(0,0,h),r*1.08,r*.97,BRICK,W);C(c+V(0,0,h-1),c+V(0,0,h+4),r*1.03,r*1.17,BRICK,Q);C(c+V(0,0,h+4),c+V(0,0,h+4+r*1.9),r*1.25,.3,SLATE,red?rd:bl);B(c+V(0,-r*1.03,h*.5),V(1,.7,3.4),0,0,HIDE,dark);};
  auto pt=[&](double k){double a=-M_PI/2+(k+.5)*2*M_PI/N;double c=cos(a),q=sin(a);return V((c<0?-1:1)*pow(fabs(c),.72)*rx,(q<0?-1:1)*pow(fabs(q),.72)*ry,0);};
  for(int k=0;k<N-1;k++)cur_(pt(k),pt(k+1),26,3.6,W,Q);{V a=pt(N-1),b=pt(0);cur_(a,V(-28,-ry-4,0),26,3.6,W,Q);cur_(V(28,-ry-4,0),b,26,3.6,W,Q);}
  for(int k=0;k<N;k++)tw(pt(k),11.5,34,T_?k%2==0:k%4==1);
  tw(V(-25,-ry-6,0),15.5,43,T_);tw(V(25,-ry-6,0),15.5,43,T_);BX(V(0,-ry-5,0),V(14,9,18),BRICK,W);merl(V(-12,-ry-13,36),V(12,-ry-13,36),4,1.5,Q,4.2);B(V(0,-ry-14.2,9),V(8,.9,9),0,0,HIDE,dark);C(V(0,-ry-15,18),V(0,-ry-13.4,18),8,8,HIDE,dark);arch(0,-ry-15.1,18,9.3,Q);
  double cx_=T_?-10:14,cy=T_?36:24;
  if(T_){BX(V(cx_+22,cy,0),V(38,13,17),PLASTER,Q);GB(V(cx_+22,cy,34),15,40,18,M_PI/2,SLATE,bl);for(int i=0;i<5;i++)win(cx_-6+i*13,cy-13.2,12,2.2,11);BX(V(cx_-26,cy,0),V(13,13,36),BRICK,W);B(V(cx_-26,cy,46),V(13.8,13.8,.9),0,0,STONE,Q);win(cx_-26,cy-13.2,48,2.6,13);hip(V(cx_-26,cy,72),13,13,44,bl);C(V(cx_-26,cy,115),V(cx_-26,cy,127),.5,.4,GOLD,gild);}
  else {BX(V(cx_+20,cy,0),V(40,13,17),PLASTER,Q);GB(V(cx_+20,cy,34),15,42,18,M_PI/2,SLATE,rd);for(int i=0;i<5;i++)win(cx_-8+i*13,cy-13.2,12,2.2,11);for(double s:{-1.,1.}){V c(cx_-28,cy+s*13,0);BX(c,V(9.5,9.5,32),BRICK,W);win(c.x,c.y-9.7,44,2.2,11);hip(c+V(0,0,64),9.8,9.8,46,bl);C(c+V(0,0,109),c+V(0,0,119),.5,.4,GOLD,gild);}}
  for(int row=0;row<11;row++){double y0=-ry+34+row*27,x=-rx;while(x<rx){double w=R(8.5,12),l=R(8.5,11),h=R(11,18),gap=R(1.5,4.5);x+=w;double y=y0+R(-3,3);double e=pow(fabs(x)/(rx-22),2.8)+pow(fabs(y)/(ry-24),2.8);bool ok=e<1&&!(fabs(x)<9&&y<cy-16)&&!(x>cx_-50&&x<cx_+74&&fabs(y-cy)<(T_?25:30))&&R(0,1)>.05;
   double yaw=R(0,1)<.6?0:M_PI/2;V wl=R(0,1)<.5?V(.90,.83,.68)*R(.9,1.05):V(.80,.70,.54)*R(.9,1.08),rf=R(0,1)<(T_?.85:.45)?(R(0,1)<.5?rd:rd2)*R(.88,1.12):bl*R(.9,1.15);
   if(ok){BX(V(x,y,0),V(w,l,h*.5),PLASTER,wl);if(yaw==0)GB(V(x,y,h-.2),w*1.16,l*1.08,w*1.25,0,SLATE,rf);else GB(V(x,y,h-.2),l*1.14,w*1.06,l*1.15,M_PI/2,SLATE,rf);for(double q:{-.45,.45})B(V(x+q*w,y-l-.1,h*.62),V(1.1,.5,1.9),0,0,HIDE,dark);}x+=w+gap;}}
 }
 if(n=="reims"){ // the city across the river: a long wall on the quay, the cathedral, and roofs behind. 0,0 is the middle of the wall's foot
  V W(.84,.77,.63),Q(.94,.87,.73),rd(.53,.26,.16),rd2(.60,.33,.19),bl(.30,.35,.43);
  auto tw=[&](V c,double r,double h,bool red){C(c,c+V(0,0,h),r*1.08,r*.97,BRICK,W);C(c+V(0,0,h-1),c+V(0,0,h+4),r*1.03,r*1.17,BRICK,Q);C(c+V(0,0,h+4),c+V(0,0,h+4+r*1.9),r*1.25,.3,SLATE,red?rd:bl);B(c+V(0,-r*1.03,h*.5),V(1,.7,3.4),0,0,HIDE,dark);};
  for(int i=0;i<17;i++){if(i==8)continue;double a=-850+i*100;cur_(V(a,0,0),V(a+100,0,0),30,4,W,Q);}for(int i=0;i<18;i++){if(i==8||i==9)continue;tw(V(-850+i*100,0,0),13.5,40,i%4==1);}
  tw(V(-30,-2,0),19,50,false);tw(V(30,-2,0),19,50,false);BX(V(0,0,0),V(17,10,21),BRICK,W);merl(V(-15,-9,42),V(15,-9,42),5,1.5,Q,4.4);B(V(0,-10.2,10),V(9,.9,10),0,0,HIDE,dark);C(V(0,-11,20),V(0,-9.4,20),9,9,HIDE,dark);arch(0,-11.1,20,10.3,Q);B(V(0,-10.4,34),V(5,.5,5.5),0,0,CLOTH,V(.13,.25,.62));
  {size_t c0=cur.size();double y=92;for(double s:{-1.,1.}){V c(s*33,y,0);BX(c,V(17,17,68),BRICK,Q);for(double z:{44.,84.,118.})B(c+V(0,0,z),V(18.2,18.2,1.1),0,0,STONE,W);for(double q:{-7.,7.}){win(c.x+q,y-17.3,92,3.4,24);win(c.x+q,y-17.3,52,2.6,18);}for(double q:{-1.,1.})for(double t:{-1.,1.}){BX(c+V(q*16,t*16,100),V(3.6,3.6,20),BRICK,Q);hip(c+V(q*16,t*16,140),4.2,4.2,18,W*.92);}merl(c+V(-13,-17,136),c+V(13,-17,136),4,1.3,Q,4);
    C(V(c.x,y-18.6,14),V(c.x,y-17,14),9,9,HIDE,dark);B(V(c.x,y-17.8,7),V(9,.9,7),0,0,HIDE,dark);arch(c.x,y-18.7,14,11,Q);}
   BX(V(0,y-1,0),V(17,15,46),BRICK,Q);GB(V(0,y-1,92),19,15.5,20,0,SLATE,bl);C(V(0,y-18.2,20),V(0,y-16.4,20),11.5,11.5,HIDE,dark);B(V(0,y-17.4,10),V(11.5,.9,10),0,0,HIDE,dark);arch(0,y-18.4,20,13.5,Q);
   C(V(0,y-17.4,66),V(0,y-16,66),14,14,STONE,W);C(V(0,y-18,66),V(0,y-16.6,66),12,12,HIDE,V(.10,.16,.38));for(int k=0;k<12;k++){double t=k*M_PI/6;C(V(cos(t)*3,y-18.3,66+sin(t)*3),V(cos(t)*11.4,y-18.3,66+sin(t)*11.4),.6,.5,STONE,Q);}C(V(0,y-18.6,66),V(0,y-17.6,66),3,3,GOLD,gild);for(int k=-5;k<6;k++)Sp(V(k*3,y-16.6,85),V(1,1,2.8),STONE,Q);
   BX(V(0,y+88,0),V(21,74,40),BRICK,Q);GB(V(0,y+88,80),23,75,34,0,SLATE,bl);BX(V(0,y+104,0),V(56,16,36),BRICK,Q);GB(V(0,y+104,72),18,57,30,M_PI/2,SLATE,bl);for(int k=0;k<7;k++)for(double s:{-1.,1.}){V f(s*30,y+32+k*17,0);BX(f,V(3,3,27),BRICK,W);hip(f+V(0,0,54),3.4,3.4,13,W);}C(V(0,y+104,104),V(0,y+104,168),7,.4,SLATE,bl);C(V(0,y+104,167),V(0,y+104,178),.6,.5,GOLD,gild);for(size_t q=c0;q<cur.size();q++){Pr&o=cur[q];double k=1.75;o.a=o.a*k;if(o.k!=3)o.b=o.b*k;if(o.k==0||o.k==3||o.k==7){o.r*=k;o.s*=k;}}}
  auto church=[&](double x,double y,double k,V rf,V sp){BX(V(x+14*k,y,0),V(25*k,9*k,13*k),PLASTER,Q);GB(V(x+14*k,y,26*k),10.6*k,26*k,14*k,M_PI/2,SLATE,rf);for(int i=0;i<4;i++)win(x-2*k+i*11*k,y-9.1*k,10*k,1.7*k,8*k);BX(V(x-16*k,y,0),V(8.5*k,8.5*k,23*k),BRICK,W);hip(V(x-16*k,y,46*k),9.6*k,9.6*k,38*k,sp);C(V(x-16*k,y,83*k),V(x-16*k,y,94*k),.5,.4,GOLD,gild);};church(320,70,1.15,rd,bl);church(-330,90,1.2,bl,bl);church(610,110,1.1,rd,bl);church(-640,70,1.05,rd,bl);
  sd=4471;for(int row=0;row<9;row++){double ry=30+row*30;double x=-850+R(0,14);while(x<850){double w=R(8.5,12.5),l=R(9.5,12),h=R(11,18),gap=R(1.5,4);x+=w;double y=ry+R(-3,3);bool ok=fabs(x)>15&&!(fabs(x)<(y>230?118:82)&&y>98)&&!(x>286&&x<380&&fabs(y-70)<24)&&!(x>-366&&x<-278&&fabs(y-90)<24)&&!(x>576&&x<666&&fabs(y-110)<22)&&!(x>-672&&x<-588&&fabs(y-70)<22)&&R(0,1)>.07;
   double yaw=R(0,1)<.62?0:M_PI/2;V wl=R(0,1)<.5?V(.90,.83,.68)*R(.9,1.05):V(.80,.70,.54)*R(.9,1.08),rf=R(0,1)<.68?(R(0,1)<.5?rd:rd2)*R(.88,1.12):bl*R(.9,1.15);
   if(ok){BX(V(x,y,0),V(w,l,h*.5),PLASTER,wl);if(yaw==0)GB(V(x,y,h-.2),w*1.16,l*1.08,w*1.25,0,SLATE,rf);else GB(V(x,y,h-.2),l*1.14,w*1.06,l*1.15,M_PI/2,SLATE,rf);for(double q:{-.45,.45})B(V(x+q*w,y-l-.1,h*.62),V(1.1,.5,1.9),0,0,HIDE,dark);}x+=w+gap;}}
 }
 if(n=="orleans"){ // the city across the river: a long wall on the quay, the cathedral, and roofs behind. 0,0 is the middle of the wall's foot
  V W(.84,.77,.63),Q(.94,.87,.73),rd(.53,.26,.16),rd2(.60,.33,.19),bl(.30,.35,.43);
  auto tw=[&](V c,double r,double h,bool red){C(c,c+V(0,0,h),r*1.08,r*.97,BRICK,W);C(c+V(0,0,h-1),c+V(0,0,h+4),r*1.03,r*1.17,BRICK,Q);C(c+V(0,0,h+4),c+V(0,0,h+4+r*1.9),r*1.25,.3,SLATE,red?rd:bl);B(c+V(0,-r*1.03,h*.5),V(1,.7,3.4),0,0,HIDE,dark);};
  for(int i=0;i<17;i++){if(i==8)continue;double a=-850+i*100;cur_(V(a,0,0),V(a+100,0,0),30,4,W,Q);}for(int i=0;i<18;i++){if(i==8||i==9)continue;tw(V(-850+i*100,0,0),13.5,40,i%4==1);}
  tw(V(-30,-2,0),19,50,false);tw(V(30,-2,0),19,50,false);BX(V(0,0,0),V(17,10,21),BRICK,W);merl(V(-15,-9,42),V(15,-9,42),5,1.5,Q,4.4);B(V(0,-10.2,10),V(9,.9,10),0,0,HIDE,dark);C(V(0,-11,20),V(0,-9.4,20),9,9,HIDE,dark);arch(0,-11.1,20,10.3,Q);B(V(0,-10.4,34),V(5,.5,5.5),0,0,CLOTH,V(.13,.25,.62));
  {double x=-160,y=100;BX(V(x+50,y,0),V(62,17,26),BRICK,Q);GB(V(x+50,y,52),19,64,24,M_PI/2,SLATE,bl);for(int i=0;i<8;i++){win(x+2+i*13,y-17.2,26,2.4,15);FR(V(x+8.5+i*13,y-18,0),V(1.6,4,46),1,.4,BRICK,W);}for(double s:{-1.,1.}){V c(x-22,y+s*15,0);BX(c,V(13,13,46),BRICK,Q);for(double z:{30.,60.,88.})B(c+V(0,0,z),V(13.8,13.8,.9),0,0,STONE,W);win(c.x-4.5,c.y-13.2,64,2,14);win(c.x+4.5,c.y-13.2,64,2,14);merl(c+V(-13,-12,92),c+V(13,-12,92),4,1.2,Q,4);hip(c+V(0,0,92),11,11,34,bl);C(c+V(0,0,125),c+V(0,0,136),.5,.4,GOLD,gild);}C(V(x+66,y,70),V(x+66,y,118),5.5,.3,SLATE,bl);C(V(x+66,y,117),V(x+66,y,126),.5,.4,GOLD,gild);}
  auto church=[&](double x,double y,double k,V rf,V sp){BX(V(x+14*k,y,0),V(25*k,9*k,13*k),PLASTER,Q);GB(V(x+14*k,y,26*k),10.6*k,26*k,14*k,M_PI/2,SLATE,rf);for(int i=0;i<4;i++)win(x-2*k+i*11*k,y-9.1*k,10*k,1.7*k,8*k);BX(V(x-16*k,y,0),V(8.5*k,8.5*k,23*k),BRICK,W);hip(V(x-16*k,y,46*k),9.6*k,9.6*k,38*k,sp);C(V(x-16*k,y,83*k),V(x-16*k,y,94*k),.5,.4,GOLD,gild);};church(250,70,1.25,rd,bl);church(-480,80,1.1,bl,bl);church(560,110,1.15,rd,bl);
  sd=9917;for(int row=0;row<9;row++){double ry=30+row*30;double x=-850+R(0,14);while(x<850){double w=R(8.5,12.5),l=R(9.5,12),h=R(11,18),gap=R(1.5,4);x+=w;double y=ry+R(-3,3);bool ok=fabs(x)>15&&!(x>-212&&x<-36&&y>56&&y<136)&&!(x>216&&x<310&&fabs(y-70)<24)&&!(x>-512&&x<-426&&fabs(y-80)<22)&&!(x>526&&x<616&&fabs(y-110)<22)&&R(0,1)>.07;
   double yaw=R(0,1)<.62?0:M_PI/2;V wl=R(0,1)<.5?V(.90,.83,.68)*R(.9,1.05):V(.80,.70,.54)*R(.9,1.08),rf=R(0,1)<.68?(R(0,1)<.5?rd:rd2)*R(.88,1.12):bl*R(.9,1.15);
   if(ok){BX(V(x,y,0),V(w,l,h*.5),PLASTER,wl);if(yaw==0)GB(V(x,y,h-.2),w*1.16,l*1.08,w*1.25,0,SLATE,rf);else GB(V(x,y,h-.2),l*1.14,w*1.06,l*1.15,M_PI/2,SLATE,rf);for(double q:{-.45,.45})B(V(x+q*w,y-l-.1,h*.62),V(1.1,.5,1.9),0,0,HIDE,dark);}x+=w+gap;}}
 }
 if(n=="abbey"){ // Saint-Urbain: a church with a square tower, a cloister, and a garden wall with the gate left open
  V W(.90,.83,.67),Q(1.0,.93,.77),rd(.55,.28,.17),bl(.33,.37,.43);
  BX(V(-8,18,0),V(30,10,12),BRICK,W);GB(V(-8,18,24),11.8,31,15,M_PI/2,SLATE,rd);for(int i=0;i<5;i++){double x=-32+i*12;win(x,7.8,10,1.8,8);BX(V(x+6,7.4,0),V(1.3,1.6,10),BRICK,Q);}
  C(V(22,18,0),V(22,18,20),9.5,9.5,BRICK,W);C(V(22,18,20),V(22,18,31),11,.3,SLATE,rd);
  BX(V(-42,18,0),V(9.5,9.5,24),BRICK,Q);for(double z:{20.,36.})B(V(-42,18,z),V(10.2,10.2,.7),0,0,STONE,Q);for(double x:{-46.,-38.})win(x,8.3,38,1.6,6.5);B(V(-42,8.2,6),V(3.6,.7,6),0,0,HIDE,dark);arch(-42,7.8,11,4.4,Q);C(V(-42,7.8,11),V(-42,8.8,11),3.7,3.7,HIDE,dark);hip(V(-42,18,48),11.5,11.5,24,bl);C(V(-42,18,71),V(-42,18,82),.5,.4,GOLD,gild);B(V(-42,18,78),V(2.2,.4,.5),0,0,GOLD,gild);
  // cloister
  for(double s:{-1.,1.}){BX(V(12+s*26,-16,0),V(6,20,6.5),PLASTER,Q);GB(V(12+s*26,-16,13),7.6,21,7,0,SLATE,rd*1.05);}BX(V(12,-33,0),V(20,4,5.5),PLASTER,Q);GB(V(12,-33,11),5.6,21,5.5,M_PI/2,SLATE,rd);for(int i=0;i<7;i++){B(V(-2+i*4.6,-37.1,4.6),V(1.25,.6,3.4),0,0,HIDE,dark);}
  Sp(V(12,-12,2),V(4.5,4.5,6),HAY,V(.16,.33,.10));C(V(12,-22,0),V(12,-22,5),3.2,3,BRICK,Q);
  auto low=[&](V a,V b){V d=b-a;BX((a+b)*.5,V(len(d)*.5,1.5,4.5),BRICK,W,atan2(d.y,d.x));};low(V(-62,-44,0),V(-62,34,0));low(V(-62,-44,0),V(-40,-46,0));low(V(-24,-46,0),V(56,-46,0));low(V(56,-46,0),V(56,34,0));low(V(-62,34,0),V(56,34,0));for(double x:{-40.,-24.}){BX(V(x,-46,0),V(2.6,2.6,7),BRICK,Q);hip(V(x,-46,14),3.4,3.4,5,rd);}
 }
 if(n=="bridge"){ // an old stone bridge. The road runs from front to back
  V W(.72,.68,.60),Q(.82,.78,.69);double L=82,X=27;
  BX(V(0,0,0),V(X,L,2.6),BRICK,V(.62,.56,.46));for(double s:{-1.,1.}){BX(V(s*(X+2),0,0),V(2.4,L,5.2),BRICK,W);B(V(s*(X+2),0,10.8),V(3,L,.7),0,0,STONE,Q);for(double y:{-30.,0.,30.}){C(V(s*(X+4),y,0),V(s*(X+4),y,8),7.5,6.5,BRICK,W);C(V(s*(X+4),y,8),V(s*(X+4),y,12),6.5,1,STONE,Q);}for(double y:{-L,L}){BX(V(s*(X+2),y,0),V(4.2,4.2,7.5),BRICK,Q);hip(V(s*(X+2),y,15),5,5,5,Q*.8);}}
  for(int i=0;i<60;i++){Sp(V(R(-X+3,X-3),R(-L,L),5.1),V(R(1.5,3),R(1.2,2.4),.5),STONE,V(.66,.60,.50)*R(.8,1.15));}
 }
