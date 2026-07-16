import flet as ft
import os, platform
from pages import ferramentas,home,login_page



#paginas de boas vindas
def bem_vindo_glicapp(page):
    home.inicial(page)
    snack = ft.SnackBar(content=ft.Text('Bem vindo(a) ao Glicapp!'),bgcolor=ft.Colors.GREEN,open=True)
    page.show_dialog(snack)
    page.update()

async def main (page= ft.Page):
    page.title = "Glicapp"
    
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.window.maximizable = True
    page.window.resizable = True
    page.scroll = 'none'
    arquivos = ['nome.txt', 'dia_nascimento.txt', 'mes_nascimento.txt', 'ano_nascimento.txt', 'telefone.txt', 'email.txt']
    page.add(ft.Text(f'\n'))

    #Pasta Global
    sistema = platform.system()

    if sistema == "Windows":
        pasta_global = r'C:\404Studios\Glicapp'
        os.makedirs(pasta_global, exist_ok=True)
    elif "ANDROID_BOOTLOGO" in os.environ or (sistema == "Linux" and "arm" in platform.uname().machine):
        pasta_global = os.getenv("FLET_APP_STORAGE_DATA")  # Pasta de dados do app no Android
    elif sistema == "Linux":
        pasta_global = os.path.expanduser("~/404Studios/glicapp")  # Diretório oculto no home do usuário
        os.makedirs(pasta_global, exist_ok=True)
    else:
        pasta_global = r'C:\404Studios\Glicapp'  # Valor padrão caso o sistema não seja identificado
        os.makedirs(pasta_global, exist_ok=True)
    ferramentas._Pasta_Global = pasta_global


    # Verifica se o arquivo de cor da página existe,sudo se não existir, cria com
    arquivo_cor =  "page_bgcolor.txt"
    page.padding = 5
    if ferramentas.arquivo_existe(arquivo_cor):
        cor_pagina = ferramentas.ler_arquivo(arquivo_cor).strip()
        page.bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.LIGHT_BLUE)  # Se a cor for inválida, usa preto como fallback
    else:
        cor_pagina = "LIGHT_BLUE"  # Apenas o nome da cor, sem "Colors."
        page.bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)
        ferramentas.criar_arquivo(arquivo_cor, cor_pagina)
    # Verifica se todos os arquivos existem no diretório especificado
    todos_existem = all(ferramentas.arquivo_existe(arquivo) for arquivo in arquivos)

    if not todos_existem:
        for arquivo in arquivos:
            ferramentas.deletar_arquivo(arquivo)
        login_page.login_page_1(page)
    else:
        bem_vindo_glicapp(page)

ft.app(target=main,assets_dir='assets')
