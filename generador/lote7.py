"""Lote 7: días 33 a 38. Reutiliza los ayudantes y el armado de lote3.py."""
import os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
s3 = open(os.path.join(AQUI, "lote3.py"), encoding="utf-8").read()
exec(s3.split("def s9m")[0])
exec("def moon" + s3.split("def moon")[1].split("def s9n")[0])

SKIN = "#BFB6A8"; SKY = "#2E7DD1"; CREAM = "#FFF1C9"; BROWN = "#C8843C"; LILA = "#8E5CC4"; GLASS = "#BFE3F2"

def heart(c, x, y, k=1.0):
    c.circ(x-12*k, y, 15*k, fill=RED); c.circ(x+12*k, y, 15*k, fill=RED); c.poly([x-26*k, y+5*k, x+26*k, y+5*k, x, y+38*k], RED)
def star(c, x, y, r, col=YEL):
    pts = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.45
        pts += [x+rr*math.cos(a), y+rr*math.sin(a)]
    c.poly(pts, col)
def shoe(c, x, y, col):
    c.poly([x+10, y+30, x+10, y, x+55, y, x+75, y+22, x+130, y+30], col)
    c.line([x+10, y+30, x+10, y, x+55, y, x+75, y+22, x+130, y+30], INK, 4)
    box(c, x, y+28, x+135, y+50, "white", 8)

def m33(c):  # caminar diez minutos
    c.line([40, 345, 800, 345], c.fg, 5)
    shoe(c, 90, 290, c.ac); shoe(c, 270, 290, c.ac)
    for x, y in ((470, 330), (520, 318), (570, 330)): c.ell(x, y, x+34, y+14, fill=GRAY)
    c.blob(670, 250, 90, "happy"); say(c, 480, 30, 830, 100, (650, 160), "Diez minutos", 30)
def l33(c):  # microondas con fila
    box(c, 70, 120, 400, 300, "#8D96A0", 18); box(c, 95, 145, 290, 275, INK, 10)
    c.ell(125, 225, 260, 262, fill="#F2D86B"); box(c, 310, 145, 378, 195, "white", 8); label(c, 344, 170, "12:30", 20, INK)
    for y in (220, 255): c.circ(344, y, 14, fill=RED if y > 230 else GRN, outline=INK, w=3)
    for i, col in enumerate((SKIN, GRN, SKY)): c.blob(500+i*110, 265, 42, "tired", col=col)
    say(c, 520, 30, 830, 95, (600, 160), "¿Quién sigue?", 28)
def t33(c):  # adjunto sin archivo
    box(c, 70, 40, 470, 310, "white", 14); box(c, 70, 40, 470, 95, c.ac, 14); label(c, 270, 68, "Nuevo correo", 28, "white")
    c.line([100, 140, 440, 140], GRAY, 8); c.line([100, 180, 380, 180], GRAY, 8)
    box(c, 100, 225, 330, 280, "#F3F3F3", 8); label(c, 215, 252, "Adjuntos: 0", 26, "#777777")
    c.blob(670, 250, 88, "sweat"); say(c, 500, 30, 830, 100, (650, 160), "¿Adjunté algo?", 28)
def n33(c):  # dormir, pendiente con ojos cerrados
    moon(c, 660, 80, 50)
    for x, y in ((520, 60), (760, 150), (330, 60)): star(c, x, y, 14, c.ac)
    box(c, 40, 140, 90, 320, "#5A7AA3", 12); box(c, 70, 215, 620, 320, "#6F8FB8", 18)
    box(c, 100, 175, 220, 225, "white", 18); c.blob(165, 190, 55, "sleep")
    box(c, 200, 205, 610, 320, "#E8A87C", 16); label(c, 330, 150, "Zzz", 48, c.ac)

def m34(c):  # arepa sentado
    box(c, 70, 270, 520, 295, WOOD, 6); c.line([120, 295, 120, 345], INK, 10); c.line([470, 295, 470, 345], INK, 10)
    c.ell(130, 235, 460, 280, fill="white", outline=INK, w=4)
    c.circ(295, 215, 75, fill="#F2C36B", outline=INK, w=5); c.line([250, 190, 340, 190], "#D99A3C", 5)
    box(c, 262, 150, 328, 178, "#FFE08A", 6)
    c.blob(670, 255, 90, "calm"); say(c, 540, 40, 830, 105, (660, 165), "Sentadito", 30)
