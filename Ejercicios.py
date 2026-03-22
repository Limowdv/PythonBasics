class Persona:
        def __init__(self, nombre, apellido, estatura):
            self.nombre = nombre
            self.apellido = apellido
            self.estatura = estatura

        def mostrarInfo(self):
            return print(f"Hola soy: {self.nombre}, mi apellido es: {self.apellido}, y mido {self.estatura}")

        def cambiarNombre(self, nombre):
            self.nombre = nombre

        def cambiarApellido(self, apellido):
            self.apellido = apellido

        def cambiarEstatura(self, estatura):
            self.estatura = estatura

        

pablo = Persona("Pablo", "Duenas", 1.80)
pablo.mostrarInfo()
pablo.cambiarNombre("Alberto")
pablo.mostrarInfo()