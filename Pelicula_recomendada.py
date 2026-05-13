def recomendar_pelicula(genero, edad):
    """
    Recomienda una película basada en el género preferido y la edad del usuario.

    Args:
        genero (str): El género de película preferido por el usuario. Los géneros válidos son "acción" y "comedia".
        edad (int): La edad del usuario.

    Returns:
        str: El nombre de una película recomendada basada en los criterios de selección.
    """
    if genero == "acción":
        if edad >= 13:
            return "Deadpool"
        else:
            return "Regreso al futuro"
    elif genero == "comedia":
        return "Aterriza como puedas"
    else:
        return "Explorar otros géneros"


# Pedir al usuario su género favorito y su edad
genero_favorito = "acción"
edad_usuario = 26

# Llamar a la función y obtener la recomendación
pelicula_recomendada = recomendar_pelicula(genero_favorito, edad_usuario)

# Imprimir la recomendación
print(
    f"Teniendo en cuenta tu edad ({edad_usuario}) y tu género favorito ({genero_favorito}), te recomiendo la siguiente película: {pelicula_recomendada}")