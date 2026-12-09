"""Lote 3: días 9 a 14. Dibuja las imágenes en img/ y agrega los items a queue.json."""
import os, sys, math, json
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
src = open(os.path.join(AQUI, "memes.py"), encoding="utf-8").read().split("def scene")[0]
exec(src.replace("out = sys.argv[1]", "out='.'"))

INK = "#1E1E1E"; WOOD = "#9C6B3F"; BLUE = "#8FA5C7"; RED = "#E55B4B"; YEL = "#F2B84B"; GRN = "#3E9B63"; GRAY = "#C8CDD3"

def say(c, x0, y0, x1, y1, tail, t, size=28):
    c.bubble(x0, y0, x1, y1, tail)
    c.text((x0+x1)/2, (y0+y1)/2, t, F(SANSB, size), INK, "mm")
def box(c, x0, y0, x1, y1, fill="white", r=12): c.rect(x0, y0, x1, y1, fill=fill, outline=INK, w=4, r=r)
def label(c, x, y, t, size=26, fill=None, font=SANSB): c.text(x, y, t, F(font, size), fill or c.fg, "mm")
def table(c, x0, y, x1):
    box(c, x0, y, x1, y+25, WOOD, 6); c.line([x0+50, y+25, x0+50, y+80], INK, 8); c.line([x1-50, y+25, x1-50, y+80], INK, 8)
def sun(c, x, y, r):
    for i in range(8):
        a = i*math.pi/4
        c.line([x+math.cos(a)*(r+10), y+math.sin(a)*(r+10), x+math.cos(a)*(r+30), y+math.sin(a)*(r+30)], YEL, 7)
    c.circ(x, y, r, fill=YEL, outline=INK, w=4)
def sock(c, x, y, col):
    c.poly([x, y, x+45, y, x+45, y+70, x+90, y+95, x+75, y+130, x, y+95], col)
    c.line([x, y, x+45, y, x+45, y+70, x+90, y+95, x+75, y+130, x, y+95, x, y], INK, 4)
    c.rect(x, y, x+45, y+18, fill="white", outline=INK, w=3)

def s9m(c):  # tender la cama
    box(c, 90, 140, 120, 330, WOOD, 6); box(c, 110, 220, 570, 300, BLUE); box(c, 130, 185, 250, 225, "white", 18)
    box(c, 260, 212, 560, 292, "#E8A87C"); c.line([280, 240, 540, 240], "white", 6)
    c.blob(700, 245, 75, "happy"); c.circ(700, 90, 50, fill=GRN, outline=INK, w=4)
    c.line([675, 90, 695, 112, 730, 70], "white", 10); label(c, 700, 355, "victoria n.° 1")
def s10m(c):  # ganas llegan tarde
    c.line([40, 300, 800, 300], c.fg, 5); c.blob(430, 230, 70, "calm"); label(c, 430, 340, "tú, empezando")
    c.blob(130, 245, 52, "sweat", col=YEL); label(c, 130, 340, "las ganas")
    say(c, 40, 80, 290, 140, (130, 185), "¡Ya voy!")
    c.line([720, 300, 720, 120], INK, 6); c.poly([720, 120, 800, 150, 720, 180], GRN)
def s11m(c):  # háblate bonito
    c.ell(120, 190, 300, 320, fill="#C98A4B", outline=INK, w=5); c.circ(210, 160, 70, fill="#C98A4B", outline=INK, w=5)
    c.ell(115, 110, 170, 220, fill="#8A5A2E", outline=INK, w=4); c.ell(250, 110, 305, 220, fill="#8A5A2E", outline=INK, w=4)
    c.circ(188, 150, 8, fill=INK); c.circ(232, 150, 8, fill=INK); c.ell(196, 172, 224, 192, fill=INK); c.arc(185, 180, 235, 215, 20, 160, INK, 4)
    c.blob(600, 240, 90, "happy"); say(c, 340, 40, 780, 110, (540, 145), "¡Muy bien, vas aprendiendo!", 26)
