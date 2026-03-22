class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositarDinero(self, dinero):
        if(dinero <= 0):
            print("No puede depositar una cantidad negativa o igual a 0")
            return 

        self.saldo += dinero

    def retirarDinero(self, cantidad):
        if(cantidad > self.saldo):
            print(f"Dinero insuficiente. Saldo actual: {self.saldo}")
            return

        self.saldo -= cantidad