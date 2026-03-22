class Coche:
    def __init__(self, marca, velocidad):
        self.marca = marca
        self.velocidad = velocidad

    def acelerar(self, speed):
        if(speed<=0):
            print("La velocidad por acelerar no puede ser negativa o 0")
            return
        
        self.velocidad += speed

    def frenar(self, freno):
        if(freno > self.velocidad | freno<=0):
            print("No se puede frenar")
            return

        self.velocidad -= freno