def l34(c):  # botón del ascensor
    box(c, 70, 25, 250, 340, "#8D96A0", 18)
    for y, t in ((90, "3"), (175, "2"), (260, "1")):
        c.circ(160, y, 30, fill="#FFE08A" if t == "3" else "white", outline=INK, w=4); label(c, 160, y, t, 32, INK)
    for a in (0, 1, 2): c.arc(110-a*14, 40-a*14, 210+a*14, 140+a*14, 200, 340, YEL, 4)
    c.line([430, 235, 240, 100], c.ac, 20); c.blob(560, 270, 88, "smug"); say(c, 560, 30, 830, 95, (600, 175), "Otra vez", 30)
def t34(c):  # termo vacío
    box(c, 120, 80, 290, 340, "#8D96A0", 34); box(c, 120, 45, 290, 95, RED, 16); box(c, 170, 25, 240, 55, INK, 6)
    box(c, 150, 170, 260, 240, "white", 8); label(c, 205, 205, "TINTO", 24, INK)
    label(c, 205, 290, "vacío", 26, "white")
    c.blob(640, 255, 90, "smug"); say(c, 430, 40, 830, 110, (620, 160), "Yo no fui", 32)
def n34(c):  # gente amable cansada
    c.blob(230, 265, 88, "tired"); say(c, 60, 30, 400, 95, (230, 170), "Bien, gracias", 28)
    c.blob(650, 265, 88, "calm", col=SKIN); say(c, 470, 25, 830, 95, (640, 172), "¿Cómo estás de verdad?", 26)
    heart(c, 440, 250, 0.9)

def m35(c):  # cuaderno
    box(c, 70, 50, 260, 330, "white", 10); box(c, 260, 50, 450, 330, "white", 10); c.line([260, 50, 260, 330], INK, 5)
    label(c, 165, 90, "Ayer", 30, INK); box(c, 95, 125, 125, 155, GRN, 6); c.line([100, 140, 110, 150, 122, 128], "white", 5); c.line([140, 140, 235, 140], INK, 7)
    for y in (200, 245, 290): c.line([95, y, 235, y], GRAY, 6)
    for y in (100, 145, 190, 235, 280): c.line([285, y, 425, y], GRAY, 6)
    c.poly([500, 300, 520, 320, 560, 190, 545, 182], YEL); c.line([500, 300, 520, 320, 560, 190, 545, 182, 500, 300], INK, 4)
    c.blob(690, 265, 85, "happy"); say(c, 560, 25, 830, 90, (690, 175), "Una basta", 28)
def l35(c):  # aguacate pasado
    c.circ(215, 245, 98, fill="#2F5F3C"); c.circ(215, 140, 62, fill="#2F5F3C")
    c.circ(215, 248, 80, fill="#C9E08A"); c.circ(215, 142, 46, fill="#C9E08A"); c.circ(215, 255, 38, fill="#8B5A2B")
    c.blob(640, 255, 90, "sweat"); say(c, 440, 40, 830, 110, (610, 160), "¿Hoy sí está?", 30)
def t35(c):  # notas adhesivas
    cols = (YEL, "#F7C9D4", "#CDEFC6", GLASS)
    for j in range(2):
        for i in range(3):
            x, y = 70+i*135, 55+j*140
            box(c, x, y, x+115, y+115, cols[(i+j*3) % 4], 6); c.line([x+18, y+40, x+95, y+40], INK, 5); c.line([x+18, y+70, x+75, y+70], INK, 5)
    c.blob(650, 255, 90, "sweat"); say(c, 470, 30, 830, 105, (630, 165), "¿Cuál primero?", 30)
def n35(c):  # estrellas
    for x, y, r in ((130, 90, 36), (310, 50, 22), (590, 100, 42), (740, 55, 24), (745, 210, 30), (90, 225, 24)): star(c, x, y, r, c.ac)
    moon(c, 420, 110, 46); c.blob(410, 290, 64, "calm")

def m36(c):  # saludar
    c.blob(210, 265, 88, "happy"); c.line([270, 230, 320, 140], c.ac, 22)
    c.blob(610, 265, 88, "calm", col=SKIN); c.line([550, 230, 500, 140], SKIN, 22)
    say(c, 270, 20, 540, 85, (410, 130), "¡Hola!", 32); heart(c, 415, 270, 0.8)
