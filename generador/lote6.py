"""Lote 6: días 27 a 32. Reutiliza los ayudantes y el armado de lote3.py."""
import os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
s3 = open(os.path.join(AQUI, "lote3.py"), encoding="utf-8").read()
exec(s3.split("def s9m")[0])
exec("def moon" + s3.split("def moon")[1].split("def s9n")[0])

SKIN = "#BFB6A8"; SKY = "#2E7DD1"; CREAM = "#FFF1C9"; BROWN = "#C8843C"; LILA = "#8E5CC4"; GLASS = "#BFE3F2"

def heart(c, x, y, k=1.0):
    c.circ(x-12*k, y, 15*k, fill=RED); c.circ(x+12*k, y, 15*k, fill=RED); c.poly([x-26*k, y+5*k, x+26*k, y+5*k, x, y+38*k], RED)

def m27(c):  # primer escalón
    c.line([40, 345, 800, 345], c.fg, 5)
    for i in range(4): box(c, 90+i*150, 300-i*65, 240+i*150, 345, (CREAM, "#E8D9B0")[i % 2], 6)
    c.blob(165, 225, 58, "happy"); say(c, 60, 60, 330, 120, (165, 168), "Primer escalón", 26)
    c.line([620, 110, 620, 30], INK, 6); c.poly([620, 30, 700, 55, 620, 80], c.ac)
def l27(c):  # pizza
    cx, cy, r = 280, 230, 125
    c.d.pieslice(c.p([cx-r, cy-r, cx+r, cy+r]), 0, 225, fill="#F2C36B", outline=INK, width=8)
    for a in (45, 90, 135, 180): c.line([cx, cy, cx+r*math.cos(math.radians(a)), cy+r*math.sin(math.radians(a))], INK, 3)
    for x, y in ((250, 270), (330, 290), (200, 220), (260, 180), (210, 300), (340, 230)): c.circ(x, y, 17, fill=RED, outline=INK, w=3)
    c.blob(650, 250, 90, "smug"); say(c, 500, 50, 800, 120, (630, 165), "Solo uno…", 32)
def t27(c):  # contraseña
    box(c, 140, 160, 360, 340, "#E7B84C", 18); c.arc(185, 50, 315, 250, 180, 360, INK, 24)
    c.circ(250, 235, 22, fill=INK); c.rect(244, 240, 256, 295, fill=INK)
    label(c, 250, 18, "********", 34)
    c.blob(620, 250, 95, "sweat"); say(c, 450, 40, 800, 115, (600, 155), "¿Cuál era?", 32)
def n27(c):  # silencio
    moon(c, 650, 80, 48)
    for x, y in ((540, 60), (740, 140), (430, 120), (180, 70), (110, 180)): c.circ(x, y, 6, fill=c.ac)
    c.blob(360, 250, 100, "calm"); label(c, 360, 90, "shhh…", 34)

def m28(c):  # estirarse
    c.line([340, 250, 270, 110], c.ac, 24); c.line([500, 250, 570, 110], c.ac, 24)
    c.circ(268, 100, 20, fill=c.ac); c.circ(572, 100, 20, fill=c.ac)
    c.blob(420, 260, 100, "happy"); label(c, 420, 25, "¡Buenos días, espalda!", 30)
def l28(c):  # fila que se traba
    for i, col in enumerate((SKIN, GRN, SKY, "#E8A87C")): c.blob(90+i*100, 260, 42, "tired", col=col)
    box(c, 500, 170, 700, 335, "white", 10); label(c, 600, 210, "BANCO", 32, INK); label(c, 600, 275, "pausa", 26, GRAY)
    say(c, 440, 20, 800, 90, (580, 168), "Se cayó el sistema", 28)
