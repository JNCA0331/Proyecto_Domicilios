from machine import Pin, time_pulse_us
from time import sleep


class SensorUltrasonico:

    def __init__(self):
        self.trig = Pin(5, Pin.OUT)
        self.echo = Pin(18, Pin.IN)

    def medir_distancia(self):
        self.trig.value(0)
        sleep(0.000002)

        self.trig.value(1)
        sleep(0.00001)

        self.trig.value(0)

        duracion = time_pulse_us(self.echo, 1, 30000)

        if duracion < 0:
            return -1

        return (duracion * 0.0343) / 2