class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrarInfo(self):
        print(f"Soy {self.nombre}, y tengo {self.edad} anyos de edad")

    def esMayorDeEdad(self):
        return self.edad>=18

