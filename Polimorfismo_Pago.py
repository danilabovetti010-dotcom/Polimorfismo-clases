class Pago:
    def procesarPago(self):
        return "Procesando pago base"

class TarjetaCredito(Pago):
    def __init__(self, numero_tarjeta, fecha_expiracion, cvv):
        self.numero_tarjeta = numero_tarjeta
        self.fecha_expiracion = fecha_expiracion
        self.cvv = cvv
    def procesarPago(self):
        return "Pago procesado con Tarjeta de Crédito"

class PayPal(Pago):
    def __init__(self, email, contraseña):
        self.email = email
        self.contraseña = contraseña
    def procesarPago(self):
        return "Pago procesado con PayPal"

mis_pagos = [TarjetaCredito("1234-5678-9101-1121", "10/25", "666"), PayPal("Yo@gmail.com", "contraseña")]

for pago in mis_pagos:
    print(pago.procesarPago())