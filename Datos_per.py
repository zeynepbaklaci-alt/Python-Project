def gestionar_informacion(datos_personales):
    """
    Procesa y modifica una tupla de datos personales.

    Esta función toma una tupla de datos personales que incluye nombre, edad y ciudad,
    calcula el año de nacimiento basado en la edad (asumiendo el año actual como 2024),
    y devuelve dos tuplas: la original y una nueva con el año de nacimiento en lugar de la edad.

    Args:
        datos_personales (tuple): Una tupla que contiene (nombre, edad, ciudad).

    Returns:
        tuple: La tupla original de datos personales.
        tuple: Una nueva tupla con (nombre, año de nacimiento, ciudad).
    """
    # Desempaquetando la tupla en variables individuales
    nombre, edad, ciudad = datos_personales

    # Calculando el año de nacimiento
    nacimiento = 2025 - edad

    # Creando una nueva tupla con los nuevos valores
    datos_modificados = (nombre, nacimiento, ciudad)

    return datos_personales, datos_modificados


# Ejemplo de uso de la función
datos_personales = ("Ana", 30, "Madrid")

# Llamando a la función y almacenando las tuplas resultantes
tupla_original, tupla_modificada = gestionar_informacion(datos_personales)

# Imprimiendo las tuplas
print("Tupla original:", tupla_original)
print("Tupla modificada:", tupla_modificada)