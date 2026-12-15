"""Lote 4: días 15 a 20. Reutiliza los ayudantes y el armado de lote3.py."""
import os
AQUI = os.path.dirname(os.path.abspath(__file__))
s3 = open(os.path.join(AQUI, "lote3.py"), encoding="utf-8").read()
exec(s3.split("def s9m")[0])
exec("def moon" + s3.split("def moon")[1].split("def s9n")[0])

SKIN = "#BFB6A8"; SKY = "#2E7DD1"
def q(c, x, y, s=60, col=None): label(c, x, y, "?", s, col or c.ac)

def m15(c):  # llevarse bien con el día
    sun(c, 560, 150, 75); c.arc(525, 140, 595, 190, 20, 160, INK, 6); c.circ(535, 130, 8, fill=INK); c.circ(585, 130, 8, fill=INK)
    c.blob(260, 230, 100, "happy"); c.line([345, 215, 455, 175], INK, 10); label(c, 420, 375, "empate amistoso", 30)
def m16(c):  # el sol se demora
    c.d.pieslice(c.p([130, 190, 290, 350]), 180, 360, fill=YEL, outline=INK, width=8)
    for x0, y0, x1, y1 in ((210, 175, 210, 145), (135, 205, 112, 182), (285, 205, 308, 182), (115, 250, 82, 243), (305, 250, 338, 243)): c.line([x0, y0, x1, y1], YEL, 7)
    c.line([40, 270, 400, 270], c.fg, 6)
    c.blob(620, 240, 95, "calm"); box(c, 705, 250, 775, 320, RED, 12); c.arc(755, 262, 805, 308, -90, 90, INK, 6)
    for x in (722, 748): c.arc(x, 195, x+22, 245, 90, 270, c.fg, 4)
    label(c, 620, 365, "arrancando despacio", 26)
def m17(c):  # solo lo primero
    box(c, 130, 20, 470, 345, "white", 14)
    for i in range(5):
        y = 65 + i*57
        box(c, 160, y-17, 194, y+17, "white", 6); c.line([218, y, 430 - (i % 2)*50, y], INK if i == 0 else GRAY, 8)
    c.line([163, 65, 176, 80, 202, 46], GRN, 8); c.blob(640, 240, 90, "happy"); label(c, 640, 100, "1 de 5: ¡bien!", 32)
def m18(c):  # día sin estrenar
    box(c, 250, 80, 510, 340, "white", 18); box(c, 250, 80, 510, 145, RED, 18); label(c, 380, 112, "HOY", 34, "white")
    label(c, 380, 240, "nuevo", 56, INK)
    for x in (300, 460): c.line([x, 60, x, 100], INK, 10)
    for a, b in (((270, 300), (330, 160)), ((300, 320), (345, 215))): c.line([*a, *b], "#8FC7E4", 5)
    c.blob(680, 250, 80, "wide"); say(c, 540, 60, 800, 130, (640, 160), "¡Con plástico!", 26)
def m19(c):  # pedir ayuda
    box(c, 90, 250, 420, 280, WOOD, 6); c.line([120, 280, 120, 345], INK, 10); c.line([390, 280, 405, 325], INK, 10)
    c.blob(520, 260, 75, "sweat"); c.blob(720, 260, 75, "happy", col=SKIN); say(c, 360, 70, 660, 140, (520, 180), "¿Me ayudas?", 32)
    box(c, 140, 100, 300, 220, "white", 8); label(c, 220, 130, "PASO 1", 26, INK)
    c.line([170, 180, 270, 180], INK, 6); c.line([190, 180, 190, 205], INK, 6); c.line([250, 180, 250, 205], INK, 6)
def m20(c):  # celebrar lo pequeño
    box(c, 290, 210, 550, 320, "#F7C9D4", 16); box(c, 290, 210, 550, 245, "white", 14)
    c.line([420, 210, 420, 150], SKY, 14); c.poly([405, 145, 420, 110, 435, 145], YEL)
    c.blob(150, 260, 75, "happy"); c.blob(690, 260, 75, "happy", col=SKIN)
    for i, (x, y) in enumerate(((80, 80), (210, 130), (300, 60), (560, 70), (640, 130), (760, 80), (500, 130))):
        c.rect(x, y, x+16, y+26, fill=(RED, GRN, YEL, SKY)[i % 4], r=4)

