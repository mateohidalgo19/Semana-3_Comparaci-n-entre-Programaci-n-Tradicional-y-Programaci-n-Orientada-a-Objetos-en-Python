
# ==========================================
# PROGRAMA DE GESTION DE MASCOTAS
# PROGRAMACION TRADICIONAL
# ==========================================

# Funcion para registrar los datos de la mascota
def registrar_mascota():

    print("===== REGISTRO DE MASCOTA =====")

    # Solicitar los datos mediante teclado
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    # Devolver los datos registrados
    return nombre, especie, edad


# Funcion para mostrar la informacion de la mascota
def mostrar_informacion(nombre, especie, edad):

    print("\n===== INFORMACION DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
    print("====================================")


# Funcion principal del programa
def main():

    # Llamar a la funcion de registro
    nombre, especie, edad = registrar_mascota()

    # Llamar a la funcion para mostrar los datos
    mostrar_informacion(nombre, especie, edad)


# Ejecutar el programa principal
if __name__ == "__main__":
    main()
