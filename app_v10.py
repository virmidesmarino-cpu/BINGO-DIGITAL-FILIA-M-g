
from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return '''
    <h1>🎱 FILIA M&G</h1>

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
    '''

@app.route("/verificar")
def verificar():

    tabla = request.args.get("tabla")
    carton = request.args.get("carton")

    return f'''
    <h1>Datos recibidos</h1>

    Tabla: {tabla}

    <br><br>

    Cartón: {carton}

    <br><br>

    <a href="/">Volver</a>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