def l15(c):  # a qué entré a la cocina
    box(c, 80, 40, 260, 340, "#E9EEF2", 20); c.line([80, 150, 260, 150], INK, 4); c.line([235, 70, 235, 125], INK, 8)
    box(c, 560, 240, 800, 345, GRAY, 12); c.ell(590, 215, 700, 250, fill="#7B848E", outline=INK, w=4)
    c.blob(410, 240, 100, "wide"); q(c, 320, 90, 70); q(c, 420, 60, 100); q(c, 520, 95, 70)
def l16(c):  # sombrilla
    def nube(x, y):
        for dx, dy, r in ((0, 0, 38), (45, -18, 48), (95, 0, 38)): c.circ(x+dx, y+dy, r, fill=GRAY)
    sun(c, 180, 100, 45); c.blob(190, 270, 75, "smug"); c.line([270, 310, 300, 170], INK, 8); c.poly([285, 170, 315, 170, 300, 300], RED)
    c.line([420, 30, 420, 350], c.fg, 4); nube(560, 80)
    for x in (530, 580, 630, 680, 730):
        for y in (140, 180): c.line([x, y, x-10, y+22], SKY, 6)
    c.blob(630, 280, 75, "sweat"); label(c, 190, 375, "con sombrilla", 26); label(c, 630, 375, "sin sombrilla", 26)
def l17(c):  # saludo al de atrás
    c.blob(140, 260, 75, "happy", col=SKIN); c.blob(400, 260, 85, "sweat"); c.blob(690, 260, 75, "happy", col=GRN)
    say(c, 40, 80, 270, 150, (140, 180), "¡Holaaa!", 32)
    c.line([465, 230, 520, 150], INK, 10); c.circ(525, 140, 18, fill=YEL, outline=INK, w=4)
    say(c, 560, 80, 800, 150, (690, 180), "¡Quiubo!", 32); label(c, 400, 375, "tú, saludando solo", 26)
def l18(c):  # ver la hora
    box(c, 310, 20, 510, 350, INK, 30); box(c, 324, 45, 496, 320, "#33415C", 14)
    for i, col in enumerate((RED, YEL, GRN)): box(c, 340, 70+i*80, 480, 135+i*80, col, 10)
    c.blob(150, 240, 90, "tired"); c.circ(690, 170, 85, fill="white", outline=INK, w=6)
    c.line([690, 170, 690, 110], INK, 7); c.line([690, 170, 735, 190], INK, 9); q(c, 690, 310, 80)
def l19(c):  # salsa en la camisa
    c.poly([250, 90, 330, 55, 450, 55, 530, 90, 580, 190, 505, 215, 490, 180, 490, 350, 290, 350, 290, 180, 275, 215, 200, 190], "white")
    c.line([250, 90, 330, 55, 450, 55, 530, 90, 580, 190, 505, 215, 490, 180, 490, 350, 290, 350, 290, 180, 275, 215, 200, 190, 250, 90], INK, 5)
    c.line([330, 55, 390, 115, 450, 55], INK, 5)
    for x, y, r in ((385, 215, 34), (420, 245, 18), (355, 250, 13), (405, 185, 11)): c.circ(x, y, r, fill=RED)
    c.blob(700, 260, 85, "sweat"); say(c, 580, 60, 800, 130, (660, 170), "No, no, no", 28)
def l20(c):  # cajón de cables
    box(c, 120, 180, 560, 340, WOOD, 14); box(c, 140, 160, 540, 260, "#6B4526", 8)
    for i, col in enumerate((INK, "white", SKY, GRAY, RED)):
        x = 160 + i*50
        c.arc(x, 90+(i % 2)*25, x+140, 240, 0, 360, col, 8); c.rect(x+60, 75+(i % 2)*40, x+85, 105+(i % 2)*40, fill=col, outline=INK, w=3)
    box(c, 120, 240, 560, 340, WOOD, 14); box(c, 300, 275, 380, 298, GRAY, 8)
    c.blob(690, 240, 90, "tired"); label(c, 690, 90, "Este no es.", 30)