def t28(c):  # un minutico
    c.circ(190, 200, 115, fill="white", outline=INK, w=7); c.line([190, 200, 190, 115], INK, 8); c.line([190, 200, 250, 235], INK, 10)
    for k in range(12):
        a = math.radians(k*30); c.line([190+95*math.cos(a), 200+95*math.sin(a), 190+105*math.cos(a), 200+105*math.sin(a)], INK, 4)
    label(c, 190, 350, "van 20 min", 28)
    c.blob(620, 250, 92, "smug"); say(c, 440, 45, 800, 120, (590, 160), "Un minutico…", 32)
def n28(c):  # capítulo
    box(c, 90, 150, 300, 330, "white", 8); box(c, 300, 150, 510, 330, "white", 8)
    for y in (200, 235, 270): c.line([115, y, 275, y], GRAY, 7); c.line([325, y, 485, y], GRAY, 7)
    c.line([300, 150, 300, 330], INK, 5); label(c, 300, 100, "Capítulo nuevo", 32)
    c.blob(680, 255, 88, "calm")

def m29(c):  # último día del calendario
    box(c, 110, 30, 430, 345, "white", 18); box(c, 110, 30, 430, 105, RED, 18); label(c, 270, 68, "DICIEMBRE", 34, "white")
    label(c, 270, 230, "31", 120, INK)
    c.blob(650, 250, 90, "calm"); say(c, 470, 45, 810, 120, (620, 160), "Gracias, año", 32)
def l29(c):  # doce uvas
    c.line([265, 60, 275, 100], "#6B4F2A", 10)
    for y, xs in ((130, (170, 230, 290, 350)), (185, (200, 260, 320)), (240, (230, 290)), (295, (260,))):
        for x in xs: c.circ(x, y, 32, fill=LILA, outline=INK, w=3)
    label(c, 440, 130, "×12", 40)
    c.blob(640, 255, 92, "wide"); say(c, 500, 30, 830, 100, (620, 160), "¡Rápido, rápido!", 30)
def t29(c):  # bandeja
    box(c, 90, 50, 450, 270, INK, 16); box(c, 108, 68, 432, 252, "white", 8)
    label(c, 270, 115, "Bandeja de entrada", 28, INK); c.circ(270, 190, 45, fill=RED); label(c, 270, 190, "47", 46, "white")
    c.poly([60, 345, 90, 275, 450, 275, 480, 345], "#8D96A0"); c.line([60, 345, 480, 345], INK, 5)
    c.blob(670, 255, 88, "tired"); say(c, 520, 40, 830, 115, (650, 165), "La última vez", 30)
def n29(c):  # 2027
    c.line([40, 345, 800, 345], c.fg, 5); c.line([330, 245, 330, 345], INK, 12)
    box(c, 140, 70, 520, 250, "white", 16); label(c, 330, 160, "2027", 96, INK)
    c.blob(680, 260, 88, "happy"); say(c, 540, 40, 830, 110, (670, 165), "Sigo siendo yo", 28)

def m30(c):  # vaso de agua
    c.poly([250, 70, 440, 70, 415, 335, 275, 335], GLASS); c.poly([258, 150, 432, 150, 415, 330, 275, 330], "#6EC1E4")
    c.line([250, 70, 275, 335, 415, 335, 440, 70], INK, 6)
    c.arc(300, 195, 330, 225, 200, 340, "white", 5)
    c.blob(650, 255, 90, "happy"); say(c, 470, 40, 830, 115, (620, 160), "Meta: un vaso", 30)
def l30(c):  # propósito madrugar
    for x in (130, 270): c.circ(x, 105, 30, fill=YEL, outline=INK, w=4)
    c.circ(200, 220, 100, fill="white", outline=INK, w=7); c.line([200, 220, 200, 150], INK, 7); c.line([200, 220, 255, 240], INK, 9)
    c.line([140, 315, 120, 345], INK, 8); c.line([260, 315, 280, 345], INK, 8)
    box(c, 420, 270, 810, 345, SKY, 12); box(c, 420, 235, 520, 285, "white", 14)
    c.blob(520, 255, 50, "sleep", col=c.ac); box(c, 500, 270, 810, 345, SKY, 12)
    label(c, 590, 190, "Zzz", 40)
