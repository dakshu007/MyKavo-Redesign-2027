"""Draw the original pixel scenery at its native resolution. Requires Pillow."""
from math import sin,cos,pi
from random import Random
from pathlib import Path
from PIL import Image,ImageDraw

out=Path(__file__).parent/'docs/assets'
rng=Random(517)
rand=rng.randint
pick=rng.choice

def canvas(w,h):
    global im,d
    im=Image.new('RGBA',(w,h))
    d=ImageDraw.Draw(im)

def rect(x,y,w,h,c):
    d.rectangle((x,y,x+w-1,y+h-1),c)

def oval(x,y,rx,ry,c):
    d.ellipse((x-rx,y-ry,x+rx,y+ry),c)

def save(name):
    im.save(out/(name+'.png'),optimize=True)

# Floating banks of sunlit clouds with stepped edges.
for n,parts in enumerate([
  [(5,13,24),(28,28,39),(60,17,24),(78,10,18),(96,5,14)],
  [(12,4,10),(21,10,14),(39,19,23),(59,11,19),(78,5,10)],
  [(8,5,8),(21,9,13),(35,4,10)]
]):
    w=parts[-1][0]+parts[-1][-1]+4
    h=max(p[1] for p in parts)+10
    canvas(w,h)
    for shift,c in [(4,'#c9e6fc'),(2,'#e3f4ff'),(0,'#ffffff')]:
        for x,r,b in parts:
            for y in range(0,r,2):
                dx=int(b*((1-(y/r)**2)**.5)//3)*3
                rect(x-dx,h-y-6+shift,dx*2,2,c)
    for i in range(5):
        rect(rand(3,w-28),rand(h-10,h-4),rand(6,18),1,'#f2faff')
    save('cloud'+str(n))

def patch(x,y,r,palette):
    # Cluster a canopy from overlapping tiers of sunlit leaves.
    deep,shadow,mid,lime,light=palette
    oval(x,y,r,r,deep)
    oval(x,y-r//4,r,r*3//4,shadow)
    for i in range(r*3):
        a=rng.random()*pi*2
        k=rng.uniform(.35,.95)*r
        xx=x+int(cos(a)*k)
        yy=y+int(sin(a)*k)
        size=rand(1,max(2,r//3))
        color=deep if yy>y+r//3 else shadow if yy>y else mid
        oval(xx,yy,size,size,color)
    for i in range(r*3):
        xx=rand(-r,r)
        yy=rand(-r,r//2)
        if xx*xx+yy*yy<=r*r:
            col=mid if yy>-r*.4 else lime
            oval(x+xx,y+yy,rand(1,3),rand(1,2),col)
            if rng.random()>.4:rect(x+xx,y+yy-2,rand(1,3),1,light if yy<-r*.45 else lime)

mint=['#388e82','#51ac87','#6acb88','#8cdc86','#c7ec91']
leaf=['#226961','#288362','#50ab57','#85cd48','#c5ec51']
sunny=['#39805b','#589d42','#7fb93a','#aadd42','#e4f971']

def tree(x,y,r,palette):
    rect(x-2,y-r*3,4,r*3,'#74563a')
    rect(x-1,y-r*3,2,r*3,'#ad7441')
    for sign in [-1,1]:
        d.line((x,y-r,x+sign*r,y-2*r),fill='#795237',width=2)
        patch(x+sign*r//2,y-2*r,int(r*.73),palette)
    patch(x,y-int(2.8*r),r,palette)

def flower(x,y):
    rect(x,y,1,5,'#398650')
    rect(x-1,y+1,3,1,'#488c36')
    color=pick(['#fffdf4','#fff','#fffbb5','#ffe447','#ffae72','#fffcfe','#ff999b'])
    rect(x-1,y-1,3,3,color)
    rect(x,y-2,1,5,color)
    rect(x-2,y,5,1,color)
    rect(x,y,1,1,'#ff9d17')

W,H=600,178
canvas(W,H)
# Atmospheric mountain ranges.
for j,(y0,col,light) in enumerate([(44,'#abd9f7','#c4e5ff'),(59,'#8bc8ee','#9dd7f7'),(77,'#6cb6dc','#86c9ed')]):
    for x in range(0,W,2):
        y=round((y0+sin(x*.059+j*4)*9+cos(x*.09-j)*3+sin(x*.028)*7+min(x,W-x)*.36)/2)*2
        rect(x,y,2,H,col)
        rect(x,y,2,rand(2,6),light)
        if j and rand(0,4)==0:
            rect(x,y-2,1,rand(3,6),light)
# Hills and tree lines.
for j,(level,col) in enumerate([(76,'#85d6b5'),(96,'#94de89'),(112,'#b1e95d')]):
    for x in range(W):
        y=round(level+sin(.042*x-2*j)*9+cos(.09*x)*2+min(x,W-x)*.25)
        rect(x,y,1,H,col)
        if j<2 and x%4==0:
            k=rand(1,6)+j
            oval(x,y,k,k+rand(2,5),['#78ceba','#61bd91'][j])
        if j==2:
            for n in range(3):
                rect(x,y+rand(3,28),rand(2,9),1,pick(['#a4df50','#9dda50','#cff36d']))
# Distant cypress trees, meadow and picket fences
for x,y,r in [(6,105,5),(12,106,3),(73,107,4),(81,110,6),(86,107,3),(505,110,5),(514,103,3),(522,103,5),(562,99,6)]:
    oval(x,y-8,r,r*3,'#41a480')
    oval(x-1,y-11,r-1,r*2,'#6ac878')
    rect(x,y-1,1,12,'#54966e')
for x0,y0,length in [(1,109,9),(541,112,10)]:
    for i in range(length):
        x=x0+i*8
        y=y0+int(sin(x*.05)*3)
        rect(x,y,8,2,'#fff0ba')
        rect(x,y+4,8,2,'#e9b779')
        rect(x,y-2,2,10,'#e9aa65')
        rect(x,y-3,2,9,'#fff4cf')
for x,y,r in [(581,119,13),(599,114,10),(534,121,7),(2,129,11),(13,132,7),(77,133,9),(64,140,7)]:
    tree(x,y,r,mint if r<10 else leaf)
for x in range(W):
    y=round(117+12*sin(x*.039)+min(x,W-x)*.15)
    rect(x,y,1,H,'#a4db49')
    rect(x,y,1,rand(3,6),'#cbf260')
    for i in range(10):
        k=rand(3,58)
        rect(x,y+k,rand(1,4),1,pick(['#99cf3d','#bce853','#dcf364','#83c64a']))
        if rand(1,20)==1:rect(x,y+k,1,1,'#fffcc4')
for x in list(range(0,99,7))+list(range(498,605,7)):
    y=round(148+10*sin(x*.06)+min(x,W-x)*.12)
    patch(x,y,rand(6,11),sunny)
for x in range(0,W,8):
    patch(x,174,rand(11,17),leaf)
for i in range(88):
    x=rand(0,110)
    if rand(0,1):x=W-1-x
    flower(x,rand(135,177))
im.save(out/'garden.webp',lossless=True,method=6)

# A terracotta windmill and separate, animated sails.
canvas(44,60)
for i in range(38):
    w=9+i//7
    rect(22-w,22+i,w*2,1,'#bc814e')
    rect(22-w+1,22+i,w*2-2,1,'#eebd79')
    rect(22-w+1,22+i,w+3,1,'#fff1bf')
    if i%4==1:rect(rand(23,27),22+i,rand(2,4),1,'#d59152')
for i in range(14):
    rect(21-i,11+i,2*i+2,1,'#b1512d')
    rect(21-i,11+i,i+2,1,'#f67b38')
    rect(21-i,11+i,2,1,'#ffa755')
rect(7,24,30,2,'#924632')
rect(18,34,6,8,'#a16943')
rect(19,35,4,6,'#579ab2')
rect(20,34,1,8,'#fff6d4')
rect(18,37,6,1,'#fff6d4')
oval(21,53,4,4,'#8b4633')
rect(17,53,9,7,'#8b4633')
rect(18,53,6,7,'#bc673c')
rect(22,55,1,1,'#ffe788')
save('mill')
canvas(60,60)
for _ in range(4):
    rect(29,1,2,29,'#8f583a')
    rect(23,2,6,19,'#c78849')
    rect(24,3,5,17,'#fff8da')
    rect(24,3,3,17,'#fffefa')
    for i in range(3):
        rect(23,7+i*5,6,1,'#dfa76c')
    im=im.transpose(Image.Transpose.ROTATE_90)
    d=ImageDraw.Draw(im)
oval(29,29,3,3,'#683e2e')
oval(29,29,2,2,'#ffb138')
save('sails')

# Kavo waves from the top of the product window.
def glyph(rows,colors):
    for y,row in enumerate(rows.strip().splitlines()):
        for x,ch in enumerate(row):
            if ch in colors:rect(x,y,1,1,colors[ch])

def border(c):
    old=im.copy()
    for x in range(1,im.width-1):
        for y in range(1,im.height-1):
            if not old.getpixel((x,y))[3] and any(old.getpixel((x+dx,y+dy))[3] for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]):
                rect(x,y,1,1,c)

ink='#28201b'
for logo in [False,True]:
    canvas(40,37)
    if not logo:
        for i,c in enumerate(['#ff922a','#fffdf2','#ff922a','#fffdf2']):
            rect(16-i,2+2*i,2+i*2,2,c)
        rect(12,9,10,2,'#fffdf2')
    for x in [9,20]:
        rect(x,29,5,6,'#f9a519')
        rect(x,31,4,3,'#ffdb05')
    if not logo:
        rect(3,24,6,6,'#efa118')
        rect(3,24,4,5,'#ffdb05')
        rect(29,21,6,4,'#e59a09')
        rect(33,17,5,7,'#ffdb05')
        rect(32,19,2,4,'#ffdb05')
        rect(34,16,3,1,'#ffdb05')
    for i in range(20):
        inset=[3,1,1]+[0]*14+[1,1,3]
        k=inset[i]
        rect(4+k,11+i,26-k*2,1,'#f79204')
        if i<19:rect(4+k,11+i,25-k*2,1,'#ffbf00')
        if i<18:rect(4+k,11+i,24-k*2,1,'#ffdc00')
    rect(7,11,18,1,'#ffef65')
    rect(5,12,3,1,'#ffef65')
    rect(4,14,1,11,'#ffef65')
    rect(7,12,5,1,'#fff793')
    for x in [9,21]:rect(x,16,4,6,ink)
    rect(13,22,2,2,ink)
    rect(15,24,4,2,ink)
    rect(19,22,2,2,ink)
    for x in [7,23]:rect(x,23,4,2,'#ff9745')
    border(ink)
    if logo:im=im.crop((3,10,31,36))
    save('mark' if logo else 'buddy')

canvas(12,11)
glyph("""
...rr..rr...
..rwwrrrrr..
.rrwrrrrrrr.
.rrrrrrrrrr.
..rrrrrrrr..
...rrrrrr...
....rrrr....
.....rr.....
""",{'r':'#ff5964','w':'#ffdfbf'})
border('#ab3347')
save('heart')

# Pixel souvenirs for each feature.
def block(x,y,w,h,fill,shade,shine):
    rect(x+2,y,w-4,h,shade)
    rect(x,y+2,w,h-4,shade)
    rect(x+1,y+1,w-2,h-2,shade)
    rect(x+1,y+1,w-4,h-4,fill)
    rect(x+2,y,w-4,2,shine)
    rect(x,y+2,2,h-5,shine)

canvas(56,56)
for y in [34,20,6]:
    block(8,y,40,13,'#9fb3fa','#5164ad','#e4edff')
    rect(12,y+4,9,3,'#324160')
    rect(31,y+4,3,3,'#fff494')
    rect(37,y+4,3,3,'#7affb0')
border('#28344c')
save('server')
canvas(56,56)
d.polygon([(26,5),(39,5),(31,21),(44,21),(17,50),(23,30),(11,30)],fill='#ef891d')
d.polygon([(25,5),(36,5),(28,22),(40,22),(18,47),(25,28),(11,28)],fill='#ffdb13')
d.line([(12,27),(26,6),(34,6)],fill='#fff7ae',width=2)
border('#5a3921')
save('bolt')
canvas(56,56)
for i in range(14):
    rect(30+i,30+i,8,8,'#f39734')
    rect(33+i,30+i,4,3,'#ffcf57')
oval(22,22,17,17,'#5673bc')
oval(22,21,16,16,'#b9caff')
oval(22,22,13,13,'#325581')
oval(22,22,12,12,'#63c5ec')
oval(21,20,10,10,'#a2edff')
rect(13,17,3,7,'#faffff')
rect(16,14,5,3,'#fff')
border('#263958')
save('lens')
canvas(56,56)
for y in range(45):
    k=(y//2+3 if y<8 else 19 if y<26 else int(((45-y)/19)**.66*19))
    if y<8:k=y*2+4
    rect(28-k,y+5,k*2,1,'#1da383')
    rect(29-k,y+5,k-1,1,'#55d9a1')
    rect(28-k,y+5,2,1,'#b1fbc4')
d.line([(18,25),(25,32),(38,18)],fill='#ffffff',width=5)
border('#145248')
save('shield')