def t15(c):  # reunión que pudo ser correo
    c.ell(120, 220, 640, 340, fill=WOOD, outline=INK, w=5)
    for x, m, col in ((160, "sleep", SKIN), (300, "tired", GRN), (450, "sleep", YEL), (590, "tired", SKIN)): c.blob(x, 200, 58, m, col=col)
    box(c, 250, 20, 500, 110, "white", 8); label(c, 375, 65, "Hora 2 de 2", 30, INK)
    box(c, 680, 200, 810, 290, "white", 6); c.line([680, 200, 745, 250, 810, 200], INK, 4); label(c, 745, 320, "“ok”", 34)
def t16(c):  # reviso y te confirmo
    c.blob(220, 240, 110, "smug"); say(c, 270, 40, 620, 115, (300, 140), "Reviso y te confirmo", 28)
    box(c, 520, 160, 780, 340, "white", 14); box(c, 520, 160, 780, 205, RED, 14); label(c, 650, 182, "CONFIRMAR", 24, "white")
    label(c, 650, 270, "algún día", 34, INK)
def t17(c):  # actualizando
    box(c, 100, 40, 540, 290, INK, 18); box(c, 116, 56, 524, 274, "#24508C", 10)
    label(c, 320, 110, "Actualizando…", 32, "white"); box(c, 160, 165, 480, 200, "white", 10); box(c, 164, 169, 215, 196, GRN, 6)
    label(c, 320, 240, "3 % · no apague", 24, "white"); box(c, 60, 290, 580, 320, GRAY, 8)
    c.blob(700, 240, 90, "sweat"); label(c, 700, 90, "¡Ahora no!", 34)
def t18(c):  # qué hacemos de comida
    c.blob(150, 240, 90, "tired"); c.blob(690, 240, 90, "tired", col=SKIN)
    say(c, 40, 50, 380, 120, (150, 150), "¿Qué comemos?", 30); say(c, 460, 50, 800, 120, (690, 150), "No sé, ¿tú?", 30)
    c.ell(300, 240, 540, 330, fill="white", outline=INK, w=5); c.ell(340, 255, 500, 312, outline=GRAY, w=4); q(c, 420, 283, 50)
def t19(c):  # todo bien en automático
    c.blob(230, 250, 100, "happy"); c.blob(620, 250, 100, "wide", col=SKIN)
    say(c, 80, 50, 380, 125, (230, 150), "¡Todo bien!", 34); say(c, 490, 50, 780, 125, (620, 150), "Buenas…", 34)
def t20(c):  # pendiente al apagar
    box(c, 90, 90, 390, 270, INK, 16); box(c, 106, 106, 374, 254, "#10131C", 8); label(c, 240, 180, "Apagado", 30, "white")
    box(c, 200, 270, 280, 300, GRAY, 4); table(c, 50, 300, 440)
    c.blob(640, 250, 95, "wide"); say(c, 470, 50, 800, 125, (620, 150), "¡El informe!", 34)

def n15(c):  # vajilla bonita
    box(c, 80, 40, 420, 345, WOOD, 14); box(c, 100, 60, 400, 325, "#DCEEF6", 8); c.line([100, 195, 400, 195], INK, 6)
    for x in (165, 250, 335): c.circ(x, 135, 42, fill="white", outline=INK, w=4); c.circ(x, 135, 22, outline=YEL, w=5)
    for x in (150, 280): box(c, x, 250, x+70, 310, "white", 16); c.arc(x+55, 262, x+100, 298, -90, 90, INK, 5)
    c.blob(640, 250, 90, "calm"); say(c, 500, 60, 790, 130, (620, 160), "¿Y si hoy sí?", 30)
def n16(c):  # escribir y borrar
    box(c, 250, 10, 530, 350, INK, 30); box(c, 266, 34, 514, 326, "#EFE7DC", 14)
    box(c, 300, 60, 500, 115, "white", 14); label(c, 400, 87, "…", 34, INK)
    box(c, 282, 255, 498, 310, "white", 14); c.line([296, 282, 390, 282], GRAY, 8); c.line([400, 268, 400, 297], INK, 4)
    c.blob(120, 240, 90, "calm"); label(c, 670, 170, "Borrar", 40, c.ac)
