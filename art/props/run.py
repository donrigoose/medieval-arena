import subprocess,numpy as np,json,struct,sys
from PIL import Image
D={'palisade':(-46,-42,70,34),'palisade2':(-46,-44,70,34),'stakes':(-40,-32,60,26),'torch':(-10,-36,40,24),'brazier':(-12,-24,30,18),'arrowA':(-14,-20,18,12),'arrowB':(-6,-20,26,12),'arrowC':(-8,-24,20,10),'arrowD':(-10,-14,18,14),'volley':(-36,-34,40,24),'volley2':(-30,-32,46,22),'tent':(-32,-34,58,34),'sword':(-12,-24,22,12),'helmet':(-9,-10,16,11),'barrel':(-10,-18,36,20),'cart':(-32,-28,52,28),'fire':(-15,-15,20,16),'catapult':(-44,-36,56,28),'stones':(-14,-18,24,14)}
for c in('french','english','scottish'):D['shield-'+c]=(-12,-10,16,11);D['tent-'+c]=(-44,-60,90,52)
D['shield-ming']=(-12,-12,16,14);D['tent-ming']=D['tent-french'];D['shield-aztec']=(-13,-13,18,16);D['tent-aztec']=(-44,-62,90,52)
im={}
for n,b in D.items():
    subprocess.run(['./props',n,*map(str,b)],check=True);d=open(n+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);im[n]=Image.frombytes('RGBA',(w,h),d[8:])
# trim, then pack into one sheet
items=[]
for n,i in im.items():
    a=np.asarray(i.getchannel('A'));y,x=np.where(a>6);x0,x1,y0,y1=x.min(),x.max()+1,y.min(),y.max()+1;items.append((n,i.crop((x0,y0,x1,y1)),x0+D[n][0]*3,y0+D[n][1]*3))
items.sort(key=lambda t:-t[1].height);W=1024;x=y=r=0;pos={}
for n,i,ox,oy in items:
    if x+i.width>W:x=0;y+=r+2;r=0
    pos[n]=(x,y,i.width,i.height,int(ox),int(oy));x+=i.width+2;r=max(r,i.height)
S=Image.new('RGBA',(W,y+r),(0,0,0,0))
for n,i,_,_ in items:S.paste(i,pos[n][:2])
S.save('/home/claude/repo/medieval-arena-app/units/props.webp',quality=86,method=6);json.dump(pos,open('pos.json','w'));B=Image.new('RGB',S.size,(118,140,78));B.paste(S,(0,0),S);B.save('sheet.png');print(S.size)
