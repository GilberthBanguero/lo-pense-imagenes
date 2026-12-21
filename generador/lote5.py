"""Lote 5: días 21 a 26. Reutiliza los ayudantes y el armado de lote3.py."""
import os
AQUI = os.path.dirname(os.path.abspath(__file__))
s3 = open(os.path.join(AQUI, "lote3.py"), encoding="utf-8").read()
exec(s3.split("def s9m")[0])
exec("def moon" + s3.split("def moon")[1].split("def s9n")[0])

SKIN = "#BFB6A8"; SKY = "#2E7DD1"; CREAM = "#FFF1C9"; BROWN = "#C8843C"
def gift(c, x0, y0, x1, y1, col=RED, rib=YEL):
    box(c, x0, y0, x1, y1, col, 10); m = (x0+x1)/2
    c.rect(m-12, y0+3, m+12, y1-3, fill=rib)
    c.ell(m-52, y0-34, m, y0+4, fill=rib, outline=INK, w=3); c.ell(m, y0-34, m+52, y0+4, fill=rib, outline=INK, w=3)
def plate(c, x0, y0, x1, y1): c.ell(x0, y0, x1, y1, fill="white", outline=INK, w=5)

def m21(c):  # tortuga
    c.line([40, 320, 800, 320], c.fg, 5)
    for x in (230, 390): c.ell(x, 275, x+55, 325, fill="#8CC084", outline=INK, w=4)
    c.d.pieslice(c.p([190, 140, 470, 420]), 180, 360, fill=GRN, outline=INK, width=10)
    for x, y in ((280, 200), (350, 175), (400, 220), (315, 240)): c.circ(x, y, 20, outline="#2F6F49", w=5)
    c.blob(510, 240, 60, "calm", col="#8CC084")
    c.line([700, 320, 700, 130], INK, 6); c.poly([700, 130, 785, 160, 700, 190], c.ac)
    label(c, 340, 90, "sin afán", 30)
def m22(c):  # regalo: un rato
    gift(c, 130, 150, 370, 340)
    c.circ(250, 245, 58, fill="white", outline=INK, w=5); c.line([250, 245, 250, 205], INK, 6); c.line([250, 245, 282, 260], INK, 6)
    c.blob(530, 260, 75, "happy"); c.blob(690, 260, 75, "happy", col=SKIN)
    say(c, 450, 60, 780, 130, (540, 180), "¿Un tintico?", 32)
def m23(c):  # recalentado, sin plan
    box(c, 90, 200, 450, 345, GRAY, 14)
    for x in (130, 190, 250): c.circ(x, 225, 12, fill=INK)
    box(c, 180, 120, 390, 200, "#8D96A0", 20); c.line([160, 135, 410, 135], INK, 12)
    for x in (230, 285, 340): c.arc(x, 45, x+30, 100, 90, 270, c.fg, 5)
    c.blob(640, 250, 95, "calm"); say(c, 500, 60, 790, 130, (620, 160), "¿Plan? Ninguno", 30)
def m24(c):  # dar las gracias
    box(c, 140, 20, 380, 350, INK, 30); box(c, 154, 44, 366, 324, "#EFE7DC", 14)
    box(c, 180, 110, 350, 175, "#CDEFC6", 16); label(c, 265, 142, "¡Gracias!", 32, INK)
    for x, y in ((230, 230), (290, 260)):
        c.circ(x-10, y, 13, fill=RED); c.circ(x+10, y, 13, fill=RED); c.poly([x-22, y+5, x+22, y+5, x, y+32], RED)
    c.blob(620, 240, 100, "happy"); label(c, 620, 80, "Enviado", 34)
def m25(c):  # ventana
    box(c, 120, 30, 500, 330, "#BFE3F2", 10); sun(c, 220, 120, 38)
    c.line([310, 30, 310, 330], INK, 8); c.line([120, 180, 500, 180], INK, 8)
    for x0, y0 in ((350, 90), (380, 140), (340, 240)): c.arc(x0, y0, x0+100, y0+40, 180, 360, "white", 8)
    c.blob(650, 240, 95, "calm"); say(c, 530, 60, 790, 130, (630, 160), "Aaaire…", 34)
