
from flask import Flask
import json

app = Flask(__name__)

# =========================
# CARGAR FIGURAS
# =========================

with open('FILIA_MG_WEB/figuras_bingo.json','r') as f:
    FIGURAS = json.load(f)

# =========================
# MENU
# =========================

@app.route('/')
def inicio():

    return f'''
    <h1>🎱 FILIA M&G</h1>

    <p>Figuras cargadas: {len(FIGURAS)}</p>

    <a href="/modalidades">
        Ver Modalidades
    </a>
    '''

# =========================
# MODALIDADES
# =========================

@app.route('/modalidades')
def modalidades():

    html = "<h1>🎯 Figuras Disponibles</h1>"

    contador = 1

    for nombre in FIGURAS.keys():

        html += f"{contador:02d}. {nombre}<br>"

        contador += 1

    html += "<br><a href='/'>Volver</a>"

    return html

# =========================
# INICIAR
# =========================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
