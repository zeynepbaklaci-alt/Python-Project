def crear_codigo_secreto(mensaje):
    """
    Codifica un mensaje en bytes en un formato complicado de interpretar.

    Args:
        mensaje (bytes): El mensaje original en forma de cadena de bytes.

    Returns:
        str: El mensaje codificado en un formato combinado de hexadecimal y binario.
    """

    # Extraer bytes en posiciones pares y convertirlos a hexadecimal
    repr_hex = mensaje[::2]
    repr_hex = repr_hex.hex()

    # Extraer bytes en posiciones pares
    repr_bin = mensaje[::2]

    # Extraer el primer y último byte y convertirlos a binario
    repr_bin_primero = bin(repr_bin[0])
    repr_bin_ultimo = bin(repr_bin[-1])

    # Concatenar las representaciones y convertir a string
    resultado = str(repr_hex) + str(repr_bin) + repr_bin_primero + repr_bin_ultimo

    return resultado


# Ejemplo de uso
mensaje_original = b"Este es un mensaje secreto"
mensaje_codificado = crear_codigo_secreto(mensaje_original)
print("Mensaje original:", mensaje_original)
print("Mensaje codificado:", mensaje_codificado)