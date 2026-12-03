import sys, math
src=open('memes.py').read().split("def scene")[0].replace("out = sys.argv[1]","out='.'")
exec(src)
INK="#1E1E1E"
def bed(c,x,y,mood):
    c.rect(x,y+60,x+480,y+130,fill="#8FA5C7",outline=INK,w=4,r=12)
    c.rect(x+10,y+30,x+150,y+80,fill="white",outline=INK,w=4,r=18)
    c.blob(x+82,y+32,58,mood)
    c.rect(x+150,y+45,x+470,y+120,fill="#E8A87C",outline=INK,w=4,r=14)
def star(c,cx,cy,R,fill):
    pts=[]
    for i in range(10):
        r=R if i%2==0 else R*0.45; a=-math.pi/2+i*math.pi/5
        pts+= [cx+r*math.cos(a),cy+r*math.sin(a)]
    c.poly(pts,fill)
def car(c,x,y,col):
    c.rect(x,y+30,x+170,y+80,fill=col,outline=INK,w=4,r=14); c.rect(x+30,y,x+130,y+40,fill=col,outline=INK,w=4,r=14)
    c.rect(x+42,y+8,x+118,y+36,fill="#BFE3F2")
    c.circ(x+38,y+82,18,fill=INK); c.circ(x+132,y+82,18,fill=INK)
def cal(c,x,y,w,h,t):
    c.rect(x,y,x+w,y+h,fill="white",outline=INK,w=4,r=10); c.rect(x,y,x+w,y+h*0.28,fill="#E55B4B",outline=INK,w=4,r=10)
    c.text(x+w/2,y+h*0.62,t,F(SANSB,46),INK,"mm")
