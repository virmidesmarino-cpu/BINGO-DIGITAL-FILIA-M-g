
import json

ARCHIVO = "estado_juego.json"

def cargar_estado():
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_estado(estado):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=4)

def reiniciar_partida():

    estado = cargar_estado()

    estado["ultima_bola"] = None
    estado["bolas_cantadas"] = []

    guardar_estado(estado)

    return estado


def numero_a_bingo(numero):

    if numero <= 15:
        return f"B{numero}"

    elif numero <= 30:
        return f"I{numero}"

    elif numero <= 45:
        return f"N{numero}"

    elif numero <= 60:
        return f"G{numero}"

    return f"O{numero}"

def obtener_historial():

    estado = cargar_estado()

    return [
        numero_a_bingo(n)
        for n in estado["bolas_cantadas"]
    ]


def cambiar_figura(nombre):

    estado = cargar_estado()

    estado["figura_activa"] = nombre

    guardar_estado(estado)

    return estado
