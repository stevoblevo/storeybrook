from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
W,H=A4
LAPIS=HexColor('#1d4e89');TEAL=HexColor('#0e7c7b');AQUA=HexColor('#37c8c3')
CREAM=HexColor('#fdf6e3');INK=HexColor('#14202e');COPPER=HexColor('#b87333');PINK=HexColor('#e85d8a')
out='/home/hatch/workspace/full-treatment/webbing-gloves/webbing-gloves-brochure.pdf'
c=canvas.Canvas(out,pagesize=A4);c.setTitle('Webbing Gloves Brochure v0.1')
def wrap(t,x,y,w,font='Helvetica',size=12,lead=17,col=INK):
    c.setFont(font,size);c.setFillColor(col)
    for line in simpleSplit(t,font,size,w): c.drawString(x,y,line);y-=lead
    return y
def strip(y):
    cols=[COPPER,CREAM,LAPIS,TEAL,PINK]
    for i in range(24): c.setFillColor(cols[i%5]);c.rect(i*W/24,y,W/24,14,stroke=0,fill=1)
def glove(cx,cy,s):
    # stylised glove: cuff + palm + fingers in webbing stripes
    c.setFillColor(LAPIS);c.roundRect(cx-45*s,cy-120*s,90*s,42*s,10*s,stroke=0,fill=1)
    c.setFillColor(AQUA);c.roundRect(cx-45*s,cy-104*s,90*s,10*s,4*s,stroke=0,fill=1)
    c.setFillColor(TEAL);c.roundRect(cx-48*s,cy-78*s,96*s,95*s,26*s,stroke=0,fill=1)
    for i,hh in enumerate([78,98,92,70]):
        c.setFillColor([TEAL,AQUA,LAPIS,TEAL][i])
        c.roundRect(cx+(-46+i*25)*s,cy+12*s,20*s,hh*s,9*s,stroke=0,fill=1)
    c.setFillColor(PINK);c.roundRect(cx+44*s,cy-40*s,20*s,58*s,9*s,stroke=0,fill=1)
    c.setStrokeColor(CREAM);c.setLineWidth(3*s)
    for yy in [-55,-30,-5]: c.line(cx-44*s,cy+yy*s,cx+44*s,cy+yy*s)
# Cover
c.setFillColor(LAPIS);c.rect(0,0,W,H,stroke=0,fill=1)
c.setFillColor(TEAL);c.rect(0,0,W,H*0.42,stroke=0,fill=1)
glove(W/2,H*0.62,1.5)
c.setFillColor(white);c.setFont('Helvetica-Bold',15);c.drawCentredString(W/2,H-70,'S A E L I O N   ·   F U L L   T R E A T M E N T')
c.setFont('Helvetica-Bold',46);c.drawCentredString(W/2,H*0.34,'WEBBING GLOVES')
c.setFont('Helvetica-Oblique',20);c.drawCentredString(W/2,H*0.34-34,'The glove is the bracelet, unfolded.')
c.setFont('Helvetica',15);c.drawCentredString(W/2,H*0.34-72,'Mers shin guards · Association shoe · Whoosh')
strip(28);c.setFont('Helvetica',11);c.drawCentredString(W/2,58,'Brochure v0.1 · 2026-12-18 · staged, doc only')
c.showPage()
# Page 2 system
c.setFillColor(CREAM);c.rect(0,0,W,H,stroke=0,fill=1);strip(H-14)
y=wrap('THE SYSTEM — SHOE, MERS, GLOVES',48,H-70,W-96,'Helvetica-Bold',24,30,LAPIS)-14
cards=[('ASSOCIATION SHOE','Slip-on, high-top or low-top. One whoosh strip press converts the collar; shin guards included. Back to the Future treatment: the shoe that dresses itself.',TEAL),
('MERS','The shin guards have their name. S-H-I-N shine, shin up. E-ink and solar panels, breakaway straps, cloth to carbon tiers.',LAPIS),
('WEBBING GLOVES','Bracelet to glove to gauntlet. Mirror-woven pair, replaceable straps priced like socks, optional e-ink patch on the back of the hand.',COPPER)]
for title,body,col in cards:
    c.setFillColor(white);c.roundRect(48,y-118,W-96,118,16,stroke=0,fill=1)
    c.setFillColor(col);c.roundRect(48,y-118,14,118,6,stroke=0,fill=1)
    wrap(title,84,y-34,W-150,'Helvetica-Bold',18,22,col)
    wrap(body,84,y-62,W-150,'Helvetica',13,18)
    y-=140
y=wrap('One button language: whoosh strip on the shoe, pull tab on the Mers, cuff tab on the gloves. Learn one, know all three.',48,y-6,W-96,'Helvetica-Oblique',15,21,PINK)
c.showPage()
# Page 3 materials/safety/licensing
c.setFillColor(CREAM);c.rect(0,0,W,H,stroke=0,fill=1);strip(H-14)
y=wrap('MATERIALS & SAFETY',48,H-70,W-96,'Helvetica-Bold',24,30,LAPIS)-12
for m,j in [('Woven webbing','cuff, straps, pull tabs — the identity material'),('Wicker-sock liner','skin interface, washable, quiet'),('Polyurethane skin','palm grip, metallic woosh colourways'),('HDPE / carbon fiber','gauntlet plate cores, base to performance'),('Cloth','entry tier — cloth works')]:
    c.setFillColor(TEAL);c.circle(60,y+4,6,stroke=0,fill=1)
    y=wrap(f'{m} — {j}',80,y,W-128,'Helvetica',13,18)-4
y-=16;y=wrap('Breakaway always: straps release before they torque a wrist. Indexed cuff tension, two-finger rule printed inside. The gauntlet spreads knocks — never sold as a boxing glove. No ads on a player\'s hand without the player\'s say.',48,y,W-96,'Helvetica',13,19)-20
y=wrap('LICENSED TO EVERYBODY',48,y,W-96,'Helvetica-Bold',24,30,LAPIS)-12
y=wrap('Ingredient-brand shape: their shoe, our layer, small tag. Nike, Reebok, Adidas and Puma — all the way, non-exclusive at the core, certification is the product. The tag means it rises, it locks, it protects, it folds away. No outreach on this brochure; every approach is Sven\'s explicit word.',48,y,W-96,'Helvetica',13,19)-20
y=wrap('THE COMMERCIAL — DREAM CASTING',48,y,W-96,'Helvetica-Bold',24,30,LAPIS)-12
y=wrap('Steve Nash runs Canada — big in Canada, sells them like hot cakes. Jason Bateman sells the treatment, deadpan whoosh button. Wish list only: no outreach, no likeness claims. Until real deals exist, the septet crew shoots it.',48,y,W-96,'Helvetica',13,19)-28
c.setFillColor(LAPIS);c.roundRect(48,y-64,W-96,64,16,stroke=0,fill=1)
c.setFillColor(white);c.setFont('Helvetica-Bold',22);c.drawCentredString(W/2,y-42,'KEPT.  ·  More than 14.')
c.showPage();c.save();print(out)
