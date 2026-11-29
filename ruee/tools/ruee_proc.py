import sys
from PIL import Image, ImageDraw, ImageFilter
src,dst,top,dy=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); dx=int(sys.argv[5]) if len(sys.argv)>5 else 0
im=Image.open(src).convert('RGB')
cx,cy,r=775,1000,36
s=im.crop((cx-r-10+dx,cy-r-10+dy,cx+r+10+dx,cy+r+10+dy))
m=Image.new('L',s.size,0);ImageDraw.Draw(m).ellipse((6,6,s.size[0]-6,s.size[1]-6),fill=255)
m=m.filter(ImageFilter.GaussianBlur(8));im.paste(s,(cx-r-10,cy-r-10),m)
im=im.crop((0,top,895,1120));w,h=im.size;nw=int(h*0.8)
if nw>w:
    im=im.crop((0,0,w,int(w/0.8)))
else:
    x=(w-nw)//2;im=im.crop((x,0,x+nw,h))
im.resize((1600,2000),Image.LANCZOS).save(dst,quality=93)