def m26(c):  # por dónde no es
    c.line([40, 330, 800, 330], c.fg, 5); c.line([230, 330, 230, 60], WOOD, 16)
    box(c, 80, 70, 320, 130, "white", 8); label(c, 200, 100, "← por aquí no", 28, INK)
    box(c, 150, 160, 400, 220, "#FFE08A", 8); label(c, 275, 190, "por aquí sí →", 28, INK)
    c.blob(580, 260, 80, "happy"); say(c, 450, 80, 770, 150, (560, 180), "¡Ya aprendí!", 32)

def l21(c):  # supermercado
    c.line([120, 90, 175, 110, 230, 250, 520, 250, 570, 120, 195, 120], INK, 9)
    for x, y, col in ((230, 80, RED), (300, 60, GRN), (375, 90, YEL), (450, 70, SKY), (260, 150, "#8E5CC4"), (350, 160, RED), (440, 145, GRN)):
        box(c, x, y, x+75, y+85, col, 10)
    for x in (260, 490): c.circ(x, 300, 26, fill=INK)
    c.line([230, 250, 250, 280, 520, 280], INK, 7)
    c.blob(690, 260, 80, "sweat"); say(c, 580, 60, 800, 130, (660, 170), "¿Y la leche?", 28)
def l22(c):  # natilla
    plate(c, 180, 230, 560, 340)
    c.poly([250, 270, 280, 180, 460, 180, 490, 270], CREAM); c.line([250, 270, 280, 180, 460, 180, 490, 270, 250, 270], INK, 4)
    for x, y in ((310, 215), (370, 245), (420, 205), (390, 195)): c.circ(x, y, 6, fill=BROWN)
    c.blob(90, 240, 75, "smug"); c.blob(690, 240, 75, "smug", col=SKIN)
    c.line([150, 230, 260, 190], INK, 10); c.line([625, 230, 480, 190], INK, 10)
    say(c, 250, 40, 520, 110, (160, 160), "Es mía", 32)
def l23(c):  # repetir
    plate(c, 110, 220, 480, 340)
    for x, y, r, col in ((220, 250, 55, CREAM), (300, 225, 65, BROWN), (380, 255, 52, GRN), (290, 275, 48, YEL)):
        c.circ(x, y, r, fill=col, outline=INK, w=4)
    c.blob(640, 250, 95, "smug"); say(c, 470, 50, 800, 125, (610, 150), "Es almuerzo", 32)
    label(c, 295, 110, "plato n.° 2", 32)
def l24(c):  # regalo mal envuelto
    c.poly([150, 290, 170, 190, 250, 150, 330, 175, 420, 140, 480, 230, 460, 320, 290, 345], RED)
    c.line([150, 290, 170, 190, 250, 150, 330, 175, 420, 140, 480, 230, 460, 320, 290, 345, 150, 290], INK, 5)
    for a in ((200, 220, 270, 250), (330, 270, 420, 230), (240, 300, 310, 265)): c.line(list(a), "#F6E7C8", 16)
    c.ell(270, 95, 330, 160, fill=YEL, outline=INK, w=4); c.ell(330, 90, 395, 150, fill=YEL, outline=INK, w=4)
    c.blob(660, 260, 85, "sweat"); say(c, 510, 60, 800, 130, (630, 170), "Con amor", 32)
def l25(c):  # cinta pegante
    for x in (200, 420):
        c.circ(x, 250, 80, fill="#F2D86B", outline=INK, w=5); c.circ(x, 250, 36, fill=c.bg, outline=INK, w=5)
    label(c, 200, 130, "la vieja", 28); label(c, 420, 130, "la nueva", 28)
    c.blob(670, 240, 95, "tired"); say(c, 510, 50, 800, 125, (640, 150), "¡Ahí estabas!", 30)
def l26(c):  # inocentes
    c.blob(180, 250, 95, "smug"); c.blob(640, 250, 95, "wide", col=SKIN)
    say(c, 40, 50, 390, 125, (180, 150), "Hoy sí te pago", 32); say(c, 520, 50, 780, 125, (640, 150), "Ajá…", 34)
    box(c, 340, 250, 480, 320, "white", 8); label(c, 410, 285, "28 dic", 30, INK)