def t30(c):  # sofá y lunes
    box(c, 90, 215, 480, 340, "#6F8FB8", 22); box(c, 120, 130, 450, 235, "#7FA0C8", 22)
    c.blob(285, 190, 62, "calm", col=c.ac); box(c, 90, 250, 480, 340, "#6F8FB8", 22)
    box(c, 580, 50, 790, 300, "white", 14); box(c, 580, 50, 790, 120, RED, 14); label(c, 685, 85, "LUNES", 32, "white"); label(c, 685, 210, "4", 100, INK)
def n30(c):  # mochila
    c.line([240, 105, 240, 70, 320, 70, 320, 105], INK, 10)
    box(c, 170, 100, 390, 340, "#C8843C", 36); box(c, 205, 235, 355, 320, "#E0A55E", 16); label(c, 280, 165, "2026", 40, INK)
    c.blob(640, 255, 90, "happy"); say(c, 460, 40, 810, 115, (620, 165), "Voy con todo", 32)

def m31(c):  # una cosa a la vez
    box(c, 90, 30, 440, 345, "white", 16)
    box(c, 120, 65, 160, 105, GRN, 6); c.line([128, 86, 140, 98, 154, 72], "white", 6); c.line([185, 85, 410, 85], INK, 10)
    for y in (150, 215, 280):
        box(c, 120, y-20, 160, y+20, "white", 6); c.line([185, y, 400-(y % 3)*20, y], "#CFCFCF", 10)
    c.blob(650, 255, 90, "calm"); say(c, 470, 40, 830, 115, (620, 160), "Una a la vez", 32)
def l31(c):  # olla sin lavar
    box(c, 100, 245, 480, 345, GRAY, 14)
    for x in (190, 390): c.ell(x-45, 245, x+45, 270, fill=INK)
    box(c, 140, 140, 440, 250, "#8D96A0", 22); c.rect(125, 120, 455, 150, fill="#B0B8C1", outline=INK, w=4, r=10); c.circ(290, 115, 14, fill=INK)
    c.line([100, 175, 70, 175], INK, 12); c.line([480, 175, 515, 175], INK, 12)
    for x in (230, 300, 360): c.arc(x, 20, x+26, 90, 90, 270, c.fg, 4)
    c.blob(660, 255, 90, "smug"); say(c, 520, 40, 830, 115, (650, 165), "La lavo mañana", 28)
def t31(c):  # escritorio ordenado
    c.line([40, 335, 800, 335], c.fg, 6)
    box(c, 90, 85, 360, 255, INK, 14); box(c, 106, 100, 344, 238, "white", 6); label(c, 225, 170, "En blanco", 30, GRAY)
    c.line([225, 255, 225, 335], INK, 14)
    box(c, 400, 255, 470, 335, "#6F8FB8", 8); box(c, 485, 280, 545, 335, "#E8A87C", 8)
    c.line([415, 255, 405, 215], RED, 8); c.line([440, 255, 445, 205], INK, 8)
    c.blob(680, 245, 88, "smug"); say(c, 520, 30, 830, 100, (660, 150), "¡Quedó divino!", 30)
def n31(c):  # quedarse en casa con lluvia
    c.poly([110, 170, 310, 40, 510, 170], c.ac); box(c, 140, 165, 480, 340, CREAM, 8)
    box(c, 235, 210, 385, 310, GLASS, 8); c.blob(310, 270, 40, "calm"); c.line([310, 210, 310, 310], INK, 4)
    box(c, 395, 260, 445, 340, BROWN, 8)
    for x, y in ((610, 90), (660, 140), (710, 100), (580, 180), (690, 210), (760, 160), (630, 260), (740, 280)):
        c.line([x, y, x-12, y+34], SKY, 6)
    c.arc(560, 30, 700, 90, 180, 360, GRAY, 12); c.arc(660, 20, 800, 80, 180, 360, GRAY, 12)

