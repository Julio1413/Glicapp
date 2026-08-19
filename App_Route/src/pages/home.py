import flet as ft
import os
from pages import configs, hipoe, graficos, relatorio, glicapp, info_nutri, ferramentas


def inicial (page):

    arquivo_cor = "page_bgcolor.txt"
    cor_pagina = ferramentas.ler_arquivo(arquivo_cor).strip()
    page.views[-1].bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)


    bright_mode = ferramentas.ler_arquivo("bright_mode.txt", "0").strip()
    if not ferramentas.arquivo_existe("bright_mode.txt"):
        ferramentas.criar_arquivo("bright_mode.txt", "0")

    if bright_mode == "0":
        page.theme_mode = ft.ThemeMode.SYSTEM
        if page.platform_brightness == ft.Brightness.LIGHT:
            icon_color = ft.Colors.BLACK
        else:
            icon_color = ft.Colors.WHITE
    elif bright_mode == "1":
        page.theme_mode = ft.ThemeMode.DARK
        icon_color = ft.Colors.WHITE
    elif bright_mode == "2":
        page.theme_mode = ft.ThemeMode.LIGHT
        icon_color = ft.Colors.BLACK

    
    def botoes_g(texto,icon,funcao):
        return ft.ElevatedButton(
        on_click=funcao,
        width=250, height=250,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=20)),
        content=ft.Column(alignment=ft.MainAxisAlignment.CENTER, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Icon(icon=icon, size=100, color=icon_color),
                ]),
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Text(texto, size=11, text_align=ft.TextAlign.CENTER)
                ]),
        ])
        )
    
    menu = [
        botoes_g("Controle do diabetes", ft.Icons.MEDICAL_INFORMATION_ROUNDED, lambda _: page.go("/controle")),
        botoes_g('Histórico de extremos', ft.Icons.LOCAL_FIRE_DEPARTMENT, lambda _: page.go("/extremos")),
        botoes_g('Estatísticas', ft.Icons.INSIGHTS, lambda _: page.go("/estatisticas")),
        botoes_g('Relatório de glicemia', ft.Icons.DESCRIPTION_ROUNDED, lambda _: page.go("/relatorio")),
        botoes_g('Buscar alimentos', ft.Icons.EMOJI_FOOD_BEVERAGE_ROUNDED, lambda _: page.navigate("/alimentos")),
    ]
    page.views.append(
        ft.View(
            bgcolor=ft.Colors.TRANSPARENT,
            route='/',
            controls=[
                ft.Stack([
                    ft.Column(scroll=ft.ScrollMode.HIDDEN, alignment=ft.MainAxisAlignment.START, width=page.width, controls=[
                        ft.Container(expand=True, margin=15, content=ft.Column(controls=[
                        ft.Text("\n", size=32),
                        ft.GridView(
                            expand=True,
                            runs_count=7,
                            max_extent=250,
                            child_aspect_ratio=1,
                            spacing=20,
                            run_spacing=20,
                            controls=menu
                        )
                    ]))
                ]),
                ferramentas.header(titulo="Glicapp", icone=ft.Icons.HOME_ROUNDED, page=page, destino='/configuracoes',icone_btn=ft.Icons.SETTINGS_ROUNDED)

            ], width=page.width, height=page.height)
        ]
    ))

    page.floating_action_button = None
