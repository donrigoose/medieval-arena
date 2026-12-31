 // Helpers. Front is -y. One unit is one unit of the battlefield
 const V dark(.035,.03,.03),lead(.36,.40,.43),gild(.88,.62,.16);
 auto BX=[&](V c,V h,int m,V col,double yaw=0){B(c+V(0,0,h.z),h,yaw,0,m,col);}; // box standing on c
 auto FR=[&](V c,V h,double sx,double sy,int m,V col,double yaw=0){cur.push_back({6,c,h,yaw,sx,m,col,col,sy});}; // tapering block standing on c
 auto GB=[&](V c,double w,double l,double h,double yaw,int m,V col){cur.push_back({4,c,V(w,l,h),yaw,0,m,col,col,0});}; // gabled roof, ridge along local y
 auto merl=[&](V a,V b,int n,double t,V col,double h=4.4){V d=b-a;double L=len(d),yaw=atan2(d.y,d.x);for(int i=0;i<n;i++)BX(a+d*((i+.5)/n),V(L/n*.29,t,h*.5),BRICK,col,yaw);};
 auto rmerl=[&](V c,double r,int n,V col,double h=4){for(int i=0;i<n;i++){double a=(i+.5)*2*M_PI/n;BX(c+V(cos(a)*r,sin(a)*r,0),V(1.1,r*M_PI/n*.56,h*.5),BRICK,col,a);}};
 auto win=[&](double x,double y,double z,double w,double h){B(V(x,y,z+h*.5),V(w,.5,h*.5),0,0,HIDE,dark);C(V(x,y-.5,z+h),V(x,y+.5,z+h),w,w,HIDE,dark);}; // round-headed window on a front wall
 auto arch=[&](double x,double y,double z,double r,V col){for(int i=0;i<9;i++){double a=M_PI*i/8;B(V(x+cos(a)*r,y,z+sin(a)*r),V(.95,.8,r*.2),0,M_PI/2-a+M_PI/2,STONE,col);}}; // stones round the head of a doorway
 auto rtow=[&](V c,double r,double h,V col,int n=9){C(c,c+V(0,0,h),r*1.06,r*.97,BRICK,col);C(c+V(0,0,h-1),c+V(0,0,h+2.4),r*1.02,r*1.14,BRICK,col*1.05);C(c+V(0,0,h+2.2),c+V(0,0,h+2.9),r*.96,r*.96,PLANK,V(.55,.38,.2));T(c+V(0,0,h+2.6),V(0,0,1),r*1.05,1.1,BRICK,col*1.1);rmerl(c+V(0,0,h+2.6),r*1.05,n,col*1.12);B(c+V(0,-r*1.02,h*.55),V(.75,.6,2.6),0,0,HIDE,dark);};
 if(n=="english"){ // the White Tower
  V W(1.0,.94,.80),Q(1.08,1.02,.88);double X=39,Y=30,H=56;
  FR(V(0,0,0),V(X+4,Y+4,8),(X+.6)/(X+4),(Y+.6)/(Y+4),BRICK,W*.86);BX(V(0,0,0),V(X,Y,H*.5),BRICK,W);
  for(double z:{24.,41.}){B(V(0,0,z),V(X+.7,Y+.7,.6),0,0,STONE,Q);}
  for(int i=0;i<5;i++){double x=-24+i*12;BX(V(x,-Y-.6,0),V(1.7,1.3,H*.5-1),BRICK,Q);} for(int i=0;i<4;i++){double y=-20+i*13;for(double s:{-1.,1.})BX(V(s*(X+.6),y,0),V(1.3,1.7,H*.5-1),BRICK,Q);}
  for(int i=0;i<4;i++){double x=-18+i*12;win(x,-Y-.1,29,1.9,5.5);win(x,-Y-.1,45,1.5,4.2);if(i!=1&&i!=2)win(x,-Y-.1,13,.8,5);}
  BX(V(0,0,H),V(X-2.4,Y-2.4,.5),PLANK,V(.52,.37,.21));
  for(double s:{-1.,1.}){BX(V(0,s*(Y-1),H),V(X,1.3,1.6),BRICK,Q);BX(V(s*(X-1),0,H),V(1.3,Y,1.6),BRICK,Q);merl(V(-27,s*(Y-1),H+3),V(27,s*(Y-1),H+3),7,1.3,Q);merl(V(s*(X-1),-18,H+3),V(s*(X-1),18,H+3),5,1.3,Q);}
  // corner turrets with lead caps and gilded vanes; the north-east one is round, as in London
  for(double sx:{-1.,1.})for(double sy:{-1.,1.}){V c(sx*(X-1.5),sy*(Y-1.5),0);double h=H+15,r=8.4;if(sx>0&&sy>0){C(c,c+V(0,0,h),r+1.6,r+.6,BRICK,W);T(c+V(0,0,h),V(0,0,1),r,1.3,BRICK,Q);rmerl(c+V(0,0,h),r,9,Q,3.4);}
   else{BX(c,V(r,r,h*.5),BRICK,W);B(c+V(0,0,h),V(r+.9,r+.9,1),0,0,BRICK,Q);for(double s:{-1.,1.}){merl(c+V(-r,s*r,h+1),c+V(r,s*r,h+1),3,1,Q,3.2);merl(c+V(s*r,-r,h+1),c+V(s*r,r,h+1),3,1,Q,3.2);BX(c+V(s*(r-1.2),-r-.5,0),V(1.4,.9,h*.5-2),BRICK,Q);}}
   win(c.x,c.y-r-.1-(sx>0&&sy>0?1:0),H+3,1.5,4.6);if(sy<0){win(c.x,c.y-r-.1,34,1.1,4.6);win(c.x,c.y-r-.1,16,1.1,4.6);}
   C(c+V(0,0,h),c+V(0,0,h+3.4),6.9,7.2,GOLD,lead);Sp(c+V(0,0,h+3.6),V(7.3,7.3,6.4),GOLD,lead);C(c+V(0,0,h+8.4),c+V(0,0,h+14),2.7,.7,GOLD,lead*1.1);C(c+V(0,0,h+13),c+V(0,0,h+21),.55,.45,GOLD,gild);Sp(c+V(0,0,h+15.6),V(1.3,1.3,1.3),GOLD,gild);B(c+V(1.7,0,h+19.3),V(2,.35,1.2),0,0,GOLD,gild);}
  // timber stair up to the raised door
  B(V(0,-Y-.3,19),V(4,.8,5),0,0,HIDE,dark);C(V(0,-Y-1.1,24),V(0,-Y+.5,24),4,4,HIDE,dark);arch(0,-Y-1.4,24,4.9,Q);BX(V(0,-Y-5,12.6),V(7,5,.7),WOOD,LOG2);for(double x:{-6.,6.})C(V(x,-Y-9,0),V(x,-Y-9,18.5),.9,.9,WOOD,LOG);C(V(-6,-Y-9.2,18),V(6,-Y-9.2,18),.6,.6,WOOD,LOG2);
  for(int i=0;i<9;i++)BX(V(9+i*2.2,-Y-5.5,0),V(1.1,3.7,(13-i*1.42)*.5),WOOD,LOG2*(i%2?1.:.86));
 }
 if(n=="french"){ // Mont-Saint-Michel: ramparts, a village on the rock, the abbey and its spire
  V W(.70,.64,.53),Q(.80,.74,.62),G(.56,.51,.44),bl(.30,.35,.43);
  cur.push_back({7,V(0,4,-3),V(0,8,34),46,24,ROCK,V(.52,.47,.40),V(),11});
  // ring wall
  V pt[9]={V(-46,8,0),V(-45,-14,0),V(-31,-33,0),V(-11,-42,0),V(11,-42,0),V(31,-33,0),V(45,-14,0),V(46,8,0),V(36,28,0)};
  for(int i=0;i<8;i++){V a=pt[i],b=pt[i+1],d=b-a;double L=len(d),yaw=atan2(d.y,d.x);if(i!=3)BX((a+b)*.5,V(L*.5,2.4,8),BRICK,W,yaw);merl(a+V(0,0,16),b+V(0,0,16),max(2,(int)(L/6)),1.2,Q,yaw?3.6:3.6);}
  // gate between two towers
  BX(V(0,-42,0),V(11,3.2,11),BRICK,W);merl(V(-7,-44,22),V(7,-44,22),3,1.2,Q,3.6);B(V(0,-45.3,6),V(4.6,.7,6),0,0,HIDE,dark);C(V(0,-46,12),V(0,-44.6,12),4.6,4.6,HIDE,dark);arch(0,-46.2,12,5.4,Q);for(int i=-1;i<2;i++)C(V(i*2.6,-46.2,1),V(i*2.6,-46.2,15),.35,.35,IRON,V(.3,.2,.12));for(double z:{5.,9.,13.})C(V(-4.2,-46.2,z),V(4.2,-46.2,z),.35,.35,IRON,V(.3,.2,.12));
  rtow(V(-15,-41,0),8.6,24,W);rtow(V(15,-41,0),8.6,24,W);rtow(V(-42,-18,0),7.6,22,W,8);rtow(V(42,-18,0),7.6,22,W,8);
  // village houses climbing the rock
  auto house=[&](double x,double y,double z,double w,double l,double h,double yaw,V wall,V rf){BX(V(x,y,z-8),V(w,l,(h+8)*.5),PLASTER,wall,yaw);GB(V(x,y,z+h-.2),w*1.25,l*1.1,w*1.5,yaw,SLATE,rf);double c=cos(yaw),s=sin(yaw);B(V(x+s*l,y-c*l,z+h*.45),V(.9,.5,1.5),yaw,0,HIDE,dark);};
  V rd(.50,.25,.15);
  house(-27,-20,13,5,6,8,.25,Q,bl);house(-13,-27,12,5,6,8,.05,V(.82,.74,.58),rd);house(2,-28,12,4.6,6,7,-.05,Q,bl);house(16,-26,12,5,6,8,-.1,V(.80,.70,.55),rd);house(29,-18,13,5,6,8,-.3,Q,bl);
  house(-34,-3,14,4.8,6,8,.5,V(.8,.72,.57),rd);house(35,-1,14,4.8,6,8,-.5,Q,rd);house(-19,-13,20,4.8,5.6,8,.15,Q,bl);house(21,-11,20,4.8,5.6,8,-.2,V(.82,.74,.58),bl);
  // abbey: tall buttressed base, church on top, crossing tower and spire
  FR(V(0,8,14),V(25,20,28),.94,.94,BRICK,G);for(int i=0;i<6;i++){double x=-20+i*8;FR(V(x,-12.4,14),V(1.6,2.6,26),1,.4,BRICK,W);}for(int i=0;i<5;i++)win(-16+i*8,-11.6,28,1.5,6);
  merl(V(-23,-10.4,42),V(23,-10.4,42),9,1,Q,2.6);
  BX(V(0,9,42),V(21,8,7.5),BRICK,Q);GB(V(0,9,57),9.6,22,10.5,M_PI/2,SLATE,bl);for(int i=0;i<6;i++){double x=-17.5+i*7;if(fabs(x)>5)win(x,.8,46,1.2,5.4);if(fabs(x)>4)C(V(x+3.4,-5,42),V(x+3.4,1.4,55),.8,.7,BRICK,W);}
  BX(V(0,8,42),V(6.6,15,7.5),BRICK,Q);GB(V(0,8,57),8,16,9.5,0,SLATE,bl);win(0,-7.1,45,2.3,7);T(V(0,-7.3,59.5),V(0,1,0),2,.7,STONE,Q);Sp(V(0,-7,59.5),V(1.9,.8,1.9),HIDE,dark);
  BX(V(0,9,57),V(6.6,6.6,13),BRICK,Q);for(double x:{-2.7,2.7}){win(x,2.3,68,1.4,8);}B(V(0,9,83),V(7.3,7.3,1),0,0,BRICK,Q*1.05);for(double sx:{-1.,1.})for(double sy:{-1.,1.})C(V(sx*6.3,9+sy*6.3,83),V(sx*6.3,9+sy*6.3,93),1.4,.2,SLATE,bl*1.1);
  FR(V(0,9,84),V(6,6,40),.05,.05,SLATE,bl);C(V(0,9,122),V(0,9,130),.7,.5,GOLD,gild);Sp(V(0,9,131.5),V(1.5,1.2,2.4),GOLD,gild);for(double s:{-1.,1.})B(V(s*2,9,133),V(1.7,.35,.9),0,s*-.6,GOLD,gild);
 }
 if(n=="scottish"){ // Stirling: a low grey fortress on a dark crag
  V W(.50,.49,.46),Q(.60,.585,.54),K(.27,.27,.275),sl(.25,.27,.30),Hn(.66,.58,.43);
  cur.push_back({7,V(0,2,-3),V(0,5,25),49,41,ROCK,K,V(),3});cur.push_back({7,V(-28,-14,-3),V(-26,-10,22),21,15,ROCK,K,V(),31});cur.push_back({7,V(29,-13,-3),V(27,-9,21),20,14,ROCK,K*.95,V(),57});
  double z=24;
  V pt[8]={V(-41,-6,0),V(-30,-20,0),V(-14,-25,0),V(14,-25,0),V(30,-20,0),V(41,-6,0),V(38,25,0),V(-38,25,0)};
  for(int i=0;i<8;i++){V a=pt[i],b=pt[(i+1)%8],d=b-a;double L=len(d),yaw=atan2(d.y,d.x);BX((a+b)*.5+V(0,0,z-12),V(L*.5+.6,2.3,12.5),BRICK,W,yaw);merl(a+V(0,0,z+13),b+V(0,0,z+13),max(2,(int)(L/6.4)),1.2,Q,4);}
  BX(V(0,2,z-6),V(36,24,3.4),STONE,V(.36,.33,.27));
  // forework: gate between two great drum towers, and a ramp up the rock
  BX(V(0,-26,z-10),V(9,4.4,15),BRICK,W);merl(V(-6,-29.6,z+20),V(6,-29.6,z+20),3,1.2,Q,4);BX(V(0,-26,z+19),V(8,3.4,.5),PLANK,V(.5,.36,.2));B(V(0,-30.6,z+4),V(3.8,.7,5),0,0,HIDE,dark);C(V(0,-31.3,z+9),V(0,-30,z+9),3.8,3.8,HIDE,dark);arch(0,-31.5,z+9,4.6,Q);for(int i=-1;i<2;i++)C(V(i*2.2,-31.5,z),V(i*2.2,-31.5,z+12),.32,.32,IRON,V(.3,.2,.12));
  for(int i=0;i<13;i++)BX(V(0,-32-i*1.55,0),V(6.4-.05*i,1,(24-i*1.8)*.5),STONE,V(.40,.37,.32)*(i%2?1.:.9));
  rtow(V(-15,-27,z-14),9.6,41,W,10);rtow(V(15,-27,z-14),9.6,41,W,10);rtow(V(-39,-9,z-14),7.4,33,W,8);rtow(V(39,-9,z-14),7.4,33,W,8);
  // hall, chapel and palace with stepped gables
  auto hall=[&](double x,double y,double w,double l,double h,double yaw,V wall){BX(V(x,y,z),V(w,l,h*.5),PLASTER,wall,yaw);GB(V(x,y,z+h),w*1.02,l*.95,w*1.15,yaw,SLATE,sl);double c=cos(yaw),s=sin(yaw);for(double e:{-1.,1.}){for(int i=0;i<5;i++){double ww=w*(1-i*.2);BX(V(x-s*e*l*.97,y+c*e*l*.97,z+h-1),V(ww,1.1,(1+(i+1)*w*.25)*.5),BRICK,Q,yaw);}BX(V(x-s*e*l*.97,y+c*e*l*.97,z+h+w*1.1),V(1.6,1.3,3.4),BRICK,Q,yaw);}};
  hall(-3,16,8.5,27,18,M_PI/2,Hn);for(int i=0;i<6;i++)win(-25+i*8.8,7.3,z+8,1.4,6);
  hall(27,6,6.5,11,12,0,Q);hall(-26,1,6.2,9,11,0,Q);win(27,-5.4,z+5,1.2,4);win(-26,-8.4,z+4,1.2,4);
  C(V(-34,22,z),V(-34,22,z+34),5.4,5,BRICK,W);C(V(-34,22,z+33),V(-34,22,z+47),6.4,.3,SLATE,sl);Sp(V(-34,22,z+48),V(1,1,1.4),GOLD,gild);
  C(V(33,23,z),V(33,23,z+27),4.6,4.3,BRICK,W);C(V(33,23,z+26),V(33,23,z+38),5.6,.3,SLATE,sl);Sp(V(33,23,z+39),V(1,1,1.4),GOLD,gild);
 }
 if(n=="aztec"){ // the Templo Mayor: a stepped pyramid with two stairways and two shrines
  V W(.74,.68,.55),Q(.86,.80,.67),rd(.58,.10,.07),bu(.10,.36,.50),gr(.06,.34,.16),tq(.08,.46,.46);double hx=50,hy=43,z=0,h=12.5,st=6.6;
  for(int i=0;i<4;i++){double a=hx-i*st,b=hy-i*st;V c(0,i*1.2,z);FR(c,V(a,b,h),(a-2.6)/a,(b-2.6)/b,BRICK,W*(1-.03*i));B(c+V(0,0,h-1.3),V(a-1.6,b-1.6,1.3),0,0,PLASTER,Q);B(c+V(0,0,h-3.4),V(a-1.9,b-1.9,.55),0,0,PLASTER,rd);
   for(double s:{-1.,1.})for(int k=0;k<4;k++){double x=s*(25+k*6);if(fabs(x)<a-4){Sp(c+V(x,-b+.6+(h*.45)*2.6/h,h*.45),V(1.5,1.3,1.5),PLASTER,k%2?rd:Q);}}z+=h;}
  double T0=z,fy=-hy+3*st+3.6-3; // edge of the top platform
  // two stairways side by side, with sloping walls between and beside them
  int N=22;double y0=-hy-8,y1=fy+1.5;for(int i=0;i<N;i++){double zt=T0*(i+1)/N,y=y0+(y1-y0)*i/N;for(double s:{-1.,1.})B(V(s*9.4,(y+y1+4)*.5,zt*.5),V(7.4,(y1+4-y)*.5,zt*.5),0,0,PLASTER,Q*(i%2?.97:.86));}
  for(double x:{-18.6,0.,18.6}){double L=sqrt((y1-y0)*(y1-y0)+T0*T0);V a(x,y0-.5,1.4),b(x,y1,T0+1.4);for(double o:{-.9,.9})C(a+V(o,0,0),b+V(o,0,0),1.5,1.5,PLASTER,rd);BX(V(x,y1+1,T0-3),V(2.3,2.3,3.4),PLASTER,Q);BX(V(x,y0-1,0),V(2.7,3,2.2),STONE,W);
   Sp(V(x,y0-5.4,3.2),V(3.2,4.4,2.9),PLASTER,gr);Sp(V(x,y0-9,2.4),V(2.2,2.4,1.5),PLASTER,gr*1.25);for(double s:{-1.,1.}){Sp(V(x+s*2,y0-6.4,5.2),V(1.1,1.1,1.1),GOLD,gild);C(V(x+s*1.2,y0-10.4,2),V(x+s*1.2,y0-10.8,.4),.45,.1,PLASTER,Q*1.1);}for(int k=0;k<5;k++){double a=(k-2)*.5;C(V(x,y0-2.4,4),V(x+sin(a)*5.4,y0-1.8,4+cos(a)*5),.9,.4,FEATHER,k%2?rd:tq);}}
  // shrines
  for(double s:{-1.,1.}){V col=s<0?rd:bu,c(s*13.4,13.5,T0);BX(c,V(11,9.5,8.5),PLASTER,Q);B(c+V(0,0,2),V(11.4,9.9,2),0,0,PLASTER,col);B(c+V(0,-9.5,8),V(5.2,.8,6),0,0,HIDE,dark);for(double q:{-1.,1.})B(c+V(q*6.1,-9.8,8),V(.95,.9,6.6),0,0,PLASTER,col);B(c+V(0,-9.8,14.8),V(7.4,.9,1.1),0,0,PLASTER,col);
   B(c+V(0,0,17.4),V(12,10.5,.9),0,0,PLASTER,col);FR(c+V(0,0,18),V(11.4,9.9,17),.66,.6,PLASTER,Q);for(int k=0;k<3;k++){double zz=20.5+k*4.6,f=1-(zz-18)/17*.34,f2=1-(zz-18)/17*.4;B(c+V(0,0,zz),V(11.4*f+.25,9.9*f2+.25,1.15),0,0,PLASTER,col);}
   for(int k=0;k<6;k++){double x=-7.6+k*3.04;Sp(c+V(x,-9.9*(1-9.8/17*.4)-.2,27.6),V(.95,.8,.95),PLASTER,V(.93,.9,.8));}
   B(c+V(0,0,35.6),V(8.3,6.7,.9),0,0,PLASTER,col);for(int k=0;k<5;k++){double x=-6.4+k*3.2;for(double q:{-1.,1.}){B(c+V(x,q*5.6,38.2),V(.9,.8,1.9),0,0,PLASTER,Q);B(c+V(x,q*5.6,40.2),V(1.35,.8,.6),0,0,PLASTER,col);}}}
  // braziers at the head of the stairs
  for(double s:{-1.,1.}){C(V(s*25,-13,T0),V(s*25,-13,T0+5),2,3.2,STONE,W);Sp(V(s*25,-13,T0+5.4),V(2.6,2.6,1.2),ASH,V(.5,.16,.05));}
 }
 if(n=="ming"){ // Shanhai Pass: the gate fort where the Great Wall meets the sea
  V W(.56,.54,.50),Q(.68,.655,.60),pl(.86,.80,.68),rd(.48,.055,.035),tl(.27,.31,.28),tl2(.20,.24,.21),yl(.86,.55,.06);double H=30;
  // the wall runs into the fort from both sides
  for(double s:{-1.,1.}){FR(V(s*44,6,0),V(11,10,22),.98,.86,BRICK,W*.95);merl(V(s*36,-2.6,22),V(s*54,-2.6,22),3,1.1,Q,4);merl(V(s*36,14.6,22),V(s*54,14.6,22),3,1.1,Q,4);}
  FR(V(0,0,0),V(42,33,H),.93,.90,BRICK,W);B(V(0,0,H),V(39.6,30.3,1.1),0,0,STONE,Q);BX(V(0,0,H+.6),V(37.6,28.4,.5),STONE,V(.56,.50,.41));
  for(double s:{-1.,1.}){BX(V(0,s*29.4,H+.5),V(39,1.1,1.5),BRICK,Q);BX(V(s*38.4,0,H+.5),V(1.1,29.4,1.5),BRICK,Q);merl(V(-39,s*29.4,H+3.4),V(39,s*29.4,H+3.4),11,1.1,Q,4.6);merl(V(s*38.4,-26,H+3.4),V(s*38.4,26,H+3.4),7,1.1,Q,4.6);}
  // gate
  B(V(0,-32.6,8.5),V(7,2.2,8.5),0,0,HIDE,dark);C(V(0,-34.7,16),V(0,-29,16),7,7,HIDE,dark);arch(0,-32.4,16,8.2,Q*1.08);for(double s:{-1.,1.}){B(V(s*3.4,-34.0,8),V(3.2,.6,8),0,0,WOOD,V(.42,.06,.035));for(int i=0;i<3;i++)for(int j=0;j<4;j++)Sp(V(s*(1.6+i*1.8),-34.8,3+j*3.6),V(.5,.45,.5),GOLD,gild);C(V(s*13.5,-34.6,21.5),V(s*13.5,-33.6,24.5),.3,.3,ROPE,RP);Sp(V(s*13.5,-35.2,19),V(2.4,2.4,2.8),CLOTH,V(.72,.07,.04));C(V(s*13.5,-35.2,16.2),V(s*13.5,-35.2,13.6),.6,.9,CLOTH,yl);}
  B(V(0,-31.2,26.2),V(9.5,.6,2.6),0,-0,WOOD,V(.09,.05,.04));B(V(0,-31.6,26.2),V(8.6,.5,1.8),0,0,GOLD,gild*.8);
  // gate tower: two storeys under sweeping tiled roofs
  double y=6,z=H+1;
  auto roof=[&](double zz,double w,double d,double h,double sx,double sy){FR(V(0,y,zz),V(w,d,h),sx,sy,SLATE,tl);B(V(0,y,zz),V(w,d,.55),0,0,WOOD,rd*.8);for(double a:{-1.,1.})for(double b:{-1.,1.}){V e(a*w,y+b*d,zz+.4),m(a*w*(sx*.5+.5),y+b*d*(sy*.5+.5),zz+h*.5),t(a*w*sx,y+b*d*sy,zz+h);C(t,m,1.0,1.0,SLATE,tl2);C(m,e,1.0,1.1,SLATE,tl2);C(e,e+V(a*2.6,b*2.2,2.8),1.1,.35,SLATE,tl2);}};
  BX(V(0,y,z),V(27,14,1),STONE,Q);BX(V(0,y,z+1),V(23,10.5,7),PLASTER,pl);for(int i=0;i<7;i++){double x=-25.5+i*8.5;C(V(x,y-13.2,z+1),V(x,y-13.2,z+15.4),1.05,1.0,CLOTH,rd);}for(double s:{-1.,1.})for(int i=0;i<3;i++)C(V(s*25.5,y-4+i*8.6,z+1),V(s*25.5,y-4+i*8.6,z+15.4),1.05,1.0,CLOTH,rd);
  B(V(0,y-13.2,z+14.6),V(26.4,.8,1.1),0,0,CLOTH,V(.05,.25,.24));for(int i=0;i<6;i++){double x=-21.2+i*8.5;B(V(x,y-10.8,z+7.2),V(3,.4,5.4),0,0,WOOD,rd);B(V(x,y-11.1,z+9),V(2.3,.3,2.9),0,0,HIDE,V(.12,.08,.05));}
  roof(z+15.4,33,19.5,6.5,.72,.56);
  double z2=z+21.4;BX(V(0,y,z2-1),V(21,8.6,6.6),PLASTER,pl);for(int i=0;i<6;i++){double x=-21.5+i*8.6;C(V(x,y-10,z2-1),V(x,y-10,z2+12.4),.95,.9,CLOTH,rd);}B(V(0,y-10,z2+11.6),V(22.3,.7,1),0,0,CLOTH,V(.05,.25,.24));C(V(-21.5,y-10,z2+2.8),V(21.5,y-10,z2+2.8),.5,.5,CLOTH,rd);for(int i=0;i<5;i++)if(i!=2){double x=-17.2+i*8.6;B(V(x,y-8.9,z2+6),V(2.8,.4,4),0,0,WOOD,rd);}
  B(V(0,y-9.6,z2+7),V(4.4,.6,3),0,0,WOOD,V(.09,.05,.04));B(V(0,y-10.0,z2+7),V(3.7,.5,2.3),0,0,GOLD,gild*.85);
  roof(z2+12.4,28.5,16,6,.78,.50);GB(V(0,y,z2+17.8),8.6,22,8,M_PI/2,SLATE,tl);C(V(-22,y,z2+26),V(22,y,z2+26),1.25,1.25,SLATE,tl2);for(double s:{-1.,1.}){C(V(s*21.5,y,z2+25.8),V(s*23.6,y,z2+29.8),1.6,.7,SLATE,tl2);C(V(s*23.6,y,z2+29.8),V(s*21.4,y,z2+31.4),.8,.35,SLATE,tl2);for(double b:{-1.,1.})C(V(s*22,y,z2+25.8),V(s*22,y+b*8,z2+18),.9,.9,SLATE,tl2);}
  // yellow banners on the front corners
  for(double s:{-1.,1.}){C(V(s*30,-28,H),V(s*30,-28,H+19),.5,.4,WOOD,LOG);B(V(s*30+2.2,-28.2,H+12.5),V(2.2,.25,5.6),0,0,CLOTH,yl);}
 }

 if(n.substr(0,4)=="wall"){ // The Great Wall behind the Ming base: wall0 for the player at the bottom of the map, wall1 for the one at the top. x=0 is the base; y is ground distance / .707
  bool top=n=="wall1";double sg=top?1:-1,H=38.5,Td=17.5;bs=1.75;V W=V(.56,.54,.50)*.95,Q(.68,.655,.60);V br(.34,.22,.055),wd(.30,.14,.055),walk(.60,.54,.44);
  // the line it follows on one side of the fort, in ground units: out of the fort's flank, round and down to the first tower, then winding along the edge of the trees and in among them. index.html blocks the same line
  double P[][2]={{70,top?7.4:-7.4},{90,top?7.4:-7.4},{108,top?7.4:-7.4},{134,top?4.:-9.},{168,top?6.:0.},{200,20},{228,48},{254,80},{284,106},{318,121},{350,128},{395,140},{440,143},{485,133},{530,127},{575,133},{615,145},{655,146},{690,136},{720,134},{748,152},{774,186},{796,236},{808,300}};const int NP=sizeof(P)/sizeof(P[0]);
  auto pt=[&](double t){int i=min(NP-2,max(0,(int)t));double f=t-i;auto g=[&](int k,int c){k=max(0,min(NP-1,k));return P[k][c];};auto cr=[&](int c){double a=g(i-1,c),b=g(i,c),d=g(i+1,c),e=g(i+2,c);return b+.5*f*(d-a+f*(2*a-5*b+4*d-e+f*(3*(b-d)+e-a)));};return V(cr(0),sg*cr(1)/.707,0);};
  vector<V> L;{V q=pt(0);L.push_back(q);double need=6.5,run=0;for(double t=0;t<NP-1.0;t+=.004){V p=pt(t);run+=len(p-q);q=p;if(run>=need){L.push_back(p);run=0;}}}
  auto turn=[&](V p,double s){return V(p.x*s,p.y,p.z);};
  // same height, batter, bricks and battlements as the stub of wall on the fort, carrying on its courses and its rhythm of merlons
  for(double s:{-1.,1.}){double arc=L[0].x-77,next=99.75-77;for(size_t i=0;i+1<L.size();i++){V a=turn(L[i],s),b=turn(L[i+1],s),d=b-a,m=(a+b)*.5;double l=len(d),yaw=atan2(d.y,d.x);FR(m,V(l*.5+2.4,Td,H),1,.86,BRICK,W,yaw);cur.back().c2=V(arc+l*.5,1,0);
    while(next<arc+l){V c=a+d*((next-arc)/l),nn(-sin(yaw),cos(yaw),0);for(double q:{-1.,1.})BX(c+nn*(q*15.05)+V(0,0,H),V(3.05,1.93,3.5),BRICK,Q,yaw);next+=10.5;}arc+=l;}}
  auto twr=[&](double x,double y){double X=27,Y=25,h=59;FR(V(x,y,0),V(X+2.4,Y+2.4,h),X/(X+2.4),Y/(Y+2.4),BRICK,W);B(V(x,y,h),V(X+1,Y+1,1.1),0,0,STONE,Q);BX(V(x,y,h+1),V(X-1.4,Y-1.4,.4),STONE,walk);
   for(double s:{-1.,1.}){merl(V(x-X,y+s*(Y-.4),h+3),V(x+X,y+s*(Y-.4),h+3),5,1.93,Q,7);merl(V(x+s*(X-.4),y-Y,h+3),V(x+s*(X-.4),y+Y,h+3),5,1.93,Q,7);BX(V(x,y+s*(Y-.4),h+1),V(X,1.93,1),BRICK,Q);BX(V(x+s*(X-.4),y,h+1),V(1.93,Y,1),BRICK,Q);}
   for(double q:{-14.,0.,14.}){win(x+q,y-Y-1.4,42,2.9,6);arch(x+q,y-Y-1.5,48,3.6,Q);}
   C(V(x+17,y+11,h),V(x+17,y+11,h+25),.55,.45,WOOD,LOG);B(V(x+21,y+11,h+20.5),V(3.8,.3,3.4),0,0,CLOTH,V(.86,.55,.05));};
  // a bronze gun on a wooden carriage, pointing along f
  auto gun=[&](V c,V f,double k){f=norm(f);V r(f.y,-f.x,0);double yaw=atan2(r.y,r.x);auto at=[&](double px,double py,double pz){return c+r*(px*k)+f*(py*k)+V(0,0,pz*k);};for(double s:{-1.,1.}){T(at(s*3.8,-1,3.2),r,2.7*k,.65*k,WOOD,wd);C(at(s*3.3,-1,3.2),at(s*4.4,-1,3.2),.9*k,.9*k,IRON,V(.1,.09,.08));for(int i=0;i<3;i++){double a=i*M_PI/3;C(at(s*3.8,-1+cos(a)*2.6,3.2+sin(a)*2.6),at(s*3.8,-1-cos(a)*2.6,3.2-sin(a)*2.6),.32*k,.32*k,WOOD,wd);}B(at(s*1.9,-3.5,3.6),V(.7*k,5.5*k,.9*k),yaw,0,WOOD,wd*1.2);}C(at(-3.6,-1,3.2),at(3.6,-1,3.2),.6*k,.6*k,WOOD,wd);
   V a=at(0,-6,5),b=at(0,11,7.4),d=norm(b-a);C(a,b,2.5*k,1.75*k,GOLD,br);for(double t:{.02,.35,.68,.97})T(a+(b-a)*t,d,(2.55-t*.75)*k,.5*k,GOLD,br*1.25);Sp(a-d*(2.6*k),V(1.1*k,1.1*k,1.1*k),GOLD,br);C(b,b+d*(.6*k),1.15*k,1.15*k,HIDE,dark);};
  for(double s:{-1.,1.}){for(double x:{350.,690.}){double y=0;for(V p:L)if(p.x<=x)y=p.y;twr(s*x,y);}
   for(double x:{146.,196.,240.,296.,430.,490.,550.,612.})for(size_t i=1;i+1<L.size();i++)if(L[i-1].x<x&&L[i].x>=x){V a=turn(L[i-1],s),b=turn(L[i+1],s),d=norm(b-a),f(-d.y,d.x,0);if(f.y*sg>0)f=f*-1;gun(turn(L[i],s)-f*1.5+V(0,0,H+.2),f,1.55);break;}
   gun(V(s*392,sg*142,0),V(0,-sg,0),2.1);for(int i=0;i<4;i++)Sp(V(s*392+15+(i%3)*4.4,sg*146,2.2+(i/3)*3.6),V(2.3,2.3,2.3),IRON,V(.09,.09,.1));} // one more on the ground beside it, with its shot
 }