def m32(c):  # tinto
    c.ell(210, 305, 470, 345, fill="white", outline=INK, w=5)
    box(c, 250, 170, 430, 320, "white", 36); c.arc(400, 205, 490, 285, -90, 90, INK, 12)
    c.line([255, 215, 425, 215], "#6B4F2A", 24); label(c, 340, 255, "tinto", 30, INK)
    for x in (290, 340, 390): c.arc(x, 60, x+28, 140, 90, 270, c.fg, 5)
    c.blob(650, 255, 90, "calm"); say(c, 520, 40, 830, 110, (650, 165), "Sin afán", 32)
def l32(c):  # un capítulo más
    box(c, 90, 40, 480, 270, INK, 20); box(c, 110, 60, 460, 250, GLASS, 10); label(c, 285, 130, "¿Siguiente", 30, INK); label(c, 285, 175, "episodio?", 30, INK)
    c.line([210, 270, 190, 330], INK, 10); c.line([360, 270, 380, 330], INK, 10)
    c.blob(650, 255, 92, "tired"); say(c, 510, 40, 830, 110, (640, 165), "Uno más…", 32)
def t32(c):  # impresora
    box(c, 90, 170, 480, 320, "#8D96A0", 20); box(c, 140, 105, 430, 180, "white", 6); box(c, 150, 285, 420, 330, "white", 6)
    box(c, 372, 205, 466, 240, RED, 6); label(c, 419, 222, "ERROR", 20, "white")
    c.line([180, 140, 390, 140], GRAY, 7)
    c.blob(660, 255, 90, "sweat"); say(c, 500, 30, 830, 105, (640, 160), "Ahorita sí andaba", 28)
def n32(c):  # cariño bajito
    c.blob(250, 260, 90, "happy"); c.blob(540, 260, 90, "calm", col=SKIN)
    heart(c, 395, 130); say(c, 560, 40, 830, 105, (545, 165), "¿Cómo vas?", 28)