def scene(n,c):
    fb=F(SANSB,30); fs=F(SANSB,24); ff=F(SANS,22)
    if n==1:
        c.rect(380,110,760,260,fill="#E55B4B",outline=INK,w=5,r=22)
        for x in (410,520,630): c.rect(x,135,x+90,185,fill="#BFE3F2",outline=INK,w=3,r=6)
        c.circ(470,262,26,fill=INK); c.circ(680,262,26,fill=INK)
        c.text(570,215,"LÍNEA 7",fs,"white","mm")
        for yy in (190,220): c.line([40,yy,110,yy],c.fg,5)
        c.blob(200,210,70,"wide"); c.bubble(80,40,330,100,(190,140),fill="white"); c.text(205,70,"¡Espere!",fb,INK,"mm")
    if n==2:
        c.text(400,60,"Cargando tu mejor versión…",fb,c.fg,"mm")
        c.rect(100,110,700,190,fill="white",outline=INK,w=5,r=30); c.rect(108,118,430,182,fill="#3E9B63",r=26)
        c.text(400,150,"63%",F(SANSB,40),INK,"mm"); c.blob(400,300,0,"happy") if False else None
        c.blob(400,290,70,"calm")
    if n==3:
        c.blob(300,130,78,"smug")
        c.poly([190,190,410,190,380,330,220,330],"white"); c.line([190,190,220,330,380,330,410,190],INK,5)
        c.rect(180,180,420,205,fill="#D9D3C8",outline=INK,w=4,r=8)
        c.arc(380,215,470,300,270,90,INK,6); c.text(300,270,"LUNES",fs,INK,"mm")
        for x in (270,310,350): c.line([x,60,x-12,30,x+8,5],c.fg,4)
    if n==4:
        cal(c,100,40,250,260,"LUN"); c.blob(560,190,90,"smug")
        c.bubble(400,30,780,95,(530,125),fill="white"); c.text(590,62,"Desde el lunes empiezo",fb,INK,"mm")
    if n==5:
        c.circ(260,190,120,fill="white",outline=INK,w=6); c.circ(160,85,38,fill="#F2B84B",outline=INK,w=5); c.circ(360,85,38,fill="#F2B84B",outline=INK,w=5)
        c.text(260,195,"5:00",F(SANSB,54),INK,"mm"); c.line([260,190,260,120],INK,5)
        c.blob(560,200,95,"tired"); c.text(700,80,"Zzz",F(SANSB,44),c.fg)
    if n==6:
        c.rect(60,280,740,305,fill="#9C6B3F",outline=INK,w=4,r=6); c.line([110,305,110,360],INK,8); c.line([690,305,690,360],INK,8)
        c.blob(260,190,80,"sweat"); c.rect(380,200,520,275,fill="#C8CDD3",outline=INK,w=4,r=6)
        c.poly([590,275,570,225,600,235,605,190,640,245,660,225,675,275],"#FF7A2F"); c.poly([605,275,598,250,618,255,630,275],"#FFD23F")
        c.bubble(60,20,400,80,(240,110),fill="white"); c.text(230,50,"Todo bajo control",fb,INK,"mm")
    if n==7:
        c.circ(260,200,130,fill="white",outline=INK,w=5); c.circ(260,200,85,fill="#F2EFEA",outline="#CFCAC0",w=3)
        for (x,y) in((220,180),(290,170),(250,235)): c.ell(x-30,y-18,x+30,y+18,fill="#C98A4B",outline=INK,w=3)
        c.rect(520,80,720,130,fill=INK,r=10); c.text(620,106,"3:00 p. m.",F(SANSB,34),"#FF5A4F","mm")
        c.blob(620,250,70,"happy")
    if n==8:
        c.rect(80,220,600,310,fill="#6F8FB8",outline=INK,w=5,r=20); c.rect(60,180,130,310,fill="#5A7AA3",outline=INK,w=5,r=16); c.rect(550,180,620,310,fill="#5A7AA3",outline=INK,w=5,r=16)
        c.blob(340,170,85,"sleep"); c.text(560,70,"Zzz",F(SANSB,44),c.fg)
        c.rect(640,150,800,215,fill="white",outline=INK,w=4,r=12); c.text(720,172,"modo ahorro",fs,INK,"mm"); c.text(720,198,"batería: 5 %",ff,INK,"mm")
    if n==9:
        bed(c,60,160,"calm")
        c.bubble(150,20,560,85,(180,150),fill="white"); c.text(355,53,"Ya casi llego",fb,INK,"mm")
        c.rect(580,170,720,240,fill=INK,r=12); c.text(650,205,"📍casa",ff,"white","mm") if False else c.text(650,205,"en casa",ff,"white","mm")
    if n==10:
        cal(c,480,40,210,230,"LUN"); c.text(585,0,"",ff,c.fg) if False else None; 
        for sx in (-1,1): c.circ(585+sx*34,74,15,fill="white",outline=INK,w=3); c.circ(585+sx*34,77,5,fill=INK)
        c.blob(190,200,95,"smug"); c.circ(340,250,48,fill="#E08FB0",outline=INK,w=5); c.circ(340,250,16,fill=c.bg,outline=INK,w=4)
        c.text(250,330,"mañana empiezo",ff,c.fg,"mm") if False else None
    if n==11:
        c.blob(250,190,100,"wide")
        c.circ(206,175,36,fill=c.ac,outline=INK,w=4); c.circ(294,175,36,fill=c.ac,outline=INK,w=4)
        c.rect(480,90,640,250,fill=INK,r=20); c.rect(490,105,630,235,fill="#EFE7DC",r=10); c.text(560,170,"$ ???",F(SANSB,44),INK,"mm")
    if n==12:
        c.rect(60,230,330,310,fill="#8FA5C7",outline=INK,w=4,r=10); c.rect(80,190,310,235,fill="white",outline=INK,w=4,r=6)
        c.text(195,213,"ENTREGA: HOY",fs,"#E55B4B","mm")
        c.blob(190,115,0,"wide") if False else None
        c.blob(450,170,85,"sweat"); c.rect(380,240,540,300,fill="#C8CDD3",outline=INK,w=4,r=6)
        c.rect(620,100,800,180,fill=INK,r=14); c.text(710,142,"11:59",F(SANSB,58),"#FF5A4F","mm")
    if n==13:
        c.rect(60,240,740,270,fill="#9C6B3F",outline=INK,w=4,r=6)
        for x in (110,260,410,560): c.blob(x,185,48,"tired",col="#BFB6A8")
        c.rect(300,10,500,80,fill="white",outline=INK,w=4,r=8); c.poly([300,10,400,55,500,10],"#DDD"); c.line([300,10,400,55,500,10],INK,4)
        c.text(400,120,"Esto pudo ser un correo",fb,c.fg,"mm")
    if n==14:
        c.rect(60,100,420,300,fill="white",outline=INK,w=5,r=8); c.line([60,100,240,220,420,100],INK,5); c.line([60,300,200,190],INK,3); c.line([420,300,280,190],INK,3)
        c.blob(600,200,90,"wide"); c.bubble(470,20,780,80,(580,115),fill="white"); c.text(625,50,"Quedo atento…",fb,INK,"mm")
        c.text(600,320,"(por favor, responde hoy)",ff,c.fg,"mm")
    if n==15:
        c.rect(60,30,740,330,fill="white",outline=INK,w=5,r=12); c.rect(60,30,740,80,fill="#D9D3C8",outline=INK,w=5,r=12)
        for i in range(11): c.rect(70+i*58,40,120+i*58,78,fill="#F2EFEA",outline=INK,w=2,r=6)
        c.blob(400,215,80,"calm")
        for (x,y) in((120,120),(560,110),(640,260),(150,270)): c.rect(x,y,x+90,y+40,fill="#E3E8EF",outline="#BBB",w=2,r=6)
    if n==16:
        c.rect(60,280,540,305,fill="#9C6B3F",outline=INK,w=4,r=6); c.rect(300,230,470,285,fill="#C8CDD3",outline=INK,w=4,r=6)
        c.blob(190,190,80,"tired"); c.rect(170,265,210,300,fill=c.ac,outline=INK,w=3,r=4) if False else None
        c.bubble(580,60,800,140,(520,190),fill="white"); c.text(690,88,"Mi espalda:",fs,INK,"mm"); c.text(690,118,"«¡Existo!»",fb,INK,"mm")
    if n==17:
        c.rect(40,290,800,305,fill="#6B6F76"); 
        for x in range(60,800,90): c.rect(x,293,x+40,300,fill="white")
        car(c,60,200,"#3E9B63"); car(c,300,200,"#F2B84B"); car(c,540,200,"#E55B4B")
        c.blob(385,150,34,"tired")
        c.bubble(160,10,700,70,(380,120),fill="white"); c.text(430,40,"¿Y si me mudo al campo?",fb,INK,"mm")
    if n==18:
        c.rect(430,40,610,320,fill=INK,r=26); c.rect(442,60,598,300,fill="#EFE7DC",r=14)
        c.circ(600,48,34,fill="#E55B4B",outline="white",w=3); c.text(600,50,"47",F(SANSB,30),"white","mm")
        c.text(520,140,"Equipo",ff,INK,"mm"); c.text(520,175,"¿Ya viste?",fs,INK,"mm"); c.text(520,215,"URGENTE!!",F(SANSB,22),"#E55B4B","mm")
        c.blob(230,210,100,"smug"); c.rect(150,175,215,205,fill=INK,r=10); c.rect(245,175,310,205,fill=INK,r=10); c.line([215,188,245,188],INK,5)
        c.bubble(90,30,380,85,(220,115),fill="white"); c.text(235,58,"Visto… mañana",fb,INK,"mm")
    if n==19:
        c.ell(170,130,440,300,fill="#5CA06F",outline=INK,w=5); 
        for (a,b,cc,d) in((230,170,290,230),(300,150,370,215),(250,240,320,290),(340,230,400,285)): c.ell(a,b,cc,d,outline="#3F7A50",w=4)
        c.circ(480,225,38,fill="#7DBB88",outline=INK,w=5); c.circ(492,215,6,fill=INK); c.arc(470,225,505,250,20,160,INK,3)
        c.rect(200,290,250,320,fill="#7DBB88",outline=INK,w=4,r=6); c.rect(370,290,420,320,fill="#7DBB88",outline=INK,w=4,r=6)
        c.line([700,60,700,320],INK,6); c.poly([700,60,780,90,700,120],"#E55B4B"); c.text(740,330,"META",fs,c.fg,"mm")
        c.bubble(100,20,360,80,(300,120),fill="white"); c.text(230,50,"Voy bien, gracias",fb,INK,"mm")
    if n==20:
        c.blob(300,170,110,"happy"); c.poly([260,260,230,380,300,340,370,380,340,260],"#E55B4B")
        c.circ(300,330,44,fill="#F2B84B",outline=INK,w=5); c.text(300,332,"1",F(SANSB,40),INK,"mm")
        c.text(560,150,"Premio:",F(SANSB,34),c.fg,"mm"); c.text(560,195,"sobrevivir al día",F(SANSB,34),c.ac,"mm")
    if n==21:
        bed(c,60,180,"wide")
        c.bubble(120,10,620,80,(160,150),fill="white"); c.text(370,45,"¿Te acuerdas de lo de 2017?",fb,INK,"mm")
    if n==22:
        c.rect(100,70,700,140,fill="white",outline=INK,w=5,r=34); c.text(140,105,"¿qué hago con mi vida?",F(SANSB,32),INK,"lm")
        c.circ(655,105,18,outline=INK,w=5); c.line([668,118,685,135],INK,5)
        c.text(400,200,"Sin resultados",F(SANSB,34),c.fg,"mm"); c.blob(400,310,65,"sweat")
    if n==23:
        bed(c,60,160,"sleep")
        c.text(580,95,"Zzz",F(SANSB,44),c.fg); c.rect(560,170,780,250,fill="white",outline=INK,w=4,r=12)
        c.text(670,195,"+8 horas",F(SANSB,28),INK,"mm"); c.text(670,226,"riesgo: cero",ff,"#3E7C59","mm"); c.poly([740,160,760,130,780,160],"#3E9B63")
    if n==24:
        c.circ(230,200,120,fill="white",outline=INK,w=5); c.circ(230,200,80,fill="#F2EFEA",outline="#CFCAC0",w=3)
        c.circ(200,185,9,fill=INK); c.circ(260,185,9,fill=INK); c.arc(195,200,265,250,10,170,INK,5)
        star(c,350,95,38,"#F2B84B"); c.blob(560,200,95,"happy"); star(c,650,110,26,"#F2B84B")
        c.text(560,330,"lo bueno de hoy:",fs,c.fg,"mm"); c.text(560,360,"el almuerzo",fb,c.ac,"mm")