def n17(c):  # sin tutorial
    box(c, 100, 30, 560, 300, "#33415C", 18); c.poly([290, 110, 290, 220, 390, 165], "white")
    c.line([130, 265, 530, 265], GRAY, 8); c.line([130, 265, 190, 265], RED, 8); c.circ(190, 265, 12, fill=RED)
    box(c, 390, 45, 540, 95, "white", 10); label(c, 465, 70, "Saltar", 26, INK); c.line([385, 100, 545, 40], RED, 8)
    c.blob(690, 240, 90, "sweat"); label(c, 690, 90, "¿Y ahora?", 34)
def n18(c):  # quita el sueño
    moon(c, 720, 70, 45); box(c, 120, 240, 620, 330, BLUE, 14); box(c, 130, 205, 300, 260, "white", 20)
    c.blob(215, 205, 65, "wide"); box(c, 300, 225, 610, 310, "#E8A87C", 16)
    box(c, 330, 40, 560, 140, "white", 30); label(c, 445, 90, "¿Y si…?", 34, INK)
    c.circ(310, 150, 14, fill="white", outline=INK, w=3); c.circ(290, 170, 8, fill="white", outline=INK, w=3)
def n19(c):  # extrañar épocas
    box(c, 90, 50, 390, 340, "white", 8); box(c, 110, 70, 370, 270, "#DCEEF6", 4); sun(c, 180, 130, 22)
    c.blob(260, 220, 45, "happy"); label(c, 240, 305, "aquel año", 28, INK)
    c.blob(640, 250, 100, "calm"); say(c, 470, 50, 800, 125, (600, 150), "Qué buena época", 28)
def n20(c):  # la olla
    box(c, 270, 180, 560, 330, "#B9C2CB", 26); box(c, 255, 165, 575, 200, GRAY, 12); box(c, 390, 135, 440, 168, INK, 10)
    c.arc(215, 210, 290, 270, 90, 270, INK, 12); c.arc(540, 210, 615, 270, -90, 90, INK, 12)
    c.blob(120, 260, 80, "happy"); c.blob(710, 260, 80, "wide", col=SKIN)
    say(c, 40, 50, 300, 120, (120, 170), "¡Mírala!", 34)
    for x, y in ((380, 70), (500, 100), (590, 60)):
        c.line([x-18, y, x+18, y], c.ac, 6); c.line([x, y-18, x, y+18], c.ac, 6)

