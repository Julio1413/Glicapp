#padding geral da ui
def padding():
    return 25
import flet as ft
#cor para janela
def brightness(page):
    if page.theme_mode == ft.ThemeMode.LIGHT:
        container_color = ft.Colors.WHITE
    else:
        container_color = ft.Colors.BLACK87
    page.update()
    return container_color

#cor para texto
def brightness_text(page):
    if page.theme_mode == ft.ThemeMode.LIGHT:
        text_color = ft.Colors.BLACK87
    else:
        text_color = ft.Colors.WHITE
    page.update()
    return text_color

#pasta global
import platform, os
def pasta_global():
    sistema = platform.system()

    if sistema == "Windows":
        pasta_global = r'C:\CubePy\Glicapp'
        os.makedirs(pasta_global, exist_ok=True)
    elif "ANDROID_BOOTLOGO" in os.environ or (sistema == "Linux" and "arm" in platform.uname().machine):
        pasta_global = os.getenv("FLET_APP_STORAGE_DATA")  # Pasta de dados do app no Android
    elif sistema == "Linux":
        pasta_global = os.path.expanduser("~/Cubepy/glicapp")  # Diretório oculto no home do usuário
        os.makedirs(pasta_global, exist_ok=True)
    else:
        pasta_global = r'C:\CubePy\Glicapp'  # Valor padrão caso o sistema não seja identificado
        os.makedirs(pasta_global, exist_ok=True)
    return pasta_global
