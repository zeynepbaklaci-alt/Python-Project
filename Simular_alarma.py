def simulador_alarma(tiempo_total):
    """
    Simula una alarma que se activa cada segundo, con una pausa cada 10 segundos.

    Args:
        tiempo_total (int): El número total de segundos para simular la alarma.

    Imprime:
        Mensajes que indican la activación de la alarma cada segundo, la pausa cada 10 segundos,
        y la desactivación de la alarma al final del tiempo total.
    """
    segundo_actual = 0
    while segundo_actual < tiempo_total:
        segundo_actual += 1

        # Simula una "pausa" cada 10 segundos
        if segundo_actual % 10 == 0:
            print(f"Omitiendo alarma en segundo {segundo_actual}")
            continue  # Omite la acción de la alarma para este segundo

        print(f"Alarma activada, segundo actual: {segundo_actual}")

        if segundo_actual == tiempo_total:
            print(f"Alarma desactivada a los {segundo_actual} segundos")
            break


# Llamar a la función con un tiempo total de simulación, por ejemplo, 21 segundos.
simulador_alarma(21)