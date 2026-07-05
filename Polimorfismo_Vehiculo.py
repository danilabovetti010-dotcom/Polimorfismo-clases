class Vehiculo:

    def mover(self):
        return "El vehiculo se mueve"

class Coche(Vehiculo):
    def mover(self):
        return "El auto se mueve"

class Bicicleta(Vehiculo):
    def mover(self):
        return "La bicicleta se mueve"

def iniciar_movimiento(lista_vehiculos):
    for vehiculo in lista_vehiculos:
        print(vehiculo.mover())

mis_vehiculos = [Coche(), Bicicleta()]

iniciar_movimiento(mis_vehiculos)