M = [
 ("Hoy empieza por un solo escalón.", "No hace falta ver toda la escalera.", m27, "Empieza por donde puedas. 🪜 ¿Cuál es tu primer escalón hoy?", "#BuenosDias #PasoAPaso"),
 ("Estírate antes de abrir el celular.", "Tu espalda también quiere buenos días.", m28, "Primero estirar, después contestar. 🙆 ¿Qué parte del cuerpo te pide descanso hoy?", "#BuenosDias #Estiramiento"),
 ("Hoy se cierra el año.", "Lo que no alcanzaste puede seguir en el siguiente.", m29, "Sin culpas, que el año ya hizo suficiente. 🗓️ ¿Qué le agradeces a este año?", "#FinDeAño #Gratitud"),
 ("Feliz año. Empieza con algo pequeño.", "Una meta del tamaño de un vaso de agua.", m30, "Y que se vea el fondo del vaso. 💧 ¿Cuál es tu primera meta del año?", "#FelizAño #MetaChiquita"),
 ("Hoy toca una cosa a la vez.", "Las demás esperan su turno.", m31, "Con la primera ya es bastante. ✅ ¿Cuál es esa primera cosa hoy?", "#BuenosDias #UnaCosaALaVez"),
 ("Tómate el tinto sin afán.", "Que no se enfríe por mirar la pantalla.", m32, "Caliente sabe mejor. ☕ ¿Cómo te gusta tu tinto?", "#BuenosDias #Tinto"),
]
L = [
 ("Dijiste: “solo un pedazo de pizza”.", "La pizza no firmó ese acuerdo.", l27, "Ese “solo uno” era decorativo. 🍕 ¿Cuántos pedazos son tu “uno”?", "#Pizza #Antojo"),
 ("Escogiste la fila perfecta.", "Y fue justo la que se trabó.", l28, "Siempre pasa lo mismo. 🏦 ¿En cuál fila te toca esperar más?", "#LaFila #Paciencia"),
 ("Doce uvas, doce deseos, doce segundos.", "Nadie entrenó para esto.", l29, "Atragantado, pero con ilusión. 🍇 ¿Cuál es tu primer deseo?", "#FinDeAño #DoceUvas"),
 ("Propósito número uno: madrugar.", "Duró hasta que sonó la primera alarma.", l30, "Al menos empezó con ganas. ⏰ ¿Cuál es tu propósito número uno?", "#AñoNuevo #Propósitos"),
 ("Dijiste que la olla la lavabas mañana.", "Ya tiene permiso de residente.", l31, "La olla ya es de la familia. 🍲 ¿Qué cosa de la cocina dejas para mañana?", "#CosasDeCasa #Cocina"),
 ("Dijiste: “un capítulo y a dormir”.", "Ya sabes cómo termina la temporada.", l32, "El siguiente episodio empezó solito. 📺 ¿Cuál serie te ha desvelado?", "#Series #Desvelo"),
]
T = [
 ("Cambiaste la clave para que fuera inolvidable.", "Y ya la olvidaste.", t27, "La seguridad es total, hasta para ti. 🔐 ¿Cuántas veces has restablecido una clave?", "#VidaDeOficina #Contraseñas"),
 ("Dijiste “un minutico” en la reunión.", "Ya van veinte y nadie se queja.", t28, "Los minuticos también cuentan. ⏱️ ¿Cuánto dura tu “ya voy”?", "#VidaDeOficina #YaVoy"),
 ("Revisaste el correo por última vez en el año.", "Y van cuarenta y siete últimas veces.", t29, "La bandeja nunca se despide. 📧 ¿Ya desconectaste del trabajo?", "#VidaDeOficina #FinDeAño"),
 ("El lunes ya viene en camino.", "Y el sofá todavía no te suelta.", t30, "Aún queda un ratico de descanso. 🛋️ ¿Qué haces para alargar el festivo?", "#Rutina #AñoNuevo"),
 ("Ordenaste el escritorio para trabajar mejor.", "Pasó una hora y el trabajo sigue en blanco.", t31, "Quedó divino, pero sin trabajo hecho. 🗂️ ¿Qué haces antes de empezar a trabajar?", "#VidaDeOficina #Escritorio"),
 ("La impresora funcionaba perfecto.", "Hasta que llegó la hora de imprimir.", t32, "Siempre elige el peor momento. 🖨️ ¿Qué aparato te falla justo cuando lo necesitas?", "#VidaDeOficina #Tecnología"),
]
N = [
 ("A veces callar es una forma de escucharte.", "El silencio también descansa.", n27, "No todo hay que llenarlo de ruido. 🌙 ¿Cuándo fue la última vez que estuviste en silencio?", "#Reflexiones #Silencio"),
 ("Los finales también son parte del cuento.", "Cerrar bien es empezar bien.", n28, "Cada capítulo cierra a su manera. 📖 ¿Qué capítulo estás por cerrar?", "#Reflexiones #CerrandoCiclos"),
 ("El año no se acaba. Solo cambia el número.", "Tú sigues siendo tú, con más cuentos.", n29, "Los cuentos ya vienen incluidos. ✨ ¿Cuál fue tu mejor cuento del año?", "#Reflexiones #FinDeAño"),
 ("Lo que aprendiste este año ya viene contigo.", "No hace falta empezar de cero para empezar de nuevo.", n30, "Lo mejor del equipaje no pesa. 🎒 ¿Qué aprendizaje te llevas?", "#Reflexiones #AñoNuevo"),
 ("A veces el mejor plan es quedarse en casa.", "Nadie te quita el mérito de descansar.", n31, "Llueva o no llueva, la casa abraza. 🏠 ¿Cuál es tu plan perfecto en casa?", "#Reflexiones #Descanso"),
 ("No todo lo importante hace ruido.", "El cariño casi siempre llega bajito.", n32, "Hay gestos que dicen más que mil palabras. 💛 ¿Quién te cuida sin decir nada?", "#Reflexiones #Cariño"),
]
exec("PAL =" + s3.split("PAL =")[1].replace("enumerate(lista, 9)", "enumerate(lista, 27)"))
