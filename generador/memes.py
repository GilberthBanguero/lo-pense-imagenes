import sys, math
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
SANSB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
NAME="Lo Pensé en la Ducha"
NB=" "
palettes=[("#F6F1E9","#1E1E1E","#D9552B"),("#1F2A44","#F6F1E9","#F2B84B"),("#E8EFE6","#22302A","#3E7C59"),("#FBE9E4","#2A1E1B","#C8402A")]
cards=[
 ("Descansar no es perder el tiempo.","Hasta tu celular se apaga para cargarse y nadie lo juzga."),
 ("No es que no tengas tiempo.","Es que el “ahorita” se te volvió lugar de residencia."),
 ("La paz mental empieza","donde termina el “visto” de WhatsApp."),
 (f"Eres la única persona que lee tus pensamientos de las 3{NB}a.{NB}m.","Y aun así les haces caso."),
 ("Comparar tu capítulo 3 con el 20 de otro","no es motivación. Es spoiler con ansiedad."),
 ("El problema no es madrugar.","Es dormirse tarde por “un video más”."),
 ("Aprendiste a decir no.","Ahora practica hacerlo sin tres párrafos de explicación."),
 (f"Lo que no te mató te{NB}dejó","una buena anécdota para la sobremesa."),
]
W=1080; K=2
def F(p,s): return ImageFont.truetype(p,int(s*K))
class C:
    def __init__(s,w,h,fg,ac,bg):
        s.im=Image.new("RGBA",(w*K,h*K),(0,0,0,0)); s.d=ImageDraw.Draw(s.im); s.fg,s.ac,s.bg=fg,ac,bg
    def p(s,v): return [x*K for x in v]
    def circ(s,x,y,r,fill=None,outline=None,w=0): s.d.ellipse(s.p([x-r,y-r,x+r,y+r]),fill=fill,outline=outline,width=int(w*K))
    def ell(s,x0,y0,x1,y1,fill=None,outline=None,w=0): s.d.ellipse(s.p([x0,y0,x1,y1]),fill=fill,outline=outline,width=int(w*K))
    def rect(s,x0,y0,x1,y1,fill=None,outline=None,w=0,r=0):
        s.d.rounded_rectangle(s.p([x0,y0,x1,y1]),radius=r*K,fill=fill,outline=outline,width=int(w*K))
    def line(s,pts,fill,w): s.d.line(s.p(pts),fill=fill,width=int(w*K),joint="curve")
    def poly(s,pts,fill): s.d.polygon(s.p(pts),fill=fill)
    def arc(s,x0,y0,x1,y1,a0,a1,fill,w): s.d.arc(s.p([x0,y0,x1,y1]),a0,a1,fill=fill,width=int(w*K))
    def text(s,x,y,t,font,fill,anchor="la"): s.d.text((x*K,y*K),t,font=font,fill=fill,anchor=anchor)
    def blob(s,x,y,r,mood,col=None):
        col=col or s.ac; ink="#1E1E1E"
        s.ell(x-r,y-r*0.9,x+r,y+r*1.0,fill=col)
        ex=r*0.38; ey=y-r*0.1; er=r*0.17
        if mood in("sleep","calm"):
            for sx in(-1,1):
                if mood=="sleep": s.arc(x+sx*ex-er,ey-er,x+sx*ex+er,ey+er,0,180,ink,3)
                else: s.arc(x+sx*ex-er,ey-er*0.4,x+sx*ex+er,ey+er*1.6,200,340,ink,3)
        elif mood in("wide","sweat"):
            for sx in(-1,1):
                s.circ(x+sx*ex,ey,er*1.3,fill="white",outline=ink,w=2.5); s.circ(x+sx*ex,ey,er*0.5,fill=ink)
        elif mood=="smug":
            for sx in(-1,1):
                s.circ(x+sx*ex,ey,er*1.2,fill="white",outline=ink,w=2.5); s.circ(x+sx*ex+3,ey+3,er*0.55,fill=ink)
                s.rect(x+sx*ex-er*1.4,ey-er*1.4,x+sx*ex+er*1.4,ey-er*0.1,fill=col)
                s.line([x+sx*ex-er*1.4,ey-er*0.1,x+sx*ex+er*1.4,ey-er*0.1],ink,3)
        elif mood=="happy":
            for sx in(-1,1): s.circ(x+sx*ex,ey,er*0.7,fill=ink)
        elif mood=="tired":
            for sx in(-1,1):
                s.circ(x+sx*ex,ey,er*1.2,fill="white",outline=ink,w=2.5); s.circ(x+sx*ex,ey+4,er*0.5,fill=ink)
                s.rect(x+sx*ex-er*1.4,ey-er*1.4,x+sx*ex+er*1.4,ey-er*0.2,fill=col)
                s.line([x+sx*ex-er*1.4,ey-er*0.2,x+sx*ex+er*1.4,ey-er*0.2],ink,3)
                s.arc(x+sx*ex-er,ey+er*1.2,x+sx*ex+er,ey+er*2.2,20,160,ink,2)
        my=y+r*0.45
        if mood in("sleep",): s.circ(x,my,r*0.1,fill=ink)
        elif mood=="calm" or mood=="happy": s.arc(x-r*0.3,my-r*0.25,x+r*0.3,my+r*0.2,10,170,ink,3)
        elif mood=="smug": s.arc(x-r*0.3,my-r*0.05,x+r*0.35,my+r*0.3,10,150,ink,3)
        elif mood=="wide": s.ell(x-r*0.12,my-r*0.1,x+r*0.12,my+r*0.2,fill=ink)
        elif mood=="sweat":
            s.line([x-r*0.25,my+r*0.1,x-r*0.1,my,x+r*0.05,my+r*0.1,x+r*0.2,my,x+r*0.3,my+r*0.08],ink,3)
            s.poly([x+r*0.95,y-r*0.7,x+r*0.85,y-r*0.45,x+r*1.05,y-r*0.45],"#6EC1E4"); s.circ(x+r*0.95,y-r*0.4,r*0.1,fill="#6EC1E4")
        elif mood=="tired": s.line([x-r*0.25,my+4,x+r*0.25,my+4],ink,3)
    def bubble(s,x0,y0,x1,y1,tail,fill="white",ink="#1E1E1E"):
        s.rect(x0,y0,x1,y1,fill=fill,outline=ink,w=3,r=26)
        tx,ty=tail; bx=min(max(tx,x0+40),x1-70)
        s.poly([bx,y1-2,bx+34,y1-2,tx,ty],ink); s.poly([bx+4,y1-4,bx+30,y1-4,tx,ty-4],fill)
    def get(s): return s.im.resize((s.im.width//K,s.im.height//K),Image.LANCZOS)

def scene(n,c):
    fg,ac,bg=c.fg,c.ac,c.bg; ink="#1E1E1E"
    fb=F(SANSB,30); fs=F(SANSB,24); ff=F(SANS,22)
    if n==1: # battery charging
        c.rect(150,120,570,290,fill="white",outline=ink,w=5,r=26); c.rect(570,175,600,235,fill=ink,r=8)
        c.rect(165,135,250,275,fill="#E55B4B",r=14)
        c.text(320,205,"12%",F(SANSB,56),ink,"mm")
        c.poly([480,150,445,215,475,215,455,265,515,190,480,190,500,150],"#F2B84B")
        c.blob(250,80,70,"sleep"); c.text(345,35,"Zzz",F(SANSB,44),fg)
        c.text(640,190,"Cargando…",F(SANSB,34),fg,"lm"); c.text(640,230,"(no molestar)",ff,fg,"lm")
    if n==2: # ahorita house
        c.poly([160,160,330,40,500,160],fg); c.rect(190,160,470,320,fill="white",outline=ink,w=5)
        c.rect(300,215,360,320,fill=ac,outline=ink,w=4); c.rect(215,190,275,245,fill="#BFE3F2",outline=ink,w=4); c.rect(385,190,445,245,fill="#BFE3F2",outline=ink,w=4)
        c.rect(520,150,800,230,fill="white",outline=ink,w=4,r=10); c.line([620,230,620,320],ink,6)
        c.text(660,165,"Residencia",fs,ink,"mt"); c.text(660,190,"AHORITA",F(SANSB,34),ac if ac!="#F2B84B" else "#D9552B","mt")
        c.blob(700,285,42,"calm"); c.text(740,255,"“ya voy”",ff,fg,"lm")
    if n==3: # whatsapp visto
        c.rect(200,10,440,330,fill=ink,r=36); c.rect(214,30,426,310,fill="#EFE7DC",r=22)
        c.rect(230,60,360,100,fill="white",r=14); c.text(245,80,"¿Ya viste?",ff,ink,"lm")
        c.rect(290,115,410,160,fill="#CDEFC6",r=14); c.text(305,137,"Hola…",ff,ink,"lm")
        c.rect(260,175,410,220,fill="#CDEFC6",r=14); c.text(272,197,"¿Hola?",ff,ink,"lm")
        c.text(398,208,"✓✓",F(SANSB,16),"#2D8CFF","rm")
        c.text(320,255,"visto 10:42",F(SANS,18),"#555","mm")
        c.blob(600,215,95,"calm"); c.line([520,300,680,300],fg,4)
        c.text(600,50,"…y respiro.",F(SANSB,32),fg,"mm"); c.text(600,320,"Paz mental",F(SANSB,26),fg,"mm")
    if n==4: # 3am bed
        c.rect(120,230,640,320,fill="#8FA5C7",outline=ink,w=4,r=14); c.rect(130,200,300,250,fill="white",outline=ink,w=4,r=20)
        c.blob(215,200,62,"wide"); c.rect(300,215,630,300,fill="#E8A87C",outline=ink,w=4,r=16)
        for (x,y,r) in((330,150,10),(355,120,16)): c.circ(x,y,r,fill="white",outline=ink,w=3)
        c.bubble(370,10,780,105,(360,135),fill="white")
        c.text(575,57,"¿Y si renuncio y",F(SANSB,26),ink,"mm"); c.text(575,86,"me hago panadero?",F(SANSB,26),ink,"mm")
        c.rect(700,200,820,260,fill=ink,r=10); c.text(760,230,"3:00",F(SANSB,38),"#FF5A4F","mm")
    if n==5: # chapters
        c.rect(80,250,210,300,fill="#E55B4B",outline=ink,w=3); c.text(145,275,"Cap. 3",fs,"white","mm")
        for i,(col,t) in enumerate([("#2E7DD1","Cap. 20"),("#3E9B63","Cap. 20"),("#F2B84B","Cap. 20"),("#8E5CC4","Cap. 20")]):
            y=290-i*52
            c.rect(300,y-12,620,y+38,fill=col,outline=ink,w=3); c.text(460,y+13,"Su Cap. 20",fs,"white" if i!=2 else ink,"mm")
        c.text(145,355,"tú",fs,fg,"mm"); c.text(460,365,"el otro",fs,fg,"mm")
        c.blob(740,235,80,"sweat"); c.text(740,85,"“Voy tarde”",F(SANSB,28),fg,"mm")
        pass
    if n==6: # phone at night
        c.rect(120,70,430,230,fill=ink,r=24); c.rect(132,82,418,218,fill="#10131C",r=14)
        c.text(275,125,"Siguiente video",fs,"white","mm"); c.rect(215,150,335,195,fill="#E55B4B",r=22); c.text(275,172,"▶ otro más",F(SANSB,20),"white","mm")
        c.blob(560,200,100,"tired"); c.circ(720,70,34,fill="#F2D86B"); c.circ(735,60,30,fill=bg)
        c.text(720,140,"2:47 a. m.",F(SANSB,30),fg,"mm")
        c.rect(610,262,830,322,fill="white",outline=ink,w=3,r=12); c.text(720,292,"Alarma: 5:00 a. m.",F(SANSB,22),ink,"mm")
    if n==7: # no
        c.blob(230,200,100,"smug")
        c.bubble(330,40,560,130,(310,160),fill="white"); c.text(445,85,"No.",F(SANSB,56),ink,"mm")
        c.rect(650,170,760,320,fill="#9AA3AD",outline=ink,w=4,r=10); c.rect(640,150,770,175,fill="#7B848E",outline=ink,w=4,r=8)
        c.rect(660,40,750,170,fill="white",outline=ink,w=3); 
        for yy in(70,95,120): c.line([672,yy,738,yy],"#999",3)
        c.text(705,20,"3 párrafos",fs,fg,"mm"); c.text(705,345,"a la basura",ff,fg,"mm")
        c.poly([650,180,690,210,650,210],"#9AA3AD")
    if n==8: # sobremesa
        c.rect(60,250,780,275,fill="#9C6B3F",outline=ink,w=4,r=8); c.line([140,275,140,335],ink,8); c.line([700,275,700,335],ink,8)
        for x,m in((150,"wide"),(300,"wide"),(640,"wide")): c.blob(x,200,55,m,col="#BFB6A8")
        c.blob(470,185,75,"smug"); c.line([540,175,570,100],ink,7); c.circ(572,95,9,fill=c.ac)
        c.bubble(380,10,690,60,(480,100),fill="white"); c.text(535,35,"Y entonces…",F(SANSB,28),ink,"mm")
        c.circ(470,245,0,fill=ink)

for i,(a,b) in enumerate(cards,1):
    bg,fg,ac=palettes[(i-1)%4]
    im=Image.new("RGB",(W,W),bg); d=ImageDraw.Draw(im); m=84
    d.rectangle([m,m-20,m+90,m-10],fill=ac)
    fa=ImageFont.truetype(SERIF,56); fbf=ImageFont.truetype(SANS,36)
    def wrap(t,f,mw):
        ws,ls,cur=t.split(" "),[],""
        for w in ws:
            tt=(cur+" "+w).strip()
            if d.textlength(tt,font=f)<=mw: cur=tt
            else: ls.append(cur); cur=w
        ls.append(cur); return ls
    la=wrap(a,fa,W-2*m); lb=wrap(b,fbf,W-2*m)
    y=m+20
    for l in la: d.text((m,y),l,font=fa,fill=fg); y+=70
    y+=22
    for l in lb: d.text((m,y),l,font=fbf,fill=ac); y+=50
    c=C(W,400,fg,ac,bg); scene(i,c)
    layer=c.get(); bb=layer.getchannel("A").getbbox(); layer=layer.crop(bb)
    top=y+20; avail=(W-m-60)-top
    sc=min(920/layer.width, avail/layer.height, 1.7)
    layer=layer.resize((int(layer.width*sc),int(layer.height*sc)),Image.LANCZOS)
    ox=(W-layer.width)//2
    im.paste(layer,(ox,top+(avail-layer.height)//2),layer)
    d.text((m,W-m-8),NAME,font=ImageFont.truetype(SANSB,26),fill=fg)
    d.text((W-m-44,W-m-8),f"{i:02d}",font=ImageFont.truetype(SANSB,26),fill=ac)
    im.save(f"{out}/meme_{i:02d}.png")
print("ok")