def t21(c):  # para el otro año
    box(c, 120, 60, 420, 340, "white", 18); box(c, 120, 60, 420, 130, RED, 18); label(c, 270, 95, "ENERO", 34, "white")
    for i in range(3):
        y = 175 + i*55
        box(c, 145, y-14, 173, y+14, "white", 5); c.line([195, y, 390, y], GRAY, 8)
    c.blob(640, 240, 100, "smug"); say(c, 480, 50, 790, 125, (610, 150), "En enero vemos", 30)
def t22(c):  # luces
    pts = [(60+i*48, 80 + (25 if i % 2 else 0)) for i in range(11)]
    c.line([v for p in pts for v in p], INK, 6)
    for i, (x, y) in enumerate(pts):
        c.ell(x-17, y+5, x+17, y+52, fill=((RED, YEL, GRN, SKY)[i % 4]) if i < 5 else "#7B848E", outline=INK, w=3)
    c.blob(330, 260, 85, "sweat"); say(c, 470, 190, 800, 260, (430, 300), "¿Y las otras?", 30)
def t23(c):  # último buñuelo
    plate(c, 100, 240, 440, 335); label(c, 270, 285, "(vacío)", 30, INK)
    c.blob(620, 240, 100, "wide")
    for x, y in ((585, 290), (615, 305), (650, 285), (680, 300), (635, 320)): c.circ(x, y, 7, fill="white", outline=INK, w=1.5)
    say(c, 470, 50, 780, 125, (600, 150), "¿Yo? Jamás", 32); label(c, 270, 150, "¿Quién fue?", 34)
def t24(c):  # casa impecable
    c.line([40, 330, 800, 330], c.fg, 5)
    box(c, 130, 180, 330, 325, "#6F8FB8", 20)
    for x, y, col in ((150, 120, RED), (240, 140, YEL), (370, 280, GRN), (440, 300, SKY), (400, 240, RED)):
        c.ell(x, y, x+70, y+38, fill=col, outline=INK, w=3)
    for x, y in ((360, 310), (480, 320), (520, 295), (110, 310)): c.circ(x, y, 7, fill=BROWN)
    c.blob(670, 250, 85, "tired"); say(c, 480, 50, 800, 125, (640, 160), "¡Bienvenidos!", 30)
def t25(c):  # domingo corto
    for x, t in ((180, "2:00 p. m."), (520, "LUNES")):
        c.circ(x, 170, 110, fill="white", outline=INK, w=7); label(c, x, 320, t, 30)
    c.line([180, 170, 180, 90], INK, 7); c.line([180, 170, 235, 135], INK, 9)
    c.line([520, 170, 520, 90], INK, 7); c.line([520, 170, 450, 200], INK, 9)
    c.blob(730, 250, 65, "wide")
def t26(c):  # cambio pequeñito
    box(c, 80, 30, 450, 320, INK, 16); box(c, 96, 46, 434, 304, "white", 8)
    for x0, y0, x1, y1, col in ((115, 65, 415, 110, SKY), (115, 125, 260, 285, YEL), (275, 125, 415, 200, GRN), (275, 215, 415, 285, RED)):
        box(c, x0, y0, x1, y1, col, 6)
    c.line([105, 55, 425, 295], RED, 10); c.line([425, 55, 105, 295], RED, 10)
    c.blob(640, 250, 95, "sweat"); say(c, 480, 50, 800, 125, (610, 150), "Todo de nuevo", 30)

def n21(c):  # gente que es casa
    c.poly([140, 150, 420, 20, 700, 150], c.ac); box(c, 180, 145, 660, 345, CREAM, 8)
    c.blob(330, 265, 75, "happy"); c.blob(510, 265, 75, "calm", col=SKIN)
    box(c, 395, 290, 450, 335, RED, 10); c.arc(435, 298, 475, 325, -90, 90, INK, 5)
def n22(c):  # cuentos de la mesa
    table(c, 60, 260, 780)
    for x, m, col in ((160, "happy", SKIN), (330, "happy", GRN), (690, "happy", SKIN)): c.blob(x, 200, 62, m, col=col)
    c.blob(510, 195, 70, "smug", col=c.ac)
    say(c, 250, 20, 640, 95, (500, 120), "Y ahí fue cuando…", 30)