def l36(c):  # audio largo
    box(c, 90, 20, 290, 345, INK, 30); box(c, 105, 50, 275, 320, "white", 14)
    box(c, 120, 120, 260, 185, "#CDEFC6", 14); c.poly([138, 138, 138, 168, 162, 153], INK)
    for i, h in enumerate((12, 24, 14, 30, 18, 26, 12)): c.line([178+i*10, 153-h, 178+i*10, 153+h], INK, 4)
    label(c, 190, 225, "4:12", 34, INK)
    c.blob(640, 255, 90, "tired"); say(c, 430, 30, 830, 105, (620, 165), "¿Cuatro minutos?", 28)
def t36(c):  # solicitar acceso
    box(c, 70, 25, 390, 340, "white", 12)
    for y in (60, 95): c.line([100, y, 360, y], GRAY, 8)
    c.arc(185, 120, 275, 210, 180, 360, INK, 14); box(c, 160, 165, 300, 240, "#E7B84C", 12); c.circ(230, 198, 10, fill=INK)
    box(c, 105, 268, 355, 318, SKY, 10); label(c, 230, 293, "Solicitar acceso", 26, "white")
    c.blob(650, 255, 88, "tired"); say(c, 470, 30, 830, 100, (640, 165), "Otra vez…", 30)
def n36(c):  # soltar globo
    c.blob(250, 270, 85, "happy"); c.line([300, 235, 345, 190], c.ac, 18)
    c.circ(560, 110, 62, fill=RED, outline=c.fg, w=4); c.poly([548, 168, 572, 168, 560, 188], RED)
    c.line([560, 188, 520, 225, 545, 260, 505, 300], c.fg, 4)
    say(c, 60, 30, 330, 95, (240, 190), "Ya la solté", 28)

def m37(c):  # respirar en la puerta
    box(c, 70, 30, 290, 345, BROWN, 10); box(c, 100, 60, 260, 330, "#E0A55E", 6); c.circ(250, 200, 10, fill=INK)
    c.blob(480, 265, 88, "calm")
    for x, y, r in ((610, 160, 28), (660, 135, 36), (725, 160, 28)): c.circ(x, y, r, fill="white", outline=INK, w=3)
    label(c, 670, 240, "1… 2… 3…", 34)
def l37(c):  # gato y vaso
    box(c, 60, 295, 620, 318, WOOD, 6); c.line([100, 318, 100, 345], INK, 10); c.line([580, 318, 580, 345], INK, 10)
    c.ell(100, 205, 250, 298, fill="#E8A87C", outline=INK, w=4); c.circ(300, 215, 48, fill="#E8A87C", outline=INK, w=4)
    c.poly([268, 182, 276, 135, 305, 172], "#E8A87C"); c.poly([315, 172, 345, 135, 340, 185], "#E8A87C")
    c.circ(286, 210, 6, fill=INK); c.circ(322, 210, 6, fill=INK); c.line([296, 232, 308, 232], INK, 3)
    c.line([335, 255, 470, 250], "#E8A87C", 22); c.circ(478, 250, 14, fill="#E8A87C")
    c.poly([495, 222, 545, 222, 535, 292, 505, 292], GLASS); c.line([495, 222, 505, 292, 535, 292, 545, 222], INK, 4)
    c.blob(730, 250, 78, "sweat"); say(c, 560, 30, 830, 95, (730, 170), "¡Ahí no!", 28)
def t37(c):  # calendario de reuniones
    box(c, 70, 25, 580, 340, "white", 14); box(c, 70, 25, 580, 80, RED, 14); label(c, 325, 53, "SEMANA", 28, "white")
    cols = (SKY, RED, YEL, GRN, LILA)
    for j in range(4):
        for i in range(5): box(c, 90+i*95, 100+j*58, 90+i*95+85, 100+j*58+48, cols[(i+j*2) % 5], 6)
    c.blob(710, 260, 80, "tired"); say(c, 620, 15, 830, 80, (710, 178), "¿Y trabajar?", 26)
def n37(c):  # paso atrás, impulso
    c.line([40, 345, 800, 345], c.fg, 5)
    c.blob(170, 262, 80, "calm"); c.blob(600, 262, 80, "happy")
    c.arc(200, 60, 560, 340, 200, 340, c.ac, 7); c.poly([548, 150, 575, 160, 556, 178], c.ac)
    label(c, 380, 30, "impulso", 34, c.ac)

