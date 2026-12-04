from machine import Pin
from time import sleep_ms

from sensor import SensorUltrasonico
from leds import IndicadoresLED
from pantalla import PantallaOLED


class SistemaDomicilios:

    def __init__(self):
        self.sensor = SensorUltrasonico()
        self.leds = IndicadoresLED()
        self.pantalla = PantallaOLED()

        self.boton = Pin(15, Pin.IN, Pin.PULL_UP)

        self.numero_pedido = 0
        self.pedido_detectado = False
        self.pedido_confirmado = False

        self.leds.esperando()
        self.pantalla.mostrar(0, "ESPERANDO")

    def ejecutar(self):

        while True:

            distancia = self.sensor.medir_distancia()

            if distancia != -1:

                if distancia <= 15 and not self.pedido_detectado:

                    self.pedido_detectado = True
                    self.pedido_confirmado = False

                    self.leds.pendiente()

                    self.pantalla.mostrar(
                        self.numero_pedido + 1,
                        "PENDIENTE"
                    )

                    print("PEDIDO DETECTADO")

                if self.pedido_detectado and not self.pedido_confirmado:

                    if self.boton.value() == 0:

                        self.numero_pedido += 1
                        self.pedido_confirmado = True

                        self.leds.confirmado()

                        self.pantalla.mostrar(
                            self.numero_pedido,
                            "CONFIRMADO"
                        )

                        print("PEDIDO CONFIRMADO:", self.numero_pedido)

                        sleep_ms(300)

                if distancia > 20 and self.pedido_detectado:

                    self.pedido_detectado = False
                    self.pedido_confirmado = False

                    self.leds.esperando()

                    self.pantalla.mostrar(
                        self.numero_pedido,
                        "ESPERANDO"
                    )

                    print("SENSOR LIBRE")

            else:

                if not self.pedido_detectado:
                    self.leds.esperando()

            sleep_ms(100)