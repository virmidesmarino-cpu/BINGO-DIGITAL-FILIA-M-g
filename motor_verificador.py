
def verificar_patron(numero_tabla, letra, patron,
                     tablas, patrones, bolas_cantadas):

    letras = {
        "A": 0,
        "B": 1,
        "C": 2,
        "D": 3
    }

    patron = patron.upper()
    letra = letra.upper()

    if patron not in patrones:
        return False, ["Patrón no existe"]

    carton = tablas[numero_tabla - 1][letras[letra]]

    faltantes = []

    for fila, col in patrones[patron]:

        valor = carton[fila][col]

        if valor == "FREE":
            continue

        if valor not in bolas_cantadas:
            faltantes.append(valor)

    if len(faltantes) == 0:
        return True, []

    return False, sorted(faltantes)