def n23(c):  # lavar platos
    for i in range(6): c.ell(120, 290-i*32, 380, 335-i*32, fill="white", outline=INK, w=4)
    c.blob(620, 240, 100, "tired"); say(c, 440, 40, 800, 115, (590, 140), "¿Alguien lava?", 30)
    c.circ(400, 190, 14, outline=SKY, w=4); c.circ(430, 150, 9, outline=SKY, w=4)
def n24(c):  # fotos borrosas
    for x, y in ((90, 80), (330, 50)):
        box(c, x, y, x+220, y+250, "white", 8); box(c, x+15, y+15, x+205, y+190, "#DCEEF6", 4)
        for dx in (0, 14):
            c.circ(x+75+dx, y+110, 38, outline=SKIN, w=7); c.circ(x+140+dx, y+125, 38, outline=GRN, w=7)
    label(c, 200, 300, "movida", 28, INK); label(c, 440, 270, "feliz", 28, INK)
    c.blob(690, 260, 85, "happy")
def n25(c):  # el pendiente espera
    moon(c, 740, 60, 45)
    box(c, 90, 250, 420, 340, BLUE, 14); box(c, 100, 215, 230, 265, "white", 18); c.blob(165, 215, 60, "sleep")
    box(c, 210, 235, 410, 320, "#E8A87C", 16)
    box(c, 520, 150, 720, 330, "white", 10); label(c, 620, 190, "PENDIENTE", 28, INK)
    for y in (230, 260, 290): c.line([545, y, 695, y], GRAY, 7)
    label(c, 260, 100, "Mañana", 40)
def n26(c):  # aplauso
    c.blob(420, 230, 110, "happy")
    for x, col in ((150, SKIN), (690, GRN)): c.blob(x, 260, 75, "happy", col=col)
    for i, (x, y) in enumerate(((100, 90), (220, 50), (300, 110), (540, 100), (620, 40), (740, 100), (420, 40))):
        c.rect(x, y, x+16, y+28, fill=(RED, GRN, YEL, SKY)[i % 4], r=4)
    label(c, 420, 375, "¡Bravo, tú!", 34)

