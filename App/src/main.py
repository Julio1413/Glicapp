import flet as ft
import os, platform, json
import traceback
from pages import ferramentas, home, login_page

def bem_vindo_glicapp(page: ft.Page):
    page.overlay.append(
        ft.SnackBar(content=ft.Text('Bem vindo(a) ao Glicapp!'), bgcolor=ft.Colors.GREEN, open=True)
    )
    page.update()


def main(page: ft.Page):
    page.title = "Glicapp"
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.window.maximizable = True
    page.window.resizable = True
    page.scroll = 'none'

    arquivos_cadastro = ['nome.txt', 'dia_nascimento.txt', 'mes_nascimento.txt',
                          'ano_nascimento.txt', 'telefone.txt', 'email.txt']

    sistema = platform.system()
    if sistema == "Windows":
        pasta_global = r'C:\404Studios\Glicapp'
    elif "ANDROID_BOOTLOGO" in os.environ or (sistema == "Linux" and "arm" in platform.uname().machine):
        pasta_global = os.getenv("FLET_APP_STORAGE_DATA")
    elif sistema == "Linux":
        pasta_global = os.path.expanduser("~/404Studios/glicapp")
    else:
        pasta_global = r'C:\404Studios\Glicapp'

    os.makedirs(pasta_global, exist_ok=True)
    ferramentas._Pasta_Global = pasta_global

    page.fonts = {
        'Times':'fonts/Times.ttf',
        'Ubuntu': 'fonts/Ubuntu.ttf',
    }

    arquivo_cor = "page_bgcolor.txt"
    cor_padrao = "LIGHT_BLUE"
    if not ferramentas.arquivo_existe(arquivo_cor):
        ferramentas.criar_arquivo(arquivo_cor, cor_padrao)

    cor_pagina = (ferramentas.ler_arquivo(arquivo_cor, cor_padrao) or cor_padrao).strip()
    hint_color = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)

    page.theme = ft.Theme(
        font_family='Times',
        use_material3=True,
        color_scheme=ft.ColorScheme(primary=ferramentas.bgcolor()),

        scrollbar_theme=ft.ScrollbarTheme(thumb_color=ft.Colors.TRANSPARENT),
        page_transitions=ft.PageTransitionsTheme(
            ios=ft.PageTransitionTheme.PREDICTIVE,
            android=ft.PageTransitionTheme.PREDICTIVE,
            linux=ft.PageTransitionTheme.PREDICTIVE,
            windows=ft.PageTransitionTheme.PREDICTIVE,
        ),
        
    )

    page.padding = 5
    if ferramentas.arquivo_existe(arquivo_cor):
        cor_pagina = (ferramentas.ler_arquivo(arquivo_cor, cor_padrao) or cor_padrao).strip()
        page.views[-1].bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)
    else:
        cor_pagina = cor_padrao
        page.views[-1].bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)
        ferramentas.criar_arquivo(arquivo_cor, cor_pagina)

    def route_change(e: ft.RouteChangeEvent | None = None):
        try:
            cadastrado = all(ferramentas.arquivo_existe(a) for a in arquivos_cadastro)
                              
                    
            if not cadastrado or page.route == "/login":
                from pages import login_page
                login_page.login_page_1(page)

            elif page.route == "/":
                page.views.clear()
                from pages import home
                home.inicial(page)   

            elif page.route == "/configuracoes":
                from pages import configs
                configs.configs(page)

            elif page.route == "/configuracoes/logs":
                from pages import configs
                configs.logs(page)

            elif page.route == "/controle":
                from pages import glicapp
                glicapp.glicapp(page)

            elif page.route == "/extremos":
                from pages import hipoe
                hipoe.hipoe(page)

            elif page.route == "/extremos/informacoes":
                from pages import hipoe
                hipoe.informacoes(page)

            elif page.route == "/estatisticas":
                from pages import graficos
                graficos.graficos(page)

            elif page.route == "/relatorio":
                from pages import relatorio
                relatorio.relatorio(page)

            elif page.route == "/alimentos":
                from pages import info_nutri
                info_nutri.info_nutri(page)


            #Cor da página
            cor_pagina = ferramentas.ler_arquivo(arquivo_cor).strip()
            page.views[-1].bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.LIGHT_BLUE)

            #Tema de transição

            page.update()

        except Exception as ex:
            print("=" * 60)
            print("ERRO DENTRO DO route_change:")
            traceback.print_exc()
            print("=" * 60)

            page.views.clear()
            page.views.append(
                ft.View(
                    route=page.route,
                    controls=[
                        ft.Text("ERRO NO ROTEAMENTO:", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.RED),
                        ft.Text(f"{type(ex).__name__}: {ex}", selectable=True, color=ft.Colors.RED),
                        ft.Text(traceback.format_exc(), selectable=True, size=11),
                    ]
                )
            )
            page.update()
    

    
    def view_pop(e: ft.ViewPopEvent):
        if len(page.views) > 1:
            page.views.pop()
            top_view = page.views[-1]
            page.navigate(top_view.route)

    page.on_platform_brightness_change = lambda _: route_change(None)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    
    route_change(None)
    

    if all(ferramentas.arquivo_existe(a) for a in arquivos_cadastro):
        bem_vindo_glicapp(page)


ft.run(main)