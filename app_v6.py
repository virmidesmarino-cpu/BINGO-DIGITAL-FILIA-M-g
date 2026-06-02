
from flask import Flask
import json
import random

app = Flask(__name__)

with open('FILIA_MG_WEB/tablas_bingo.json','r') as f:
    TABLAS = json.load(f)

with open('FILIA_MG_WEB/figuras_bingo.json','r') as f:
    FIGURAS = json.load(f)

@app.route('/')
def inicio():
    return f'''
    <h1>🎱 FILIA M&G</h1>
    <p>Tablas: {len(TABLAS)}</p>
    <p>Figuras: {len(FIGURAS)}</p>

    <a href="/modalidades">Modalidades</a>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