M = [
 ("Tu ritmo también cuenta.", "La tortuga llega. Y llega sin haberse estresado.", m21, "Cada quien a su paso. 🐢 ¿En qué vas despacio pero firme?", "#BuenosDias #ATuRitmo"),
 ("Hoy el mejor regalo puede ser un rato.", "Sin envoltura, sin fila y sin cuotas.", m22, "Un tinto y buena charla también se regalan. ☕ ¿A quién le vas a regalar tiempo hoy?", "#Reflexiones #Nochebuena"),
 ("Hoy se vale no tener plan.", "El recalentado ya resolvió lo más importante.", m23, "Feliz Navidad, sin afanes. 🎄 ¿Qué se está recalentando en tu casa?", "#BuenosDias #Recalentado"),
 ("No guardes las gracias para después.", "Un mensaje corto le puede alegrar el día a alguien.", m24, "Dos palabras y queda hecho. 💌 ¿A quién le quieres dar las gracias hoy?", "#BuenosDias #Gratitud"),
 ("Abre la ventana antes que las noticias.", "El aire fresco no trae notificaciones.", m25, "Primero respirar, después mirar el celular. 🌤️ ¿Qué es lo primero que haces al despertar?", "#BuenosDias #Calma"),
 ("Equivocarse también es avanzar.", "Por lo menos ya sabes por dónde no es.", m26, "Cada tropiezo deja su pista. 🧭 ¿Qué error te enseñó algo bueno?", "#Reflexiones #Aprendiendo"),
]
L = [
 ("Ibas al supermercado por una sola cosa.", "Saliste con once, y esa una se te quedó.", l21, "La lista era de adorno. 🛒 ¿Qué se te olvida siempre?", "#Mercado #Despiste"),
 ("La natilla se comparte en familia.", "La última porción ya es otra historia.", l22, "Ahí se acaban los buenos modales. 🍮 ¿En tu casa quién se queda con la última?", "#Natilla #Diciembre"),
 ("Prometiste no repetir en la cena.", "Pero el recalentado no cuenta: es otra comida.", l23, "Técnicamente cumpliste. 🍽️ ¿Cuántas veces repetiste?", "#Recalentado #Diciembre"),
 ("Envolviste el regalo con toda la paciencia.", "Quedó como tamal con moño.", l24, "Lo que vale es la intención. 🎁 ¿Tú envuelves o compras bolsa de regalo?", "#Regalos #Diciembre"),
 ("La cinta pegante sabe esconderse.", "Aparece justo después de que compras otra.", l25, "Con las tijeras hace equipo. ✂️ ¿Qué cosa se te esconde en la casa?", "#CosasDeCasa #Despiste"),
 ("Día de inocentes: desconfía de todo.", "Sobre todo del que dice que hoy sí te paga.", l26, "Hoy nadie se salva. 😄 ¿Cuál es la mejor inocentada que te han hecho?", "#DiaDeLosInocentes #Inocentada"),
]
T = [
 ("“Eso lo miramos el otro año.”", "La frase más productiva de diciembre.", t21, "Enero va a estar ocupadísimo. 📅 ¿Qué dejaste para el otro año?", "#VidaDeOficina #Diciembre"),
 ("Pusiste las luces de Navidad con orgullo.", "Y solo prendió la mitad.", t22, "La otra mitad está de vacaciones. 💡 ¿En tu casa quién desenreda las luces?", "#Navidad #LasLuces"),
 ("Nadie sabe quién se comió el último buñuelo.", "Pero tienes azúcar en la camisa.", t23, "Las pruebas no mienten. 🔍 ¿Cuántos buñuelos llevas hoy?", "#Buñuelos #Diciembre"),
 ("La casa quedó impecable para la visita.", "Duró así hasta que llegó la visita.", t24, "Fue bonito mientras duró. 🧹 ¿Limpias antes o después de que se van?", "#Rutina #LaVisita"),
 ("El domingo dura un ratico.", "Parpadeas a las dos y ya es lunes.", t25, "Ese reloj corre con trampa. ⏰ ¿Qué alcanzaste a hacer hoy?", "#Rutina #Domingo"),
 ("“Es un cambio pequeñito.”", "Y hubo que hacer todo otra vez.", t26, "El diminutivo es una trampa. 🖥️ ¿Cuál fue tu último «cambiecito»?", "#VidaDeOficina #Cambios"),
]
N = [
 ("Hay personas que se sienten como casa.", "Con ellas no hace falta ni arreglarse.", n21, "Ojalá tengas varias cerquita. 🏡 ¿Quién es esa persona para ti?", "#Reflexiones #Amistad"),
 ("Lo mejor de la cena no estaba en el plato.", "Eran los cuentos que todos ya se saben.", n22, "Y aun así nos reímos igual. ✨ ¿Cuál es el cuento que nunca falta en tu familia?", "#Reflexiones #Familia"),
 ("De niño el mejor regalo era un juguete.", "Hoy es que otra persona lave la loza.", n23, "Cómo cambian las ilusiones. 🧽 ¿Qué regalo te haría feliz ahora?", "#Reflexiones #Adultez"),
 ("Las fotos borrosas también valen.", "Casi siempre son de cuando nadie estaba posando.", n24, "Movidas pero felices. 📸 ¿Cuál es tu foto favorita que salió mal?", "#Reflexiones #Recuerdos"),
 ("Ese pendiente no se va a ir esta noche.", "Tú sí puedes irte a dormir.", n25, "Él espera muy tranquilo. 🌙 ¿Qué pendiente vas a dejar para mañana?", "#Reflexiones #Descanso"),
 ("Llegaste hasta aquí con todo y enredos.", "Eso también merece un aplauso.", n26, "No fue perfecto, pero fue. 👏 ¿Qué te aplaudes de este año?", "#Reflexiones #FinDeAño"),
]
exec("PAL =" + s3.split("PAL =")[1].replace("enumerate(lista, 9)", "enumerate(lista, 21)"))
