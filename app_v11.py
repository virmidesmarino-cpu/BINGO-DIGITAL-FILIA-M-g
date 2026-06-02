
from flask import Flask, request
import json

from motor_verificador import verificar_patron

app = Flask(__name__)

# =========================
# CARGAR DATOS
# =========================

with open("tablas_bingo.json","r") as f:
    TABLAS = json.load(f)

with open("figuras_bingo.json","r") as f:
    FIGURAS = json.load(f)

with open("estado_juego.json","r") as f:
    ESTADO = json.load(f)

# =========================
# INICIO
# =========================

@app.route("/")
def inicio():

    return f"""
    <h1>🎱 FILIA M&G</h1>

    <h3>Figura activa:
    {ESTADO['figura_activa']}
    </h3>

    <form action="/verificar">

        Tabla:
        <input name="tabla" type="number">

        <br><br>

        Cartón:
        <input name="carton">

        <br><br>

        <button type="submit">
            VERIFICAR
        </button>

    </form>
    """

# =========================
# VERIFICAR
# =========================

@app.route("/verificar")
def verificar():

    tabla = int(request.args.get("tabla"))
    carton = request.args.get("carton").upper()

    ganador, faltantes = verificar_patron(
        tabla,
        carton,
        ESTADO["figura_activa"],
        TABLAS,
        FIGURAS,
        ESTADO["bolas_cantadas"]
    )

    if ganador:

        return """
        <h1>✅ GANADOR</h1>
        <a href="/">Volver</a>
        """

    return f"""
    <h1>❌ FALTAN {len(faltantes)}</h1>

    <p>{faltantes}</p>

    <a href="/">Volver</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