def s12m(c):  # paso chiquito hasta la ducha
    box(c, 40, 230, 220, 290, BLUE); box(c, 55, 205, 120, 238, "white", 10)
    for x, y in ((270, 290), (340, 270), (410, 290), (480, 270)): c.ell(x, y, x+35, y+18, fill=c.fg)
    box(c, 580, 60, 770, 300, "#DCEEF6"); c.line([740, 60, 740, 90, 670, 90, 670, 110], INK, 7); c.poly([640, 135, 700, 135, 670, 105], INK)
    for x in (650, 670, 690):
        for y in (150, 175, 200): c.line([x, y, x, y+12], "#2E7DD1", 4)
    c.blob(670, 250, 45, "calm"); label(c, 360, 200, "pasito a pasito")
def s13m(c):  # plantas
    sun(c, 120, 90, 45)
    c.poly([300, 220, 460, 220, 435, 330, 325, 330], "#C8643C"); box(c, 285, 200, 475, 228, "#D9784B", 6)
    c.line([380, 200, 380, 90], "#3F7A50", 9); c.ell(300, 100, 380, 145, fill=GRN, outline=INK, w=3); c.ell(380, 70, 465, 118, fill=GRN, outline=INK, w=3)
    c.blob(660, 250, 80, "wide"); say(c, 530, 60, 780, 130, (620, 160), "¡¡CRECE!!", 36)
    c.line([560, 55, 750, 140], RED, 8)
