import subprocess,struct,sys
from PIL import Image
def r(*a):
    subprocess.run(['./soldiers',a[0],'o.rgba',*map(str,a[1:])],check=True);d=open('o.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);return Image.frombytes('RGBA',(w,h),d[8:])
if __name__=='__main__':
    S=Image.new('RGBA',(1500,1530),(110,140,80,255));import time;t=time.time()
    for y,(u,fs) in enumerate((('spear',((0,3),(2,1),(6,1),(5,5))),('archer',((0,3),(6,1),(7,1),(2,5))),('knight',((0,3),(5,1),(6,1),(2,5))))):
        for x,(f,d) in enumerate(fs):S.alpha_composite(r(u,370,11 if u!='knight' else 8.2,f,d,.44,.76 if u!='knight' else .8,1,2),(x*375,y*510+70))
    print(time.time()-t);S.convert('RGB').save('../w1.png')
