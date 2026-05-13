

def escribir_agenda(nombre_agenda, agenda_digital):
    """Escribe la agenda en un fichero en disco.

    Parametros posicionales
    nombre_agenda -- str que representa el nombre de la agenda en disco.
    agenda_digital -- dict que representa la agenda y los contactos.
    """
    agenda_fichero = open(nombre_agenda, "w")
    agenda_fichero.write(str(agenda_digital))
    agenda_fichero.close()

def leer_agenda(nombre_agenda):
        """Lee la agenda de un fichero en disco.

        Parametros posicionales:
        nombre_agenda -- str que representa el nombre de la agenda en disco.
        """
        agenda_digital_lectura = open("agenda_digital", "r")
        agenda_digital = agenda_digital_lectura.readlines()
        agenda_digital_lectura.close()
        return eval(agenda_digital[0])

def solicitar_contacto_agenda():
        nombre = input("Introduce el nombre completo del contacto: ")
        direccion = input("Introduce la direccion del contacto: ")
        email = input("Introduce el email del contacto: ")
        telefono = input("Introduce el telefono del contacto: ")
        # construimos un diccionario con los valores recibidos
        contacto = {
            "nombre": nombre,
            "direccion": direccion,
            "email": email,
            "telefono": telefono
        }
        return contacto

def crear_contacto(agenda_digital, nuevo_contacto):
        """Introduce un nuevo contacto en la agenda.

        Parametros posicionales:
        agenda_digital -- dict que representa la agenda digital.
        nuevo_contacto -- dict que representa un nuevo contacto.
        """
        agenda_digital[nuevo_contacto["nombre"]] = {
            "direccion": nuevo_contacto["direccion"],
            "email": nuevo_contacto["email"],
            "telefono": nuevo_contacto["telefono"]
        }
        return agenda_digital

def consultar_contacto_agenda(agenda_digital):
        """Esta funcion consulta un contacto en la agenda."""
        nombre_completo = input("Introduce el nombre completo del contacto: ")
        print("\n[+]", nombre_completo)
        print("\tDireccion:", agenda_digital[nombre_completo]["direccion"])
        print("\tEmail:", agenda_digital[nombre_completo]["email"])
        print("\tTelefono:", agenda_digital[nombre_completo]["telefono"])




"""
agenda_digital = leer_agenda("agenda_digital")
consultar_contacto_agenda(agenda_digital)

"""
agenda_digital = {}
escribir_agenda("agenda_digital", agenda_digital)
agenda_digital = leer_agenda("agenda_digital")
nuevo_contacto = solicitar_contacto_agenda()
crear_contacto(agenda_digital, nuevo_contacto)
escribir_agenda("agenda_digital", agenda_digital)