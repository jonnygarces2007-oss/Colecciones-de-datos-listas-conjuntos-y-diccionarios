# Crear el diccionario
contactos = {}

# Función para agregar contacto
def agregar_contacto(nombre, telefono):
    contactos[nombre] = telefono
    print(f"Contacto {nombre} agregado.")

# Función para mostrar contactos
def mostrar_contactos():
    print("\nLista de contactos:")
    for nombre, telefono in contactos.items():
        print(f"{nombre}: {telefono}")

# Función para buscar contacto
def buscar_contacto(nombre):
    if nombre in contactos:
        print(f"{nombre}: {contactos[nombre]}")
    else:
        print("Contacto no encontrado.")

# Función para eliminar contacto
def eliminar_contacto(nombre):
    if nombre in contactos:
        del contactos[nombre]
        print(f"Contacto {nombre} eliminado.")
    else:
        print("Contacto no existe.")

# Programa principal
agregar_contacto("Jonny", "0986817495")
agregar_contacto("pablo", "0987654321")
agregar_contacto("ines", "0980950381")

mostrar_contactos()

buscar_contacto("Jonny")

eliminar_contacto("ines")

mostrar_contactos()