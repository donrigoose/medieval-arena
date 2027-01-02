 // Buildings of the campaign maps. Front is -y, as in models.inc, whose helpers these use
 auto hip=[&](V c,double x,double y,double h,V col){FR(c,V(x,y,h),.04,.04,SLATE,col);}; // four-sided roof
 auto cone_=[&](V c,double r,double h,V col){C(c,c+V(0,0,h),r,.3,SLATE,col);C(c+V(0,0,h-.5),c+V(0,0,h+5),.35,.25,GOLD,gild);Sp(c+V(0,0,h+2),V(.9,.9,.9),GOLD,gild);};
 auto cur_=[&](V a,V b,double h,double t,V w,V q){V d=b-a;double L=len(d),yaw=atan2(d.y,d.x);BX((a+b)*.5,V(L*.5,t,h*.5),BRICK,w,yaw);merl(a+V(0,0,h),b+V(0,0,h),max(2,(int)(L/6.5)),t*.5,q,3.8);};
 if(n=="chinon"){ // pale stone on a low ridge, blue slate roofs, and the tall thin clock tower over the gate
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
 if(n=="towngate"){ // Vaucouleurs: an old red-roofed gate in a plain town wall
  V W(.74,.67,.55),Q(.84,.77,.64),rd(.52,.25,.15);
  cur_(V(-140,0,0),V(-22,0,0),19,3,W,Q);cur_(V(22,0,0),V(140,0,0),19,3,W,Q);
  for(double s:{-1.,1.}){double x=s*20;C(V(x,0,0),V(x,0,31),10.5,9.6,BRICK,W);C(V(x,0,30),V(x,0,34),10,11,BRICK,Q);C(V(x,0,34),V(x,0,52),12,.3,SLATE,rd);B(V(x,-10.1,17),V(.8,.6,2.8),0,0,HIDE,dark);C(V(s*92,0,0),V(s*92,0,26),9,8.3,BRICK,W);C(V(s*92,0,26),V(s*92,0,40),10.4,.3,SLATE,rd);}
  BX(V(0,0,0),V(12,6.5,14),BRICK,W);merl(V(-10,-6,28),V(10,-6,28),4,1.2,Q,3.8);merl(V(-10,6,28),V(10,6,28),4,1.2,Q,3.8);B(V(0,-6.5,6.5),V(6,.8,6.5),0,0,HIDE,dark);C(V(0,-7.2,13),V(0,-5.8,13),6,6,HIDE,dark);arch(0,-7.3,13,7,Q);
  BX(V(-62,24,0),V(9,12,9),PLASTER,Q);GB(V(-62,24,18),11.5,13.5,11,0,SLATE,rd);BX(V(58,26,0),V(8,11,8),PLASTER,Q*.95);GB(V(58,26,16),10.5,12.5,10,0,SLATE,rd*1.1);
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