def m38(c):  # canción
    for x, y in ((120, 230), (240, 190), (360, 230)):
        c.circ(x, y, 22, fill=c.fg); c.line([x+18, y, x+18, y-100], c.fg, 7)
    c.line([138, 130, 378, 130], c.fg, 12)
    c.blob(640, 255, 90, "happy"); c.arc(540, 160, 740, 340, 180, 360, INK, 10)
    for x in (548, 732): c.circ(x, 250, 18, fill=RED, outline=INK, w=3)
def l38(c):  # gafas en la cabeza
    c.blob(300, 240, 110, "sweat")
    c.circ(262, 128, 26, outline=INK, w=6); c.circ(338, 128, 26, outline=INK, w=6); c.line([288, 128, 312, 128], INK, 6)
    say(c, 470, 35, 830, 105, (390, 185), "¿Dónde están?", 30)
    c.line([620, 260, 400, 140], c.ac, 6); c.poly([380, 122, 420, 128, 398, 160], c.ac); label(c, 650, 270, "en la cabeza", 26)
def t38(c):  # wifi
    box(c, 70, 270, 240, 335, INK, 12); c.line([100, 270, 100, 215], INK, 8); c.line([210, 270, 210, 215], INK, 8)
    for r, col in ((45, c.fg), (85, c.fg), (125, GRAY)): c.arc(155-r, 255-r, 155+r, 255+r, 215, 325, col, 9)
    box(c, 560, 275, 780, 345, GRAY, 8); c.blob(670, 230, 60, "sweat")
    c.line([470, 90, 540, 160], RED, 10); c.line([540, 90, 470, 160], RED, 10); label(c, 505, 200, "sin señal", 26)
def n38(c):  # bicicleta
    c.circ(190, 265, 72, outline=c.fg, w=9); c.circ(420, 265, 72, outline=c.fg, w=9)
    c.line([190, 265, 260, 170, 300, 265, 190, 265], c.fg, 8); c.line([260, 170, 385, 175, 420, 265], c.fg, 8)
    c.line([235, 158, 285, 158], c.fg, 12); c.line([360, 158, 405, 160], c.fg, 9)
    c.circ(140, 320, 20, outline=c.fg, w=6); c.line([190, 265, 140, 320], c.fg, 5)
    c.blob(262, 105, 50, "sweat"); say(c, 520, 50, 830, 120, (430, 160), "¡No me sueltes!", 28)

