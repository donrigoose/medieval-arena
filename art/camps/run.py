# Renders every camp piece and packs them into units/camps.webp. Needs ./props built from art/props/props.cpp in the current folder
import subprocess,numpy as np,json,struct,sys
from PIL import Image
D={'palisade-side':(-14,-62,56,50),'post':(-16,-52,60,40),'gate':(-84,-58,116,52),'hall-french':(-44,-66,100,46),'hall-english':(-38,-64,90,48),'hall-scottish':(-40,-58,88,42),'hall-ming':(-52,-58,90,60),'hall-aztec':(-48,-66,98,46),'ridge-english':(-32,-34,58,36),'ridge-french':(-32,-34,58,36),'ridge-scottish':(-32,-34,58,36),'bothy':(-30,-32,56,30),'lances':(-32,-42,64,26),'bows':(-30,-42,58,28),'butts':(-32,-34,54,28),'wagon':(-34,-34,66,34),'forge':(-28,-38,72,40),'horses':(-42,-36,62,38),'ponies':(-36,-34,54,34),'steeds':(-36,-36,54,34),'chargers':(-42,-36,62,38),'cattle':(-34,-30,52,30),'pikes':(-32,-46,64,30),'cookpot':(-32,-28,48,24),'woodpile':(-22,-24,46,24),'stores':(-32,-26,40,24),'granary':(-28,-36,48,26),'awning-aztec':(-28,-30,54,28),'clubs':(-30,-34,48,28),'drums-aztec':(-26,-28,44,22),'drums-ming':(-22,-34,48,24),'guns-ming':(-36,-28,52,32),'halberds':(-30,-42,62,28)}
for c in('french','english','scottish','aztec','ming'):D['banners-'+c]=(-46,-52,86,40)
im={};only=sys.argv[1:]
for n,b in D.items():
    if not only or n in only:subprocess.run(['./props',n,*map(str,b)],check=True)
    d=open(n+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);im[n]=Image.frombytes('RGBA',(w,h),d[8:])
items=[]
for n,i in im.items():
    a=np.asarray(i.getchannel('A'));y,x=np.where(a>6);x0,x1,y0,y1=x.min(),x.max()+1,y.min(),y.max()+1
    if x0==0 or y0==0 or x1==a.shape[1] or y1==a.shape[0]:print('touches the edge:',n,x0,y0,a.shape[1]-x1,a.shape[0]-y1)
    items.append((n,i.crop((x0,y0,x1,y1)),x0+D[n][0]*3,y0+D[n][1]*3))
items.sort(key=lambda t:-t[1].height);W=1600;x=y=r=0;pos={}
for n,i,ox,oy in items:
    if x+i.width>W:x=0;y+=r+2;r=0
    pos[n]=(x,y,i.width,i.height,int(ox),int(oy));x+=i.width+2;r=max(r,i.height)
S=Image.new('RGBA',(W,y+r),(0,0,0,0))
for n,i,_,_ in items:S.paste(i,pos[n][:2])
S.save('/home/claude/repo/medieval-arena-app/units/camps.webp',quality=84,method=6);json.dump(pos,open('camps.json','w'),separators=(',',':'));B=Image.new('RGB',S.size,(118,140,78));B.paste(S,(0,0),S);B.save('camps.png');print(S.size)
