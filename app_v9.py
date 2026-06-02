
from flask import Flask
import json
import random

app = Flask(__name__)

# =========================
# CARGAR FIGURAS
# =========================

with open('FILIA_MG_WEB/figuras_bingo.json','r') as f:
    FIGURAS = json.load(f)

# =========================
# ESTADO DE PARTIDA
# =========================

FIGURA_ACTIVA = "4_ESQUINAS"

BOLAS = []

for n in range(1,76):

    if n <= 15:
        letra = "B"
    elif n <= 30:
        letra = "I"
    elif n <= 45:
        letra = "N"
    elif n <= 60:
        letra = "G"
    else:
        letra = "O"

    BOLAS.append(f"{letra}-{n}")

random.shuffle(BOLAS)

ULTIMA_BOLA = "NINGUNA"
HISTORIAL = []

# =========================
# MENU PRINCIPAL
# =========================

@app.route('/')
def inicio():

    return f'''
    <h1>🎱 FILIA M&G</h1>

    <p><b>Figura activa:</b> {FIGURA_ACTIVA}</p>

    <p><b>Última bola:</b> {ULTIMA_BOLA}</p>

    <p><b>Cantadas:</b> {len(HISTORIAL)}</p>

    <p><b>Restantes:</b> {len(BOLAS)}</p>

    <hr>

    <a href="/cantar">🎱 CANTAR BOLA</a>

    <br><br>

    <a href="/historial">📋 HISTORIAL</a>

    <br><br>

    <a href="/modalidades">🎯 MODALIDADES</a>
    '''

# =========================
# CANTAR
# =========================

@app.route('/cantar')
def cantar():

    global ULTIMA_BOLA

    if len(BOLAS) > 0:

        ULTIMA_BOLA = BOLAS.pop(0)

        HISTORIAL.append(ULTIMA_BOLA)

    return f'''
    <h1>🎱 Última bola</h1>

    <h2>{ULTIMA_BOLA}</h2>

    <a href="/">Volver</a>
    '''

# =========================
# HISTORIAL
# =========================

@app.route('/historial')
def historial():

    html = "<h1>📋 Historial</h1>"

    for bola in HISTORIAL:
        html += bola + "<br>"

    html += "<br><a href='/'>Volver</a>"

    return html

# =========================
# MODALIDADES
# =========================

@app.route('/modalidades')
def modalidades():

    html = "<h1>🎯 Modalidades</h1>"

    for nombre in FIGURAS.keys():

        html += f'''
        <a href="/seleccionar/{nombre}">
            {nombre}
        </a><br>
        '''

    html += "<br><a href='/'>Volver</a>"

    return html

# =========================
# SELECCIONAR FIGURA
# =========================

@app.route('/seleccionar/<nombre>')
def seleccionar(nombre):

    global FIGURA_ACTIVA

    if nombre in FIGURAS:
        FIGURA_ACTIVA = nombre

    return f'''
    <h1>✅ Figura seleccionada</h1>

    <h2>{FIGURA_ACTIVA}</h2>

    <a href="/">Volver</a>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
