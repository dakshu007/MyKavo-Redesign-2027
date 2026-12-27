"""Generate crisp, grid-aligned art. Each unit represents one pixel."""
from pathlib import Path
from random import Random
from itertools import groupby

assets = Path(__file__).parent / 'docs' / 'assets'
gold, butter, light, shade, dark, ink = '#ffda00', '#ffe746', '#fff395', '#f5ae00', '#c67a00', '#151410'

def box(x, y, w, h, color):
    return f'<path fill="{color}" d="M{x} {y}h{w}v{h}h-{w}z"/>'

def shape(path, color):
    return f'<path fill="{color}" d="{path}"/>'

def save(name, w, h, content):
    (assets / (name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">\n{content}\n</svg>\n')

def sprite(lines, colors):
    output = ''
    for y, line in enumerate(lines.strip().splitlines()):
        x = 0
        for char, group in groupby(line.strip()):
            w = len(list(group))
            if char in colors:
                output += box(x, y, w, 1, colors[char])
            x += w
        output += '\n'
    return output

save('logo', 13, 12, sprite("""
..yyyyyyyyy..
.yyyyyyyyyyy.
yyyyyyyyyyyyy
yyy..yyy..yyy
yyy..yyy..yyy
yyy..yyy..yyy
yyyy.yyy.yyyy
yyyyy...yyyyy
yyyyyyyyyyyyy
.yyyyyyyyyyy.
..yyy...yyy..
..yy.....yy..
""", {'y':gold}))

# Kavo's hat, head, expression, and feet are separate so the eyes can blink.
def kavo():
    hat = '''
    ............oo............
    ............oo............
    ...........wwww...........
    ...........wwww...........
    ..........oooooo..........
    ..........oooooo..........
    .........wwwwwwww.........
    .........wwwwwwww.........
    ........wwwwwwwwww........
    '''
    out = '<g transform="translate(1 0)">'+sprite(hat, {'o':'#ff9822','w':'#fffdf5'})+'</g>'
    out += shape('M4 9H24V10H26V12H27V26H26V28H24V29H23V32H18V29H10V32H5V29H4V28H2V26H1V12H2V10H4Z',dark)
    out += shape('M4 9H24V10H26V12H27V25H26V27H24V28H4V27H2V25H1V12H2V10H4Z', shade)
    out += shape('M4 9H24V10H25V12H26V24H25V26H23V27H4V26H2V24H1V12H2V10H4Z', gold)
    out += shape('M4 9H24V10H5V11H3V13H2V23H1V12H2V10H4Z', butter)
    out += box(4,10,4,1,light)+box(3,11,1,2,light)
    out += box(5,29,4,2,gold)+box(18,29,4,2,gold)
    out += '<g class="eyes">'+box(6,14,4,6,ink)+box(18,14,4,6,ink)+'</g>'
    out += box(10,20,2,2,ink)+box(12,22,4,2,ink)+box(16,20,2,2,ink)
    out += box(4,21,4,1,'#ffa21c')+box(20,21,4,1,'#ffa21c')
    return out

save('kavo',28,32,kavo())

# A laptop seen from behind with a little yellow heart decal.
save('laptop',32,20,sprite("""
.........gggggggggggggggggggggg.
........gwwwwwwwwwwwwwwwwwwwwwwg
........gwdddddddddddddddddddlg.
........gwdddddddddddddddddddlg.
.......gwdddddddddddddddddddlg..
.......gwdddddddyydyydddddddlg..
.......gwddddddyyyyyyyddddddlg..
......gwdddddddyyyyyyydddddlg...
......gwddddddddyyyyyddddddlg...
......gwdddddddddyyydddddddlg...
.....gwddddddddddyddddddddlg....
.....gwdddddddddddddddddddlg....
.....gwdddddddddddddddddddlg....
....gwdddddddddddddddddddlg.....
....gwdddddddddddddddddddlg.....
....glllllllllllllllllllllg.....
.wwwwwwwwwwwwwwwwwwwwwwwwg.....
.ggggggggggggggggggggggggg......
................................
................................
""", {'g':'#686865','w':'#d3d2c6','d':'#373736','l':'#50504f','y':gold}))

def city(layer):
    rand = Random(167+layer)
    width, height = 480, 100
    def buildings():
        x = -2
        while x < width:
            w = rand.randint(9,20)
            high = rand.randint(10,27)+layer*9
            if rand.random()<.18:
                high += 18
            high = int(high * (0.53 if 16<x<218 else 1))
            if 240<x<305 or x>421:
                high+=rand.randrange(6,20)
            if 320<x<395:
                high=min(high,28)
            if layer==0:
                high=int(high*0.68)
            y = height-high
            base = rand.choice([['#1b1b19','#171715','#191918'],['#2c2b23','#302f27','#262621'],['#22221f','#242421','#20201e']][layer])
            if high>22 and rand.random()<.72:
                yield box(x+3,y-3,w-6,3,base)
                if rand.random()<.65:
                    yield box(x+5,y-10,1,7,base)
                    yield box(x+5,y-10,1,1,[shade,gold,'#998337'][layer])
            yield box(x,y,w,high,base)
            if w>13:
                yield box(x+w-3,y,3,high,['#131312','#23231d','#1d1d1b'][layer])
            for row in range(y+3, height-1,4):
                for col in range(x+2,x+w-3,3):
                    if rand.random() < [.51,.45,.24][layer]:
                        color = rand.choice([['#524c26',gold,gold,gold,'#93812a','#39372b'],['#504b2d',gold,'#ffd41a','#827232','#524e32'],['#38362a','#494127','#514829','#62542a','#343329']][layer])
                        yield box(col,row,1,rand.choice([1,1,1,2]),color)
            x += w+rand.randint(0,3)
    return '\n'.join(buildings())
save('skyline',480,100,city(2)+city(1)+city(0))

def roof():
    out = box(3,3,90,38,'#151513')+box(0,0,96,4,'#0e0e0e')
    out += box(0,0,96,1,'#ffe141')+box(0,1,96,1,'#997324')+box(0,2,96,1,'#51432a')
    out += box(5,5,86,34,'#242421')+box(7,5,82,34,'#1c1c1a')
    out += box(29,7,38,16,'#39372d')+box(30,8,36,14,'#111110')
    for x in [9,16,23,69,76,83]:
        for y in [8,14,20,26]:
            out+=box(x,y,4,3,[gold,'#565135','#34332a','#3a392d',gold,'#86712b'][(x+y//2)%6])
    return out
save('rooftop',96,39,roof())

save('moon',16,16,sprite("""
......yyy.......
....yyyy........
...yyyy.........
..yyyy..........
.yyyyy..........
.yyyy...........
yyyyy...........
yyyyyy..........
yyyyyy..........
.yyyyyy........y
.yyyyyyyy....yyy
..yyyyyyyyyyyyyy
...yyyyyyyyyyyy.
....yyyyyyyyyy..
......yyyyyy....
""", {'y':'#ffe05c'}))
save('cloud',52,10,shape('M0 9H6V7H10V6H13V3H17V1H26V2H30V5H35V4H41V6H44V8H49V9H52V10H0Z','#272725')+shape('M6 9H10V7H14V6H16V4H21V3H28V5H32V7H37V6H40V8H43V9Z','#20201f'))
save('star',9,9,sprite("""
....y....
....y....
...yyy...
..yyyyy..
yyyyyyyyy
..yyyyy..
...yyy...
....y....
....y....
""",{'y':'#ffe05a'}))
def burst():
    output=''
    for x,y,col in [(0,9,'w'),(6,7,'y'),(8,4,'w'),(6,2,'y'),(5,5,'w'),(0,6,'y'),(3,4,'y'),(0,3,'w'),(2,2,'y'),(1,1,'y')]:
        for _ in range(4):
            output+=box(9+x,9+y,1,1,{'y':gold,'w':'#fffae1'}[col])
            x,y=y,-x
    return output
save('burst',19,19,burst())

# Small objects for the three plan cards.
palette = {'y':gold, 'o':shade, 'w':light, 'd':dark, 'b':butter, 'k':ink}
save('coin',16,16,sprite("""
......oooo......
....oyyyyyyo....
...oywbybbbyo...
..oywyyyyyyyyo..
..owyydyydyyyo..
..obydyyyyoyyo..
..obydyyyyoyyo..
..obydyyyyoyyo..
..obydyyyyoyyo..
..obydyyyyoyyo..
..oyyydyydyyoo..
..doyyyyyyyood..
...doyyyyyood...
....dooooood....
......dddd......
................
""",palette))
save('gem',16,16,sprite("""
................
....yyyyyyyy....
...ywbbyybooo...
..ywbbyyyybooo..
.ywbbyyyyyybooo.
wbbbbyyyyyyboooo
yyyyyyyyyyyyyyyy
.oyyywyyyyboood.
..oyywyyyybood..
...oyybyybood...
....oybyybod....
.....oybyod.....
......oyod......
.......oo.......
................
................
""",palette))
save('crown',16,16,sprite("""
................
.......ww.......
......wyyw......
.......yy.......
ww....yyyy....ww
yy...yyyyyy...yy
.yy.bbyyyyyy.yy.
.yybbyyyyyyyyyy.
.ybbyyywwyyyyyy.
.bbyyywoowyyyyy.
.yyyyyyooyyyyyy.
..oooooooooooo..
..yyyyyyyyyyyy..
..oooooooooooo..
................
................
""",palette))