M = [
 ("No tienes que ganarle al día.", "Con llevarte bien con él ya vas ganando.", m15, "Hoy no es pelea, es convivencia. 🤝 ¿Cómo quieres que te trate este día?", "#BuenosDias #Calma"),
 ("Hasta el sol se demora en calentar.", "Tú también puedes arrancar despacio.", m16, "Sin carreras antes del primer tinto. 🌅 ¿Eres de arranque rápido o lento?", "#BuenosDias #SinAfan"),
 ("Hoy no tienes que poder con todo.", "Con lo primero de la lista alcanza para empezar.", m17, "Una cosa a la vez y va saliendo. ✅ ¿Qué es lo primero en tu lista?", "#BuenosDias #UnaALaVez"),
 ("Ayer no salió como querías.", "Hoy llega nuevo, todavía con el plástico puesto.", m18, "Día sin estrenar. 📅 ¿Qué quieres que salga distinto hoy?", "#BuenosDias #NuevoComienzo"),
 ("Pedir ayuda no te quita puntos.", "Hasta el mueble más sencillo viene con instrucciones.", m19, "Nadie arma la vida solito. 🤗 ¿A quién le puedes pedir una mano hoy?", "#Reflexiones #PedirAyuda"),
 ("Celebra lo pequeño.", "Si esperas solo lo grande, vas a comer muy poca torta.", m20, "Cualquier logrito merece su pedazo. 🍰 ¿Qué vas a celebrar hoy?", "#BuenosDias #PequeñosLogros"),
]
L = [
 ("Entraste a la cocina muy decidido.", "¿A qué? Eso ya es otro misterio.", l15, "Toca devolverse para acordarse. 🤔 ¿Te pasa seguido?", "#Despiste #MalaMemoria"),
 ("El día que llevas sombrilla no llueve.", "El día que la dejas, el cielo se entera.", l16, "Eso ya es personal. ☔ ¿Tú cargas sombrilla o te arriesgas?", "#Clima #Sombrilla"),
 ("Devolviste el saludo con toda la emoción.", "Era para la persona de atrás.", l17, "Y la mano ya no sabía para dónde coger. 👋 ¿Cómo lo disimulaste?", "#Osos #Saludos"),
 ("Abriste el celular para ver la hora.", "Cuarenta minutos después, sigues sin saberla.", l18, "La hora era lo de menos. 📱 ¿En qué app te quedaste?", "#ElCelular #Despiste"),
 ("Serviste la salsa con muchísimo cuidado.", "La camisa blanca igual se enteró.", l19, "Las camisas blancas atraen la salsa. 🍅 ¿Cuál ha sido tu peor mancha?", "#Manchas #HoraDelAlmuerzo"),
 ("Tienes un cajón lleno de cables.", "Ninguno es el que necesitas.", l20, "Pero botar uno, jamás. 🔌 ¿Cuántos no sabes de qué son?", "#CosasDeCasa #Cables"),
]
T = [
 ("La reunión pudo ser un correo.", "Y el correo pudo ser un “ok”.", t15, "Dos horas que no vuelven. 🗓️ ¿Cuántas reuniones así tuviste esta semana?", "#VidaDeOficina #Reuniones"),
 ("“Reviso y te confirmo.”", "El arte de ganar tiempo con elegancia.", t16, "Y la confirmación, bien, gracias. 🕰️ ¿A quién le debes una?", "#VidaDeOficina #Pendientes"),
 ("El computador decide actualizarse", "justo cuando tienes afán.", t17, "Tiene un sexto sentido para el afán. 💻 ¿En qué momento te lo ha hecho?", "#VidaDeOficina #Actualizando"),
 ("“¿Qué hacemos de comida?”", "La junta diaria que nadie quiere dirigir.", t18, "Y la respuesta siempre es «no sé». 🍲 ¿Qué se come hoy en tu casa?", "#Rutina #LaComida"),
 ("Respondiste “todo bien” en automático.", "Y solo te habían dicho “buenas”.", t19, "El piloto automático a toda marcha. 🤖 ¿Qué respuesta se te ha salido sin pensar?", "#Rutina #Saludos"),
 ("Apagaste el computador y te levantaste.", "Ahí fue cuando te acordaste de ese pendiente.", t20, "La memoria siempre tan puntual. 💡 ¿Vuelves a prender o queda para mañana?", "#VidaDeOficina #Pendientes"),
]
N = [
 ("Guardas la vajilla bonita para una ocasión especial.", "Un martes cualquiera también cuenta.", n15, "Que no se quede de adorno. 🍽️ ¿Qué estás guardando para «después»?", "#Reflexiones #ElPresente"),
 ("Escribiste el mensaje, lo leíste y lo borraste.", "A veces esa es la mejor respuesta.", n16, "La paz también tiene botón de borrar. ✍️ ¿Cuántos mensajes te has ahorrado?", "#Reflexiones #Paciencia"),
 ("La vida no trae tutorial.", "Y el botón de saltar tampoco aparece.", n17, "Todos vamos aprendiendo en vivo. 🎮 ¿Qué te tocó aprender a la brava?", "#Reflexiones #Aprendiendo"),
 ("Eso que hoy te quita el sueño", "quizá en un año ni lo recuerdes.", n18, "Mañana se ve más pequeño. 🌙 ¿Qué te preocupaba hace un año?", "#Reflexiones #Perspectiva"),
 ("Extrañas épocas que en su momento", "solo querías que pasaran rápido.", n19, "Quizá esta también se extrañe. 📷 ¿A qué época volverías un ratico?", "#Reflexiones #Nostalgia"),
 ("Uno cambia sin darse cuenta.", "Hasta que un día te emociona estrenar una olla.", n20, "La adultez llegó sin avisar. 🍳 ¿Qué compra te emocionó más de lo normal?", "#Reflexiones #Adultez"),
]
exec("PAL =" + s3.split("PAL =")[1].replace("enumerate(lista, 9)", "enumerate(lista, 15)"))
