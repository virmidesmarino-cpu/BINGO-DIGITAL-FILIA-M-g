
from flask import Flask
import json

app = Flask(__name__)

# =========================
# CARGAR FIGURAS
# =========================

with open('FILIA_MG_WEB/figuras_bingo.json','r') as f:
    FIGURAS = json.load(f)

# =========================
# ESTADO DE LA PARTIDA
# =========================

FIGURA_ACTIVA = "4_ESQUINAS"

# =========================
# MENU PRINCIPAL
# =========================

@app.route('/')
def inicio():

    return f'''
    <h1>🎱 FILIA M&G</h1>

    <p><b>Figura activa:</b> {FIGURA_ACTIVA}</p>

    <p><b>Total figuras:</b> {len(FIGURAS)}</p>

    <hr>

    <a href="/modalidades">
        🎯 Cambiar modalidad
    </a>
    '''

# =========================
# MODALIDADES
# =========================

@app.route('/modalidades')
def modalidades():

    html = "<h1>🎯 Modalidades</h1>"

    contador = 1

    for nombre in FIGURAS.keys():

        html += f'''
        {contador:02d}. 
        <a href="/seleccionar/{nombre}">
        {nombre}
        </a>
        <br>
        '''

        contador += 1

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
        <h1>✅ Modalidad seleccionada</h1>

        <h2>{nombre}</h2>

        <a href="/">Volver al menú</a>
        '''

    return "Figura no encontrada"

# =========================
# INICIAR
# =========================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
