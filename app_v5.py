
from flask import Flask, render_template

app = Flask(__name__,
            template_folder="templates",
            static_folder="static")

@app.route("/")
def inicio():
    return render_template("inicio.html")

@app.route("/cantador")
def cantador():
    return render_template("cantador.html")

@app.route("/historial")
def historial():
    return render_template("historial.html")

@app.route("/modalidades")
def modalidades():
    return render_template("modalidades.html")

@app.route("/verificador")
def verificador():
    return render_template("verificador.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
