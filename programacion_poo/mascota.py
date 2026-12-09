
# ==========================================
# CLASE MASCOTA
# PROGRAMACION ORIENTADA A OBJETOS
# ==========================================

# Crear la clase Mascota
class Mascota:

    # Metodo constructor para inicializar los atributos
    def __init__(self, nombre, especie, edad):

        # Atributos de la mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):

        print("\n===== INFORMACION DE LA MASCOTA =====")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")
        print("====================================")

    # Metodo para representar el sonido de la mascota
    def hacer_sonido(self):

        # Identificar la especie y mostrar su sonido
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau guau!")

        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: ¡Miau miau!")

        elif self.especie.lower() == "vaca":
            print(self.nombre, "dice: ¡Muuu!")

        elif self.especie.lower() == "pato":
            print(self.nombre, "dice: ¡Cuac cuac!")

        else:
            print(self.nombre, "dice: ¡Sonido desconocido!")
