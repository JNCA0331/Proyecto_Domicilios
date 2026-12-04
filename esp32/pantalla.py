from machine import Pin, I2C
import ssd1306


class PantallaOLED:

    def __init__(self):
        i2c = I2C(0, scl=Pin(22), sda=Pin(21))
        self.pantalla = ssd1306.SSD1306_I2C(128, 64, i2c)

    def mostrar(self, numero, estado):
        self.pantalla.fill(0)

        self.pantalla.text("DOMICILIO", 20, 5)
        self.pantalla.text("PEDIDO #" + str(numero), 5, 25)
        self.pantalla.text(estado, 20, 45)

        self.pantalla.show()