M=[("Hoy no tienes que ser productivo.","Con no perder el bus ya vas ganando."),
("Tu mejor versión","todavía está en proceso de carga."),
("El café no resuelve tus problemas.","Pero te da fuerzas para ignorarlos con dignidad."),
(f"Empezar tarde es mejor que seguir pensando en{NB}empezar.",None),
("Levantarse temprano","es un acto de fe en que hoy será mejor que ayer."),
("Respira. Nadie sabe lo que está haciendo.","Algunos solo lo disimulan mejor.")]
L=[("Almorzar a las 3 p. m.","es una decisión valiente, no un descuido."),
("No es pereza.","Es ahorro de energía para emergencias que nunca llegan."),
("Dijiste “ya casi llego”","desde tu cama."),
("La dieta empieza el lunes.","Los lunes ya lo saben y se esconden."),
("Mi plan de ahorro:","no mirar el saldo."),
("Dejar todo para última hora,","al menos es una forma de ser constante.")]
T=[("Reunión de una hora","que pudo ser un correo de tres líneas."),
("“Quedo atento”","es la forma profesional de decir “ojalá respondas hoy”."),
("Tu valor no depende","de cuántas pestañas tienes abiertas."),
("Trabajar duro está bien.","Pero tu espalda también cuenta como compañera de trabajo."),
("El trancón también es tiempo para pensar.","Casi siempre en lo mismo."),
("Salir del trabajo y no contestar el chat","es un deporte extremo.")]
N=[("Ir despacio no es ir mal.","La tortuga también llegó, y con mejor paisaje."),
("A veces el mayor logro del día","es haber sobrevivido al día."),
("Tu cerebro a las 11 p. m.:","“¿Y si recordamos lo de 2017?”"),
("No tienes que tener todo resuelto.","Ni el buscador sabe qué hacer con tu vida."),
("Dormir temprano","es la mejor inversión: cero riesgo y buen rendimiento."),
("Termina el día con una pregunta:","¿qué fue lo bueno de hoy? Aunque sea el almuerzo.")]
slots=[(M,"0700",0),(L,"1230",3),(T,"1830",2),(N,"2130",1)]
PAL=[("#F6F1E9","#1E1E1E","#D9552B"),("#1F2A44","#F6F1E9","#F2B84B"),("#E8EFE6","#22302A","#3E7C59"),("#FBE9E4","#2A1E1B","#C8402A")]
W=1080; m=84; idx=0
for lst,hora,pi in slots:
    for d,(a,b) in enumerate(lst,1):
        idx+=1
        sn=idx
        bg,fg,ac=PAL[pi]
        im=Image.new("RGB",(W,W),bg); dr=ImageDraw.Draw(im)
        dr.rectangle([m,m-20,m+90,m-10],fill=ac)
        fa=ImageFont.truetype(SERIF,56); fbf=ImageFont.truetype(SANS,36)
        def wrap(t,f,mw):
            ws,ls,cur=t.split(" "),[],""
            for w in ws:
                tt=(cur+" "+w).strip()
                if dr.textlength(tt,font=f)<=mw: cur=tt
                else: ls.append(cur); cur=w
            ls.append(cur); return ls
        la=wrap(a,fa,W-2*m); lb=wrap(b,fbf,W-2*m) if b else []
        y=m+20
        for l in la: dr.text((m,y),l,font=fa,fill=fg); y+=70
        y+=22
        for l in lb: dr.text((m,y),l,font=fbf,fill=ac); y+=50
        c=C(W,420,fg,ac,bg); scene(sn,c)
        layer=c.get(); bb=layer.getchannel("A").getbbox(); layer=layer.crop(bb)
        top=y+20; avail=(W-m-60)-top
        sc=min(920/layer.width,avail/layer.height,1.7)
        layer=layer.resize((int(layer.width*sc),int(layer.height*sc)),Image.LANCZOS)
        im.paste(layer,((W-layer.width)//2,top+(avail-layer.height)//2),layer)
        dr.text((m,W-m-8),NAME,font=ImageFont.truetype(SANSB,26),fill=fg)
        im.save(f"/home/claude/lote2/dia{d}_{hora}_{sn:02d}.png")
print("ok")
