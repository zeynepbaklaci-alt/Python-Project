def mover_ascensor(piso_actual, piso_deseado):
    """
    Mueve un ascensor simulado desde un piso actual hasta un piso deseado, imprimiendo
    el estado del movimiento (subiendo o bajando) en cada paso.

    Args:
        piso_actual (int): El piso donde el ascensor se encuentra al inicio.
        piso_deseado (int): El piso al que se desea mover el ascensor.
    """
    while piso_actual != piso_deseado:
        if piso_actual < piso_deseado:
            print(f"Subiendo al piso {piso_deseado}. Piso actual: {piso_actual}")
            piso_actual += 1
        elif piso_actual > piso_deseado:
            print(f"Bajando al piso {piso_deseado}. Piso actual: {piso_actual}")
            piso_actual -= 1
    print(f"Piso {piso_deseado} alcanzado")


# Llamada a la función
mover_ascensor(piso_actual=2, piso_deseado=6)