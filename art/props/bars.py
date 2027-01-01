# Draws every barricade for its own angle and packs them into units/bars.webp. Run from the folder with the compiled props program. Writes bars.json: places for index.html
# Blue's list; red's is the same turned half way round. Each: where its middle stands, half its length, and where the enemy comes from
import subprocess,struct,json,math,numpy as np
from PIL import Image
HOME=[((1032,1898),(130,0),(0,-1)),((829,2015),(36,-31),(-.65,-.76)),((1205,2032),(44,22),(.45,-.9))]
def at(site,way,r=160,h=39): # across a road that reaches the site from `way`
    d=math.hypot(*way);x,y=way[0]/d,way[1]/d;return ((round(site+x*r),round(1200+y*r)),(round(-y*h,1),round(x*h,1)),(round(x,2),round(y,2)))
LEFT=[at(300,(170,-118)),at(300,(157,212))] # the path from the woods, and the road round the foot of the cliff
MID=[at(1000,(0,-1),222,44),at(1000,(164,-150),205,44),at(1000,(-236,-112),205,44)] # blue holds the middle: red's three roads
turn=lambda b:((2000-b[0][0],2400-b[0][1]),b[1],(-b[2][0],-b[2][1]))
ALL=[dict(b=b,team=0) for b in HOME]+[dict(b=turn(b),team=1) for b in HOME]+[dict(b=b,site=0) for b in LEFT]+[dict(b=turn(b),site=2) for b in LEFT]+[dict(b=b,site=1,owner=0) for b in MID]+[dict(b=turn(b),site=1,owner=1) for b in MID]
out=[];ims=[]
for i,o in enumerate(ALL):
    (x,y),(ax,ay),(ox,oy)=o['b'];w=abs(ax)+34;h=abs(ay)+40;subprocess.run(['./props','bar%d'%i,*map(str,(-w,-h,w+14,h)),*map(str,(ax,ay,ox,oy))],check=True);d=open('bar%d.rgba'%i,'rb').read();W,H=struct.unpack('ii',d[:8]);im=Image.frombytes('RGBA',(W,H),d[8:]);a=np.asarray(im)[...,3];yy,xx=np.where(a>6);x0,x1,y0,y1=xx.min(),xx.max()+1,yy.min(),yy.max()+1;ims.append((im.crop((x0,y0,x1,y1)),round(x0-w*3),round(y0-h*3)));out.append({**{k:v for k,v in o.items() if k!='b'},'x':x,'y':y,'ax':ax,'ay':ay})
order=sorted(range(len(ims)),key=lambda i:-ims[i][0].height);X=Y=r=0;S=1100;pos={}
for i in order:
    im=ims[i][0]
    if X+im.width>S:X=0;Y+=r+2;r=0
    pos[i]=(X,Y);X+=im.width+2;r=max(r,im.height)
Z=Image.new('RGBA',(S,Y+r))
for i,(im,l,t) in enumerate(ims):Z.paste(im,pos[i]);out[i]['q']=[*pos[i],im.width,im.height,l,t]
Z.save('/home/claude/repo/medieval-arena-app/units/bars.webp',quality=86,method=6);json.dump(out,open('bars.json','w'));B=Image.new('RGB',Z.size,(128,143,78));B.paste(Z,(0,0),Z);B.save('bars.png');print(Z.size)
