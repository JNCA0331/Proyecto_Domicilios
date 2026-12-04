
import flet as ft
from pathlib import Path
from interfaz.login import Login

def main(page: ft.Page):

    page.title = "Plataforma de Domicilios"
    page.bgcolor = "#CFFFE2"

    ruta_icono = Path(__file__).parent / "recursos" / "icono.ico"


    page.window.icon = str(ruta_icono.resolve())
    page.window.maximized = True

    page.padding = 0
    page.spacing = 0

    page.theme_mode = ft.ThemeMode.LIGHT

    login = Login(page)
    login.mostrar()

ft.run(main, assets_dir="recursos")