def s14m(c):  # un mal rato
    for i in range(24):
        x = 60 + (i % 8)*68; y = 60 + (i//8)*68
        box(c, x, y, x+56, y+56, "#8D96A0" if i == 8 else "#FFE08A", 10)
    c.blob(720, 190, 75, "calm"); label(c, 330, 300, "1 hora gris  ·  23 por estrenar", 28)

def s9l(c):  # nevera
    box(c, 120, 20, 330, 340, "#E9EEF2", 22); box(c, 135, 35, 315, 325, "#CFE8F5", 14)
    for y in (125, 220): c.line([135, y, 315, y], INK, 4)
    box(c, 200, 180, 240, 218, "#FFE08A", 8); label(c, 225, 100, "(un limón)", 20, INK)
    c.circ(220, 105, 0, fill=INK); box(c, 330, 20, 420, 340, "#DDE3E8", 14); c.line([345, 150, 345, 220], INK, 7)
    c.blob(590, 230, 90, "wide"); say(c, 450, 40, 760, 105, (560, 140), "¿Y ahora sí?")
    label(c, 590, 350, "intento n.° 5")
def s10l(c):  # recipientes sin tapa
    for x, y, col in ((80, 230, "#BFE3F2"), (230, 230, "#F7C9D4"), (155, 160, "#CDEFC6"), (380, 230, "#FFE08A")):
        c.poly([x, y, x+130, y, x+112, y+70, x+18, y+70], col); c.line([x, y, x+130, y, x+112, y+70, x+18, y+70, x, y], INK, 4)
    c.ell(90, 60, 190, 100, fill=RED, outline=INK, w=4); box(c, 330, 70, 380, 120, GRN, 8); c.poly([430, 120, 465, 55, 500, 120], YEL)
    c.blob(660, 230, 85, "sweat"); label(c, 660, 90, "¿Cuál va con cuál?", 24)
def s11l(c):  # la silla
    box(c, 200, 40, 225, 340, WOOD, 6); box(c, 200, 235, 420, 260, WOOD, 6); c.line([405, 260, 405, 340], INK, 10)
    c.ell(185, 140, 440, 245, fill="#6F8FB8", outline=INK, w=4); c.ell(200, 90, 380, 175, fill=RED, outline=INK, w=4)
    c.ell(170, 50, 320, 125, fill=GRN, outline=INK, w=4); c.ell(250, 30, 360, 85, fill=YEL, outline=INK, w=4)
    c.circ(290, 195, 20, fill="white", outline=INK, w=3); c.circ(350, 195, 20, fill="white", outline=INK, w=3); c.circ(290, 200, 7, fill=INK); c.circ(350, 200, 7, fill=INK)
    say(c, 480, 60, 780, 130, (470, 190), "No puedo más")
    c.blob(650, 260, 70, "smug")
def s12l(c):  # buscar el celular
    c.poly([330, 155, 800, 40, 800, 320], "#FFF3B0")
    c.blob(180, 190, 100, "sweat"); box(c, 270, 120, 340, 230, INK, 12); c.circ(322, 140, 9, fill="white")
    say(c, 60, 10, 380, 70, (170, 100), "¿Dónde lo dejé?")
    box(c, 560, 160, 760, 215, BLUE); label(c, 660, 255, "aquí tampoco", 26, INK)
def s13l(c):  # medias solteras
    box(c, 270, 30, 570, 340, "#E9EEF2", 20); box(c, 290, 45, 550, 85, GRAY, 8); c.circ(520, 65, 12, fill=RED, outline=INK, w=3)
    c.circ(420, 210, 105, fill="#BFE3F2", outline=INK, w=8)
    sock(c, 380, 145, RED)
    sock(c, 60, 100, RED); sock(c, 150, 150, RED); label(c, 140, 320, "entran: 2")
    sock(c, 650, 130, RED); label(c, 695, 320, "sale: 1")
def s14l(c):  # galletas
    box(c, 90, 110, 330, 320, "#7C5CC4", 18); label(c, 210, 215, "GALLETAS", 32, "white"); label(c, 210, 270, "(vacío)", 24, "white")
    for x, y in ((380, 300), (420, 280), (455, 310), (350, 330)): c.circ(x, y, 8, fill="#C98A4B", outline=INK, w=2)
    c.blob(630, 220, 100, "smug")
    for x, y in ((590, 270), (665, 280), (700, 250)): c.circ(x, y, 6, fill="#7A4A22")
    say(c, 440, 30, 780, 95, (590, 130), "Solo era una…")

def s9t(c):  # me escuchan
    box(c, 90, 30, 750, 320, INK, 18)
    for i, m in enumerate(("wide", "tired", "wide", "sleep")):
        x = 110 + (i % 2)*315; y = 48 + (i//2)*133
        box(c, x, y, x+305, y+123, "#33415C", 10); c.blob(x+70, y+62, 42, m, col="#BFB6A8" if i else YEL)
    say(c, 200, 62, 395, 110, (190, 118), "¿Me oyen?", 26)
    label(c, 600, 112, "(sin audio)", 22, "white"); label(c, 265, 245, "¿Aló?", 26, "white"); label(c, 580, 245, "Zzz", 30, "white")
    box(c, 330, 320, 510, 345, GRAY, 4)
def s10t(c):  # viernes 5 pm
    c.circ(170, 180, 125, fill="white", outline=INK, w=7)
    c.line([170, 180, 170, 90], INK, 7); c.line([170, 180, 215, 258], INK, 9); c.circ(170, 180, 10, fill=INK)
    label(c, 170, 340, "viernes")
    c.blob(650, 250, 75, "sweat"); c.blob(430, 260, 62, "happy", col="#BFB6A8")
    say(c, 330, 50, 760, 130, (440, 175), "¿Tienes un minutico?", 32)
def s11t(c):  # loza
    box(c, 90, 230, 560, 330, GRAY); c.ell(120, 215, 400, 265, fill="#7B848E", outline=INK, w=4)
    c.line([440, 230, 440, 120, 340, 120, 340, 150], INK, 14)
    for y in (170, 195): c.line([340, y, 340, y+14], "#2E7DD1", 6)
    c.circ(260, 205, 55, fill="white", outline=INK, w=5); c.circ(260, 205, 32, outline="#CFCAC0", w=3)
    for x, y, r in ((190, 175, 14), (320, 215, 18), (215, 140, 9)): c.circ(x, y, r, fill="white", outline="#6EC1E4", w=3)
    c.blob(680, 230, 85, "smug")
    label(c, 680, 80, "Nivel: leyenda", 28)
def s12t(c):  # lista que se reencarna
    box(c, 140, 20, 440, 345, "white", 14)
    for i, t in enumerate(("Responder", "Pagar", "Llamar", "Organizar", "Repetir")):
        y = 65 + i*57
        box(c, 165, y-17, 199, y+17, "white", 6); c.text(220, y, t, F(SANSB, 28), INK, "lm")
        if i < 2: c.line([168, y, 180, y+14, 205, y-18], GRN, 7)
    c.arc(500, 70, 640, 210, 40, 330, c.ac, 12); c.poly([615, 65, 655, 130, 585, 125], c.ac)
    c.blob(610, 280, 65, "tired")
def s13t(c):  # final final
    for i, t in enumerate(("informe_final", "informe_final_v2", "informe_final_ya", "final_ahora_sí_7")):
        y = 40 + i*75
        box(c, 80, y, 130, y+60, "white", 6); c.line([90, y+18, 120, y+18], GRAY, 4); c.line([90, y+32, 120, y+32], GRAY, 4)
        box(c, 145, y+5, 500, y+55, "#FFE08A" if i == 3 else "white", 10); c.text(165, y+30, t, F(SANSB, 28), INK, "lm")
    c.blob(670, 220, 95, "sweat"); label(c, 670, 80, "Esta sí es.", 30)
def s14t(c):  # zapatos
    box(c, 80, 230, 520, 320, "#6F8FB8", 20); box(c, 60, 170, 130, 320, "#5A7AA3", 16); box(c, 470, 170, 540, 320, "#5A7AA3", 16)
    c.blob(300, 175, 85, "calm")
    for x in (600, 700):
        box(c, x, 285, x+80, 320, RED, 14); box(c, x, 255, x+42, 300, RED, 10)
    label(c, 690, 220, "libertad", 30); label(c, 300, 50, "Aaah…", 40)

def moon(c, x, y, r=34):
    c.circ(x, y, r, fill="#F2D86B"); c.circ(x+r*0.45, y-r*0.3, r*0.85, fill=c.bg)

def s9n(c):  # discusión en la ducha
    box(c, 200, 20, 560, 345, "#DCEEF6", 20)
    c.line([530, 40, 450, 40, 450, 65], INK, 8); c.poly([420, 95, 480, 95, 450, 62], INK)
    for x in (430, 450, 470):
        for y in (110, 140): c.line([x, y, x, y+14], "#2E7DD1", 5)
    c.blob(380, 240, 90, "smug")
    for x, y, r in ((320, 170, 26), (360, 155, 32), (405, 165, 24)): c.circ(x, y, r, fill="white", outline=INK, w=3)
    say(c, 580, 70, 800, 150, (500, 200), "¡Y además…!")
    label(c, 690, 250, "3 días", 34); label(c, 690, 290, "después", 34)
def s10n(c):  # bolsa de bolsas
    c.poly([190, 130, 410, 130, 450, 340, 150, 340], "white"); c.line([190, 130, 410, 130, 450, 340, 150, 340, 190, 130], INK, 5)
    c.arc(215, 70, 300, 180, 180, 360, INK, 7); c.arc(300, 70, 385, 180, 180, 360, INK, 7)
    for x, y, col in ((230, 180, "#BFE3F2"), (330, 200, "#F7C9D4"), (200, 260, "#CDEFC6"), (300, 275, "#FFE08A")):
        c.ell(x, y, x+85, y+50, fill=col, outline=INK, w=3)
    c.blob(640, 240, 90, "smug"); say(c, 490, 50, 780, 120, (600, 150), "Por si acaso")
def s11n(c):  # siesta
    c.blob(180, 220, 65, "wide"); say(c, 60, 60, 300, 125, (170, 155), "¡No quiero!"); label(c, 180, 330, "antes")
    c.line([400, 40, 400, 340], c.fg, 4)
    box(c, 490, 245, 790, 295, BLUE); box(c, 500, 215, 590, 255, "white", 16); c.blob(560, 215, 55, "sleep")
    box(c, 600, 225, 780, 285, "#E8A87C", 14); label(c, 690, 90, "Zzz", 44); label(c, 640, 330, "hoy")
def s12n(c):  # control remoto
    box(c, 80, 200, 560, 310, "#6F8FB8", 24); box(c, 50, 160, 120, 320, "#5A7AA3", 18); box(c, 520, 160, 590, 320, "#5A7AA3", 18)
    c.line([320, 205, 320, 305], INK, 4); c.poly([150, 195, 185, 110, 245, 195], "#E8A87C")
    c.blob(670, 250, 75, "sweat"); say(c, 480, 40, 800, 110, (640, 165), "¿Y el control?")
    box(c, 290, 315, 345, 365, INK, 8); c.circ(317, 330, 7, fill=RED)
    c.line([440, 342, 365, 342], c.fg, 5); c.poly([355, 342, 378, 330, 378, 354], c.fg); label(c, 515, 342, "aquí está", 24)
def s13n(c):  # mecedora
    c.arc(130, 140, 450, 340, 35, 145, WOOD, 18)
    box(c, 200, 60, 230, 300, WOOD, 6); box(c, 200, 230, 390, 255, WOOD, 6); c.line([370, 255, 370, 312], WOOD, 14)
    c.blob(305, 170, 70, "tired")
    for x0, a0, a1 in ((60, 130, 230), (440, -50, 50)): c.arc(x0, 190, x0+90, 300, a0, a1, c.fg, 6)
    say(c, 430, 30, 780, 100, (400, 140), "¿Y si pasa algo?")
    label(c, 650, 220, "km recorridos:", 28); label(c, 650, 270, "0", 56, c.ac)
def s14n(c):  # nadie piensa en tu error
    moon(c, 760, 50)
    for x, t in ((150, "¿Dije “igualmente”?"), (620, "¿Saludé raro?")):
        c.blob(x, 250, 70, "sweat", col="#BFB6A8"); say(c, x-140, 70, x+140, 140, (x, 175), t, 24)
    c.blob(385, 270, 75, "calm"); label(c, 385, 360, "tú", 28)

# (titular, remate, escena, texto de la publicación, etiquetas de tema)
M = [
 ("Tender la cama ya cuenta.", "Es la primera victoria del día y nadie te la quita.", s9m,
  "Primera victoria del día: lista. 🛏️ ¿Tú tiendes la cama o la dejas «ventilando»?", "#BuenosDias #TenderLaCama"),
 ("No necesitas ganas para empezar.", "A veces llegan a mitad de camino, tarde como siempre.", s10m,
  "Las ganas también cogen trancón. 🐢 ¿Qué vas a empezar hoy así sea sin ellas?", "#BuenosDias #Motivacion"),
 ("Hoy háblate bonito.", "Como le hablas a un perrito que apenas está aprendiendo.", s11m,
  "Con la misma paciencia, porfa. 🐶 ¿Qué cosa bonita te vas a decir hoy?", "#BuenosDias #AmorPropio"),
 ("Un paso chiquito sigue siendo un paso.", "Aunque sea de la cama a la ducha.", s12m,
  "Hoy se avanza, así sea hasta la ducha. 🚿 ¿Cuál es tu pasito de hoy?", "#BuenosDias #PasoAPaso"),
 ("Las plantas no crecen a los gritos.", "Tú tampoco: date tiempo, agua y un poquito de sol.", s13m,
  "Menos regaño y más agüita. 🌱 ¿Cómo te vas a cuidar hoy?", "#Reflexiones #Paciencia"),
 ("Un mal rato no es un mal día.", "No le regales las otras 23 horas.", s14m,
  "Un tropiezo no se lleva todo el día. ☀️ ¿Qué te ayuda a empezar de nuevo?", "#BuenosDias #NuevoIntento"),
]
L = [
 (f"Abrir la nevera cinco veces no hace aparecer comida{NB}nueva.", "Pero la fe es lo último que se pierde.", s9l,
  "A la quinta tal vez aparezca un postre. 🧊 ¿Cuántas veces la abres tú?", "#Nevera #Reflexiones"),
 ("Tienes 40 recipientes en la cocina", "y ninguna tapa que les sirva.", s10l,
  "El gran misterio de la cocina. 🥡 ¿Dónde crees que están las tapas?", "#CosasDeCasa #Reflexiones"),
 (f"Toda casa tiene “la{NB}silla” de la ropa.", "Y la pobre ya está pidiendo vacaciones.", s11l,
  "No está sucia ni limpia: está en la silla. 🪑 ¿Cuántas prendas tiene la tuya?", "#LaSilla #Reflexiones"),
 ("Buscar el celular", "con la linterna del celular.", s12l,
  "Nos ha pasado y no lo vamos a negar. 🔦 ¿Dónde fue lo más raro que lo encontraste?", "#Despiste #Reflexiones"),
 ("Las medias entran a la lavadora en pareja", "y salen solteras.", s13l,
  "La lavadora sabe algo que no nos cuenta. 🧦 ¿Cuántas medias sin pareja tienes?", "#MediasPerdidas #Reflexiones"),
 ("“Me como solo una galleta.”", "Dijiste, justo antes de terminar el paquete.", s14l,
  "El paquete tampoco ayudaba. 🍪 ¿Con qué comida te pasa siempre?", "#Antojos #Reflexiones"),
]
T = [
 ("“¿Me escuchan?”", "El saludo oficial de toda videollamada.", s9t,
  "Y alguien siempre está en silencio. 🎧 ¿Cuál es la frase que nunca falta en tus reuniones?", "#VidaDeOficina #Videollamada"),
 (f"El viernes a las 5{NB}p.{NB}m.", "es la hora favorita de las “cositas rápidas”.", s10t,
  "Ese minutico dura hasta las 7. ⏱️ ¿Te ha pasado?", "#VidaDeOficina #Viernes"),
 ("Lavar la loza apenas la ensucias", "es un superpoder que casi nadie ha desbloqueado.", s11t,
  "Hay héroes sin capa y con esponja. 🧽 ¿Tú lavas de una o «la dejas remojando»?", "#Rutina #LaLoza"),
 ("Tu lista de pendientes no se acaba.", "Se reencarna.", s12t,
  "Tachas dos y aparecen cinco. 📝 ¿Qué llevas más tiempo sin tachar?", "#Rutina #Pendientes"),
 ("Guardaste el archivo como “final”.", "Y ya vas en “final_ahora_sí_7”.", s13t,
  "La versión final es un mito. 💾 ¿Cuál es el nombre más largo que le has puesto a un archivo?", "#VidaDeOficina #ArchivoFinal"),
 ("Llegar a casa y quitarse los zapatos", "debería contar como terapia.", s14t,
  "El mejor momento de la jornada. 👟 ¿Qué es lo primero que haces al llegar?", "#Rutina #LlegarACasa"),
]
N = [
 ("Por fin ganaste esa discusión.", "Lástima que fue tres días después y en la ducha.", s9n,
  "Qué argumentos tan buenos y tan tarde. 🚿 ¿Qué respuesta se te ocurrió demasiado tarde?", "#Reflexiones #Discusiones"),
 ("Guardas una bolsa llena de bolsas", "por si algún día la vida se pone difícil.", s10n,
  "Patrimonio de toda casa. 🛍️ ¿Dónde guardas la tuya?", "#Reflexiones #BolsaDeBolsas"),
 ("De niño peleabas para no dormir la siesta.", "Hoy pagarías por una.", s11n,
  "No sabíamos lo que teníamos. 😴 ¿Qué otra cosa de la niñez extrañas?", "#Reflexiones #Siesta"),
 ("No puedes controlar todo.", "A veces ni siquiera encuentras el control.", s12n,
  "Se lo tragó el sofá, como siempre. 📺 ¿Qué estás intentando controlar de más?", "#Reflexiones #Soltar"),
 ("Preocuparse es como usar una mecedora:", "te mueves un montón y no llegas a ningún lado.", s13n,
  "Mucho vaivén y cero kilómetros. 🪑 ¿Qué preocupación vas a soltar esta noche?", "#Reflexiones #Preocupaciones"),
 ("Nadie está pensando tanto en tu error.", "Todos están ocupados repasando los suyos.", s14n,
  "Descansa, que nadie lo anotó. 🌙 ¿Qué oso sigues repasando?", "#Reflexiones #Osos"),
]

PAL = {"0700": ("#F6F1E9", "#1E1E1E", "#D9552B"), "1230": ("#FBE9E4", "#2A1E1B", "#C8402A"),
       "1830": ("#E8EFE6", "#22302A", "#3E7C59"), "2130": ("#1F2A44", "#F6F1E9", "#F2B84B")}
W = 1080; m = 84

def wrap(dr, t, f, mw):
    """Parte el texto en el mínimo de líneas, equilibrándolas (evita palabras sueltas)."""
    ws = t.split(" ")
    def greedy(width):
        ls, cur = [], ""
        for w in ws:
            tt = (cur+" "+w).strip()
            if dr.textlength(tt, font=f) <= width or not cur: cur = tt
            else: ls.append(cur); cur = w
        return ls+[cur]
    n = len(greedy(mw)); width = mw
    while width > 100 and len(greedy(width-10)) == n: width -= 10
    return greedy(width)

items = []
for hora, lista in (("0700", M), ("1230", L), ("1830", T), ("2130", N)):
    for dia, (a, b, escena, texto, temas) in enumerate(lista, 9):
        bg, fg, ac = PAL[hora]
        im = Image.new("RGB", (W, W), bg); dr = ImageDraw.Draw(im)
        dr.rectangle([m, m-20, m+90, m-10], fill=ac)
        fa = ImageFont.truetype(SERIF, 56); fb = ImageFont.truetype(SANS, 36)
        y = m+20
        for l in wrap(dr, a, fa, W-2*m): dr.text((m, y), l, font=fa, fill=fg); y += 70
        y += 22
        for l in wrap(dr, b, fb, W-2*m): dr.text((m, y), l, font=fb, fill=ac); y += 50
        c = C(W, 420, fg, ac, bg); escena(c)
        layer = c.get(); layer = layer.crop(layer.getchannel("A").getbbox())
        top = y+30; avail = (W-m-60)-top
        sc = min(920/layer.width, avail/layer.height, 1.7)
        layer = layer.resize((int(layer.width*sc), int(layer.height*sc)), Image.LANCZOS)
        im.paste(layer, ((W-layer.width)//2, top+(avail-layer.height)//2), layer)
        dr.text((m, W-m-8), NAME, font=ImageFont.truetype(SANSB, 26), fill=fg)
        archivo = f"img/dia{dia}_{hora}.png"
        im.save(os.path.join(RAIZ, archivo))
        tags = "#LoPenséEnLaDucha " + temas + " #HumorColombiano"
        alt = f"Imagen con el texto: {a} {b}".replace(NB, " ")
        items.append({"dia": dia, "hora": hora, "archivo": archivo, "texto": texto+"\n\n"+tags, "alt": alt, "programada": None})

ruta = os.path.join(RAIZ, "queue.json")
q = json.load(open(ruta, encoding="utf-8"))
ya = {i["archivo"] for i in q["items"]}
q["items"] += [i for i in sorted(items, key=lambda i: (i["dia"], i["hora"])) if i["archivo"] not in ya]
with open(ruta, "w", encoding="utf-8") as fh:
    json.dump(q, fh, ensure_ascii=False, indent=2); fh.write("\n")
print("ok", len(items), len(q["items"]))
