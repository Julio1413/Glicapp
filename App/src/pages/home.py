import flet as ft
import os, json
from pages import configs, hipoe, graficos, relatorio, glicapp, info_nutri, ferramentas


def inicial (page):
    nome = ferramentas.ler_arquivo("nome.txt").split()[0]

    if ferramentas.arquivo_existe("historico.json") and len(json.loads(ferramentas.ler_arquivo("historico.json", "0")))>0:
        ultimo_horario = f'{(json.loads(ferramentas.ler_arquivo("historico.json", "0"))[-1]['data'])}'.replace(':','-')
        ultima_glicemia = int(json.loads(ferramentas.ler_arquivo("historico.json", "0"))[-1]['taxa'])
    else:
        ultimo_horario = "00:00"
        ultima_glicemia = 0


    def cor():
        if ultima_glicemia <= 70:
            return ft.Colors.RED
        elif ultima_glicemia >= 180:
            return ft.Colors.ORANGE
        else:
            return ft.Colors.GREEN

    def legenda():
        if ultima_glicemia <= 70:
            return "Glicemia abaixo do esperado."
        elif ultima_glicemia >= 180:
            return "Glicemia acima do esperado."
        else:
            return "Glicemia dentro do esperado."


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

    def mensagem_cumprimento():
        from datetime import datetime
        hora_atual = datetime.now().hour
        if 5 <= hora_atual < 12:
            return f"Bom dia!\nComo está sua glicemia, {nome}?"
        elif 12 <= hora_atual < 18:
            return f"Boa tarde!\nComo está sua glicemia, {nome}?"
        else:
            return f"Boa noite!\nComo está sua glicemia, {nome}?"

        
    def botoes_g(texto='Titulo',icon=ft.Icons.CIRCLE,funcao=None,legenda='Legenda'):
        return ft.Container(
            ink=True,
            padding=ft.Padding(bottom=5,top=5),
            on_click=funcao,
            width=page.width*0.42,
            height=120,
            bgcolor=ferramentas.brightness(page=page),
            border_radius=32,
            content=ft.Column(
                spacing=1,
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(expand=4,icon=icon,color=ferramentas.brightness_text(page),size=70),
                    ft.Text(texto,expand=1,size=12,weight=ft.FontWeight.BOLD,text_align=ft.TextAlign.CENTER),
                ]
            )
        )
        
    

    page.views.append(
        ft.View(
            bgcolor=ft.Colors.TRANSPARENT,
            route='/',
            controls=[
                ft.Stack([
                    ft.Column(scroll=ft.ScrollMode.HIDDEN, alignment=ft.MainAxisAlignment.START, width=page.width, controls=[
                        ft.Container(expand=True, margin=15, content=ft.Column(controls=[
                        ft.Text("\n", size=25),
                        ft.Text(mensagem_cumprimento(), color=ft.Colors.WHITE,size=20, weight=ft.FontWeight.W_500, text_align=ft.TextAlign.LEFT),

                        #Container da ultima glicemia
                        ft.Container(
                            ink=True,
                            on_click=lambda _:page.navigate('/controle'),
                            padding=15,
                            bgcolor=ferramentas.brightness(page),
                            width=page.width, height=160,
                            border_radius=ft.BorderRadius.all(32),
                            content=ft.Column(
                                expand=True,
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[

                                    ft.Row(
                                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                        controls=[
                                            ft.Text("Última glicemia", size=11, text_align=ft.TextAlign.LEFT),
                                            ft.Row(
                                                alignment=ft.MainAxisAlignment.END,
                                                controls=[
                                                    ft.Text(legenda(), size=11, text_align=ft.TextAlign.RIGHT),
                                                    ft.Icon(icon=ft.Icons.CIRCLE, color=cor(),size=10)
                                                ]
                                            )
                                        ]
                                    ),
                                    
                                    ft.Text(f"{ultima_glicemia} mg/dL", size=50, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER,width=page.width),
                                    ft.Text(f"{ultimo_horario}", size=11, text_align=ft.TextAlign.LEFT),
                                    
                                ]
                            )
                        ),

                        #Ações rápidas
                        ft.Text('Ações rápidas',weight=ft.FontWeight.BOLD,size=18,color=ft.Colors.WHITE),

                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                botoes_g("Controle do diabetes", ft.Icons.BLOODTYPE_ROUNDED, lambda _: page.navigate("/controle")),
                                botoes_g('Histórico de extremos', ft.Icons.LOCAL_FIRE_DEPARTMENT, lambda _: page.navigate("/extremos")),
                            ]
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                botoes_g('Estatísticas', ft.Icons.INSIGHTS, lambda _: page.navigate("/estatisticas")),
                                botoes_g('Relatório de glicemia', ft.Icons.DESCRIPTION_ROUNDED, lambda _: page.navigate("/relatorio")),
                            ]
                        ),
                        ft.Container(
                            ink=True,
                            width=page.width,
                            padding=10,
                            height=50,
                            border_radius=32,
                            bgcolor=ferramentas.brightness(page),
                            on_click=lambda _:page.navigate('/alimentos'),
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Icon(icon=ft.Icons.EMOJI_FOOD_BEVERAGE_ROUNDED,color=ferramentas.brightness_text(page),size=25),
                                    ft.Text('Buscar alimentos',color=ft.Colors.GREY,size=17),
                                    ft.Icon(icon=ft.Icons.SEARCH,color=ferramentas.brightness_text(page),size=25),
                                ]
                            )
                        ),
                    ]))
                ]),
                ferramentas.header(titulo="Glicapp", icone=ft.Icons.HOME_ROUNDED, page=page, destino='/configuracoes',icone_btn=ft.Icons.SETTINGS_ROUNDED)
                    ], 
                    width=page.width, height=page.height)
                ]
            )
        )

    
    arquivo_cor = "page_bgcolor.txt"
    cor_pagina = ferramentas.ler_arquivo(arquivo_cor).strip()
    page.views[-1].bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)
