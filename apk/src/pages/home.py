import flet as ft
import os
from pages.configs import *
from pages.hipoe import *
from pages.hipoe import* 
from pages.graficos import* 
from pages.relatorio import* 
from pages.glicapp import* 
from pages.pasta_global import* 

pasta_global = pages.pasta_global.pasta_global()

def inicial (page):
    page.clean()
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
    
    
    glicapp_page = ft.ElevatedButton(
        on_click=lambda _: pages.glicapp.glicapp(page),
        width=250, height=250,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
        content=ft.Column(alignment=ft.MainAxisAlignment.CENTER, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Icon(name=ft.Icons.MEDICAL_INFORMATION_ROUNDED, size=100, color=icon_color),
                ]),
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Text("Controle do diabetes", size=12, text_align=ft.TextAlign.CENTER)
                ]),
        ])
    )

    hipoe1_page = ft.ElevatedButton(
        on_click=lambda _: pages.hipoe.hipoe(page),
        width=250, height=250,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
        content=ft.Column(alignment=ft.MainAxisAlignment.CENTER, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Icon(name=ft.Icons.LOCAL_FIRE_DEPARTMENT, size=100, color=icon_color),
                ]),
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Text(f"Histórico de extremos", size=12, text_align=ft.TextAlign.CENTER)
                ]),
        ])
    )
    
    graficos_page = ft.ElevatedButton(
        on_click=lambda _: pages.graficos.graficos(page),
        width=250, height=250,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
        content=ft.Column(alignment=ft.MainAxisAlignment.CENTER, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Icon(name=ft.Icons.INSIGHTS, size=100, color=icon_color),
                ]),
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Text(f"Gráficos de glicemia", size=12, text_align=ft.TextAlign.CENTER)
                ]),
        ])
    )
    
    relatorios_page = ft.ElevatedButton(
        on_click=lambda _: pages.relatorio.relatorio(page),
        width=250, height=250,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
        content=ft.Column(alignment=ft.MainAxisAlignment.CENTER, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Icon(name=ft.Icons.DESCRIPTION_ROUNDED, size=100, color=icon_color),
                ]),
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Text(f"Relatório de glicemia", size=12, text_align=ft.TextAlign.CENTER)
                ]),
        ])
    )
    
    menu = [glicapp_page,hipoe1_page,graficos_page,relatorios_page]
    page.add(ft.Stack([
        ft.Column(scroll=ft.ScrollMode.HIDDEN, alignment=ft.MainAxisAlignment.START, width=page.width, controls=[
            ft.Container(expand=True, margin=15, content=ft.Column(controls=[
                ft.Text("\n", size=35),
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
        ft.Container(
            margin=ft.margin.only(top=30,right=10,left=10),
            content=ft.Container(
                padding=0,
                border_radius=ft.border_radius.all(20),
                content=ft.Row(
                    controls=[
                        ft.IconButton(icon_color=ft.Colors.WHITE,icon=ft.Icons.SETTINGS_ROUNDED,on_click=lambda _: pages.configs.configs(page)),
                        ft.Text(value="Glicapp",color=ft.Colors.WHITE,size=20,weight=ft.FontWeight.BOLD),
                        ft.Icon(name=ft.Icons.HOME_ROUNDED,color=ft.Colors.WHITE,size=30)
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                height=50,
                alignment=ft.alignment.center,
            ),
        )
    ], expand=True))

