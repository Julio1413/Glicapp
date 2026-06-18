import flet as ft
import os
from pages import configs, hipoe, graficos, relatorio, glicapp, info_nutri, ferramentas


def inicial (page):
    page.clean()
    page.route = "/"
    pasta_global = ferramentas.pasta_global()
    page.floating_action_button = None
    if os.path.exists(os.path.join(pasta_global, "bright_mode.txt")):
        with open(os.path.join(pasta_global, "bright_mode.txt"), "r") as file:
            bright_mode = file.read().strip()
    else:
        with open(os.path.join(pasta_global, "bright_mode.txt"), "w") as file:
            file.write("0")
        bright_mode = "0"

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

    page.update()
    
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
                ft.Text(texto, size=12, text_align=ft.TextAlign.CENTER)
                ]),
        ])
        )
    
    menu = [
        botoes_g("Controle do diabetes",ft.Icons.MEDICAL_INFORMATION_ROUNDED,lambda _:glicapp.glicapp(page)),
        botoes_g('Histórico de extremos',ft.Icons.LOCAL_FIRE_DEPARTMENT,lambda _:hipoe.hipoe(page)),
        botoes_g('Gráficos de glicemia',ft.Icons.INSIGHTS,lambda _:graficos.graficos(page)),
        botoes_g('Relatório de glicemia',ft.Icons.DESCRIPTION_ROUNDED,lambda _:relatorio.relatorio(page)),
        botoes_g('Buscar alimentos',ft.Icons.EMOJI_FOOD_BEVERAGE_ROUNDED,lambda _:info_nutri.info_nutri(page)),
    ]
    page.add(ft.Stack([
        ft.Column(scroll=ft.ScrollMode.HIDDEN, alignment=ft.MainAxisAlignment.START, width=page.width, controls=[
            ft.Container(expand=True, margin=15, content=ft.Column(controls=[
                ft.Text("\n", size=27),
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
        ferramentas.header(titulo="Glicapp", icone=ft.Icons.HOME_ROUNDED, page=page, destino=configs.configs,icone_btn=ft.Icons.SETTINGS_ROUNDED)

    ], expand=True))

