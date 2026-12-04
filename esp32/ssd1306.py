from micropython import const
import framebuf

_SET_CONTRAST = const(0x81)
_SET_NORMAL_DISPLAY = const(0xA6)
_SET_DISPLAY_ON = const(0xAF)
_SET_MEM_ADDR = const(0x20)
_SET_DISP_START_LINE = const(0x40)
_SET_SEG_REMAP = const(0xA0)
_SET_MUX_RATIO = const(0xA8)
_SET_COM_OUT_DIR = const(0xC0)
_SET_DISP_OFFSET = const(0xD3)
_SET_COM_PIN_CFG = const(0xDA)
_SET_CLK_DIV = const(0xD5)
_SET_PRECHARGE = const(0xD9)
_SET_VCOM_DESEL = const(0xDB)
_SET_CHARGE_PUMP = const(0x8D)

class SSD1306_I2C(framebuf.FrameBuffer):
    def __init__(self, width, height, i2c, addr=0x3C):
        self.width = width
        self.height = height
        self.i2c = i2c
        self.addr = addr

        self.buffer = bytearray(width * height // 8)
        super().__init__(
            self.buffer,
            width,
            height,
            framebuf.MONO_VLSB
        )

        self.init_display()

    def write_cmd(self, cmd):
        self.i2c.writeto(self.addr, bytes([0x80, cmd]))

    def init_display(self):
        for cmd in (
            _SET_DISP_OFF := 0xAE,
            _SET_CLK_DIV, 0x80,
            _SET_MUX_RATIO, self.height - 1,
            _SET_DISP_OFFSET, 0x00,
            _SET_DISP_START_LINE,
            _SET_CHARGE_PUMP, 0x14,
            _SET_MEM_ADDR, 0x00,
            _SET_SEG_REMAP,
            _SET_COM_OUT_DIR,
            _SET_COM_PIN_CFG, 0x12,
            _SET_CONTRAST, 0xCF,
            _SET_PRECHARGE, 0xF1,
            _SET_VCOM_DESEL, 0x40,
            _SET_NORMAL_DISPLAY,
            _SET_DISPLAY_ON
        ):
            self.write_cmd(cmd)

        self.fill(0)
        self.show()

    def show(self):
        self.write_cmd(0x21)
        self.write_cmd(0)
        self.write_cmd(self.width - 1)
        self.write_cmd(0x22)
        self.write_cmd(0)
        self.write_cmd(self.height // 8 - 1)

        self.i2c.writeto(self.addr, b"\x40" + self.buffer)