
from flask import Flask
import json
import random

app = Flask(__name__)

# =========================
# DATOS
# =========================

with open("FILIA_MG_WEB/tablas_bingo.json","r") as f:
    TABLAS = json.load(f)

with open("FILIA_MG_WEB/figuras_bingo.json","r") as f:
    FIGURAS = json.load(f)

# =========================
# BOLAS
# =========================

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
# INICIO
# =========================

@app.route("/")
def inicio():

    texto = f"""
    <h1>🎱 FILIA M&G</h1>

    <p>Tablas: {len(TABLAS)}</p>

    <p>Figuras: {len(FIGURAS)}</p>

    <p><b>Última bola:</b> {ULTIMA_BOLA}</p>

    <hr>

    <a href='/cantar'>🎱 Cantar Bola</a>

    <br><br>

    <a href='/historial'>📋 Historial</a>
    """

    return texto

# =========================
# CANTAR
# =========================

@app.route("/cantar")
def cantar():

    global ULTIMA_BOLA

    if len(BOLAS) > 0:

        ULTIMA_BOLA = BOLAS.pop(0)

        HISTORIAL.append(ULTIMA_BOLA)

    return f"""
    <h1>{ULTIMA_BOLA}</h1>

    <a href='/'>Volver</a>
    """

# =========================
# HISTORIAL
# =========================

@app.route("/historial")
def historial():

    texto = "<h1>Historial</h1>"

    for bola in HISTORIAL:
        texto += bola + "<br>"

    return texto

# =========================
# INICIAR
# =========================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
