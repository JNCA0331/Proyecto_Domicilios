from machine import Pin


class IndicadoresLED:

    def __init__(self):
        self.verde = Pin(2, Pin.OUT)
        self.rojo = Pin(4, Pin.OUT)

    def esperando(self):
        self.verde.value(0)
        self.rojo.value(1)

    def pendiente(self):
        self.verde.value(0)
        self.rojo.value(1)

    def confirmado(self):
        self.verde.value(1)
        self.rojo.value(0)