M = [
 ("Salir a caminar diez minutos ya es un plan.", "No necesitas maratón. Necesitas zapatos.", m33, "Con pasitos también se llega. 👟 ¿Cuántos minutos caminas hoy?", "#BuenosDias #Caminata"),
 ("Desayuna sentado, aunque sea hoy.", "La arepa sabe mejor sin afán.", m34, "Con mantequilla sabe a domingo. ☀️ ¿Con qué acompañas tu arepa?", "#BuenosDias #Desayuno"),
 ("Anota una cosa buena de ayer.", "Una sola. El cuaderno no pide más.", m35, "Una línea basta para empezar. 📓 ¿Qué cosa buena pasó ayer?", "#BuenosDias #Gratitud"),
 ("Saluda a alguien de corazón.", "Un hola sincero le cambia el día a dos.", m36, "Cuesta poco y rinde mucho. 👋 ¿A quién le escribes hoy?", "#BuenosDias #Amabilidad"),
 ("Tres respiraciones antes de salir.", "El afán puede esperar en la puerta.", m37, "Uno, dos, tres y a la calle. 🚪 ¿Cómo arrancas tu mañana?", "#BuenosDias #Respira"),
 ("Pon una canción que te guste.", "El día cambia de ritmo.", m38, "Una canción y ya va otro ánimo. 🎶 ¿Cuál pones hoy para arrancar?", "#BuenosDias #Música"),
]
L = [
 ("El microondas tiene fila a las doce y media.", "Tu almuerzo espera su turno con cara de pobrecito.", l33, "Hasta el arroz hace fila. 🍚 ¿Cuánto esperas para calentar tu almuerzo?", "#HoraDelAlmuerzo #Oficina"),
 ("Presionaste el botón del ascensor otra vez.", "Como si así llegara más rápido.", l34, "Lo apretamos todos, admítelo. 🛗 ¿Cuántas veces lo aprietas tú?", "#Ascensor #Manías"),
 ("El aguacate estaba duro ayer.", "Hoy ya pasó de punto. El término medio no existe.", l35, "Ese punto dura cinco minutos. 🥑 ¿Cuál es tu truco para que madure?", "#Aguacate #CosasDeCasa"),
 ("Te mandaron un audio de cuatro minutos.", "Empezaba con: “Te resumo rapidito”.", l36, "Rapidito, pero con novela incluida. 🎙️ ¿Cuál fue el audio más largo que recibiste?", "#Audios #MensajeDeVoz"),
 ("El gato te mira fijo y empuja el vaso.", "Es un experimento. Tú eres el resultado.", l37, "El vaso nunca gana. 🐱 ¿Qué travesura hace tu mascota?", "#Gatos #Mascotas"),
 ("Buscaste las gafas por toda la casa.", "Las tenías en la cabeza.", l38, "Estaban más cerca que tu paciencia. 👓 ¿Qué cosa buscaste y la tenías encima?", "#CosasDeCasa #Distraídos"),
]
T = [
 ("Escribiste: “adjunto el archivo”.", "Y enviaste el correo sin archivo.", t33, "Nos pasa a todos, sin falta. 📎 ¿Cuántas veces has olvidado el adjunto?", "#VidaDeOficina #Correo"),
 ("El tinto de la oficina se acabó.", "Y quien lo terminó no sabe nada.", t34, "Nadie fue, pero el termo está vacío. ☕ ¿Quién hace el tinto en tu trabajo?", "#VidaDeOficina #Tinto"),
 ("Tu escritorio tiene diez notas adhesivas.", "Ninguna dice cuál va primero.", t35, "Todo es urgente, según el papelito. 📝 ¿Cuántas notas tienes pegadas?", "#VidaDeOficina #Pendientes"),
 ("Te mandaron el enlace del documento.", "Y ahora pide permiso para abrirse.", t36, "Lo compartieron, pero a medias. 🔒 ¿Cuánto tardaste en conseguir un acceso?", "#VidaDeOficina #Documentos"),
 ("Tu calendario está lleno de reuniones.", "El trabajo de verdad empieza a las seis.", t37, "Entre reunión y reunión, ni un respiro. 📅 ¿A qué hora trabajas de verdad?", "#VidaDeOficina #Reuniones"),
 ("El wifi llega a toda la casa.", "Menos a donde pusiste el computador.", t38, "La señal se esconde justo ahí. 📶 ¿Cuál es el rincón donde sí hay señal?", "#Teletrabajo #Wifi"),
]
N = [
 ("Dormir es el único pendiente que se cumple con los ojos cerrados.", "Y aun así lo dejamos para el final.", n33, "Hoy sí, a la cama a tiempo. 🌙 ¿A qué hora te acuestas hoy?", "#Reflexiones #Dormir"),
 ("La gente amable también se cansa.", "Pregúntale cómo está, y escucha la respuesta.", n34, "Un “¿cómo estás?” de verdad vale oro. 💬 ¿A quién se lo preguntas hoy?", "#Reflexiones #Empatía"),
 ("Las estrellas no compiten entre sí.", "Cada una brilla desde donde está.", n35, "Brillar sin comparar, qué descanso. ✨ ¿Desde dónde brillas tú?", "#Reflexiones #Calma"),
 ("Soltar no es rendirse.", "Es dejar de cargar lo que ya no sirve.", n36, "El globo sube más liviano. 🎈 ¿Qué vas a soltar esta noche?", "#Reflexiones #Soltar"),
 ("Un paso atrás también es tomar impulso.", "Hasta el que salta se devuelve primero.", n37, "Retroceder a veces es prepararse. 🤸 ¿Qué impulso estás tomando?", "#Reflexiones #Impulso"),
 ("Nadie aprendió a montar bicicleta sin caerse.", "Con todo lo demás pasa igual.", n38, "Las rodillas recuerdan más que el cerebro. 🚲 ¿Qué aprendiste a los golpes?", "#Reflexiones #Aprender"),
]
exec("PAL =" + s3.split("PAL =")[1].replace("enumerate(lista, 9)", "enumerate(lista, 33)"))
