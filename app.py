
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():

    return """
    <h1>🎱 FILIA M&G</h1>

    <h3>Sistema de Bingo</h3>

    <ul>
        <li>Cantador</li>
        <li>Verificador</li>
        <li>Modalidades</li>
    </ul>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
