# Coleccion de arte con elementos duplicados
coleccion = [
    "Mona Lisa", "El Grito", "Mona Lisa", "La Noche Estrellada",
    "Las Meninas", "Guernica", "La Última Cena", "La Creación de Adán",
    "La Persistencia de la Memoria", "La Libertad guiando al pueblo",
    "El Beso", "Nacimiento de Venus", "El Jardín de las Delicias",
    "La Joven de la Perla", "El David",
    "Los Girasoles", "La Gran Ola de Kanagawa",
    "La Ronda Nocturna", "American Gothic",
    "Los Jugadores de Cartas", "La Noche Estrellada",
    "La Última Cena", "Guernica", "Las Meninas",
    "La Persistencia de la Memoria", "Mona Lisa"
]


def revisar_coleccion(coleccion):
    """Elimina los elementos duplicados de una colección.

    Args:
        coleccion (list): Una lista de elementos, potencialmente con duplicados.

    Returns:
        list: Una lista de los mismos elementos que la lista original, pero sin duplicados.

    """
    # Convirtiendo la lista en un set para eliminar duplicados
    coleccion_sin_duplicados = set(coleccion)

    # Convirtiendo el set de vuelta en una lista
    coleccion_revisada = list(coleccion_sin_duplicados)

    return coleccion_revisada


# Coleccion de arte con elementos duplicados
coleccion = [
    "Mona Lisa", "El Grito", "Mona Lisa", "La Noche Estrellada",
    "Las Meninas", "Guernica", "La Última Cena", "La Creación de Adán",
    "La Persistencia de la Memoria", "La Libertad guiando al pueblo",
    "El Beso", "Nacimiento de Venus", "El Jardín de las Delicias",
    "La Joven de la Perla", "El David",
    "Los Girasoles", "La Gran Ola de Kanagawa",
    "La Ronda Nocturna", "American Gothic",
    "Los Jugadores de Cartas", "La Noche Estrellada",
    "La Última Cena", "Guernica", "Las Meninas",
    "La Persistencia de la Memoria", "Mona Lisa"
]

# Imprimiendo la colección antes de la revisión
print("Colección antes de la revisión:\n", coleccion)

# Revisando la colección y almacenando el resultado
coleccion_revisada = revisar_coleccion(coleccion)

# Imprimiendo la colección después de la revisión
print("Colección después de la revisión:\n", coleccion_revisada)