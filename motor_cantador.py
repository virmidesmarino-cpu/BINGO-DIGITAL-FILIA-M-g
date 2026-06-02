
import random

from gestor_partida import (
    cargar_estado,
    guardar_estado
)

def cantar_bola():

    estado = cargar_estado()

    disponibles = []

    for n in range(1, 76):

        if n not in estado["bolas_cantadas"]:
            disponibles.append(n)

    if len(disponibles) == 0:
        return None

    bola = random.choice(disponibles)

    estado["ultima_bola"] = bola
    estado["bolas_cantadas"].append(bola)

    guardar_estado(estado)

    return bola
