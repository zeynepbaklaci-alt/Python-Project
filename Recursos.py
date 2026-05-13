# Variable global que representa los recursos del ecosistema
recursos_ecosistema = {"agua": 1000, "alimento": 800}


def animal_interactua(tipo, cantidad_alimento, cantidad_agua=None):
    global recursos_ecosistema
    """
    Permite la interacción de un animal con los recursos del ecosistema, consumiendo alimento y, opcionalmente, agua.

    Args:
        tipo (str): El tipo de animal, puede ser 'herbívoro' o 'carnívoro'.
        cantidad_alimento (int): La cantidad de alimento que el animal consume.
        cantidad_agua (int, optional): La cantidad de agua que el animal consume. Requerido si el animal es herbívoro.
    """
    if tipo == "herbívoro":
        if cantidad_agua > recursos_ecosistema["agua"] or cantidad_alimento > recursos_ecosistema["alimento"]:
            print("Recursos insuficientes en el ecosistema")
            return
        recursos_ecosistema["agua"] -= cantidad_agua
        recursos_ecosistema["alimento"] -= cantidad_alimento
        print(f"Un herbívoro ha consumido {cantidad_agua} de agua y {cantidad_alimento} de alimento.")
    elif tipo == "carnívoro":
        if cantidad_alimento > recursos_ecosistema["alimento"]:
            print("Recursos insuficientes en el ecosistema")
            return
        recursos_ecosistema["alimento"] -= cantidad_alimento
        print(f"Un carnívoro ha consumido {cantidad_alimento} de alimento.")
    print("Estado actual del ecosistema:", recursos_ecosistema)


def lluvia(cantidad):
    """
    Simula un evento de lluvia que añade agua al ecosistema.

    Args:
        cantidad (int): La cantidad de agua que se añade al ecosistema.
    """
    global recursos_ecosistema
    recursos_ecosistema["agua"] += cantidad
    print(f"¡Ha llovido! Se añadieron {cantidad} unidades de agua al ecosistema.")


# Simulación de un día en el ecosistema
print("Inicio del día en el ecosistema:", recursos_ecosistema)
animal_interactua("herbívoro", 100, 200)
animal_interactua("carnívoro", 50)
lluvia(200)
print("Fin del día en el ecosistema:", recursos_ecosistema)