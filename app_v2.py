
from flask import Flask
import json

app = Flask(__name__)

with open("FILIA_MG_WEB/tablas_bingo.json","r") as f:
    TABLAS = json.load(f)

with open("FILIA_MG_WEB/figuras_bingo.json","r") as f:
    FIGURAS = json.load(f)

ULTIMA_BOLA = "NINGUNA"

@app.route("/")
def inicio():

    return f"""
    <html>

    <head>
        <title>FILIA M&G</title>
    </head>

    <body>

        <h1>🎱 FILIA M&G</h1>

        <h2>Panel Principal</h2>

        <hr>

        <p><b>Tablas:</b> {len(TABLAS)}</p>

        <p><b>Figuras:</b> {len(FIGURAS)}</p>

        <p><b>Última bola:</b> {ULTIMA_BOLA}</p>

        <hr>

        <button>Cantador</button>

        <br><br>

        <button>Verificador</button>

        <br><br>

        <button>Modalidades</button>

    </body>

    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
