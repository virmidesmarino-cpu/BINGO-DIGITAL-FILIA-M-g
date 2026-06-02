
from flask import Flask, request
from gestor_partida import (
    cargar_estado,
    obtener_historial,
    cambiar_figura,
    reiniciar_partida
)
from motor_cantador import cantar_bola

app = Flask(__name__)

@app.route("/")
def inicio():

    estado = cargar_estado()
    historial = obtener_historial()

    historial_texto = " • ".join(historial)

    return f"""
    <h1>🎱 FILIA M&G</h1>

    <h3>Figura activa: {estado['figura_activa']}</h3>

    <h3>Última bola: {estado['ultima_bola']}</h3>

    <h3>Total cantadas: {len(estado['bolas_cantadas'])}</h3>

    <hr>

    <b>Historial:</b>

    <p>{historial_texto}</p>

    <hr>

    <a href="/cantar">
        <button>CANTAR BOLA</button>
    </a>

    <br><br>

    <a href="/reiniciar">
        <button>NUEVA PARTIDA</button>
    </a>

    <br><br>

    <form action="/cambiar_figura">

        Nueva modalidad:

        <input name="figura">

        <button type="submit">
            CAMBIAR
        </button>

    </form>

    <br>

    <a href="/verificador">
        <button>VERIFICADOR</button>
    </a>
    """

@app.route("/cantar")
def cantar():

    cantar_bola()

    return """
    <script>
        window.location.href="/";
    </script>
    """

@app.route("/reiniciar")
def reiniciar():

    reiniciar_partida()

    return """
    <script>
        window.location.href="/";
    </script>
    """

@app.route("/cambiar_figura")
def cambiar():

    figura = request.args.get("figura")

    if figura:
        cambiar_figura(figura.upper())

    return """
    <script>
        window.location.href="/";
    </script>
    """

@app.route("/verificador")
def verificador():

    return """
    <h2>Verificador</h2>

    <form action="/">

        Tabla:
        <input type="number">

        <br><br>

        Cartón:
        <input>

        <br><br>

        <button>
            Próximamente
        </button>

    </form>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
