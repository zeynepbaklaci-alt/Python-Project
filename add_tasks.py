def añadir_tarea(tarea):
    """Añade una nueva tarea a la lista de tareas almacenadas en un archivo de texto.

    Args:
        tarea (str): La tarea a añadir a la lista.

    Returns:
        list[str]: Una lista de todas las tareas, incluyendo la nueva tarea añadida.

    """
    archivo = open("tareas.txt", "r")
    tareas = archivo.read().splitlines()
    tareas += [tarea]
    return tareas


def gestionar_tareas(tareas):
    """Imprime la lista de tareas pendientes y muestra el número total de tareas.

    Args:
        tareas (list[str]): Una lista de tareas a gestionar.

    """
    num_tareas = 0
    print("Tareas pendientes de realizar:")
    for tarea_pendiente in tareas:
        num_tareas += 1
        print(f"{num_tareas}. {tarea_pendiente}")
    print(f"Hay {num_tareas} tareas pendientes de realizar.")


# Uso de las funciones
tareas = añadir_tarea("Pagar la factura de internet.")
gestionar_tareas(tareas)
