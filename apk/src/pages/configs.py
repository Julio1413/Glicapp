import flet as ft
import os, phonenumbers, re
from pages import home, ferramentas

def configs(page):
    pasta_global = ferramentas.pasta_global()
    page.clean()
    #configuração de edição de dados
    def editar_dados(_):
        def validar_e_formatar_telefone(numero):
            try:
                numero = numero.strip().replace(" ", "").replace("-", "")
                if not numero.startswith("+"):
                    numero = "+55" + numero
                parsed = phonenumbers.parse(numero, None)
                if not phonenumbers.is_valid_number(parsed):
                    return None
                return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)
            except Exception:
                return None
        nome_fill = ft.TextField(label='Seu nome', keyboard_type=ft.KeyboardType.TEXT, color=ft.Colors.BLACK,border_radius=20)
        tel_fill = ft.TextField(label='Telefone', hint_text="(00) 00000-0000", keyboard_type=ft.KeyboardType.PHONE, color=ft.Colors.BLACK,border_radius=20)
        email_fill = ft.TextField(label='E-mail', keyboard_type=ft.KeyboardType.EMAIL, color=ft.Colors.BLACK,border_radius=20)

        # Lê os dados salvos
        with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
            nome_fill.value = file.read()
        with open(os.path.join(pasta_global, "telefone.txt"), "r") as file:
            tel_fill.value = file.read()
        with open(os.path.join(pasta_global, "email.txt"), "r") as file:
            email_fill.value = file.read()

        # Função de salvar dados editados
        def salvar_dados(_):
            nome = nome_fill.value.strip()
            telefone = tel_fill.value.strip()
            email = email_fill.value.strip()

            telefone_formatado = validar_e_formatar_telefone(telefone)

            if not nome or not telefone or not email:
                page.show_dialog(ft.SnackBar(content=ft.Text("Preencha todos os campos obrigatórios!"), open=True, bgcolor=ft.Colors.RED))
            elif not re.fullmatch(r"[A-Za-zÀ-ÿ\s]{2,}", nome) or not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email) or telefone_formatado is None:
                page.show_dialog(ft.SnackBar(content=ft.Text("Preencha todos os dados corretamente!"), open=True, bgcolor=ft.Colors.RED))
            else:
                with open(os.path.join(pasta_global, "nome.txt"), "w") as file:
                    file.write(nome)
                with open(os.path.join(pasta_global, "telefone.txt"), "w") as file:
                    file.write(telefone_formatado)
                with open(os.path.join(pasta_global, "email.txt"), "w") as file:
                    file.write(email)
                dlg.open = False
                page.show_dialog(ft.SnackBar(content=ft.Text(f"{nome}, seus dados foram salvos com sucesso!"), open=True, bgcolor=ft.Colors.GREEN))
            page.update()

        # Cancelar configuração

        #pop up de configuração
        dlg = ferramentas.dialog(titulo='Editar dados',
                            icone_d=ft.Icons.DATA_USAGE_ROUNDED,
                            icone_e=ft.Icons.INFO,
                            texto_btn='Salvar',
                            funcao_btn=salvar_dados,
                            page=page,
                            conteudo=[
                                ft.Container(
                                        expand=False,
                                        margin=ft.Margin.only(top=0,left=0,right=0,bottom=0),
                                        
                                        bgcolor=ft.Colors.with_opacity(0.9,ft.Colors.WHITE70),
                                        blur=(15,15),
                                        scale=0.95,
                                        
                                        border_radius=ft.BorderRadius.all(20),
                                        padding=10,
                                        alignment=ft.Alignment.TOP_CENTER,
                                        content=ft.Column(controls=[
                                            nome_fill,
                                            tel_fill,
                                            email_fill,
                                    ])),
                            ]
                           )
        page.show_dialog(dlg)
    #configuração da cor do fundo da página

    def color_config(_):
        
        #função da mudança das cores
        def cordefundo (_,cor_pagina):  # Apenas o nome da cor, sem "Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.Colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            dlg.open = False
            page.show_dialog(ft.SnackBar(content=ft.Text(f"A cor de fundo foi alterada com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def botoes_c(titulo,cor,funcao):
            return ft.ElevatedButton(
            on_click=funcao,
            width=20, height=20,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=20)),
            content=ft.Column(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                    ft.Icon(icon=ft.Icons.CIRCLE, size=50, color=cor),
                    ]),
                ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                    ft.Text(titulo, size=12, text_align=ft.TextAlign.CENTER)
                    ]),
            ])
            )
        #canc
        #pop up de configuração
        dlg = ferramentas.dialog(
            titulo='Cor de fundo',
            icone_d=ft.Icons.FORMAT_COLOR_FILL_ROUNDED,
            icone_e=ft.Icons.INFO,
            page=page,
            conteudo=[
                ft.GridView(
                    expand=True,
                    runs_count=7,
                    max_extent=150,
                    child_aspect_ratio=1,
                    spacing=6,
                    run_spacing=6,
                    controls=[
                        botoes_c(titulo='Azul claro',cor=ft.Colors.LIGHT_BLUE,funcao=lambda _:cordefundo(_,'LIGHT_BLUE')),
                        botoes_c(titulo='Rosa',cor=ft.Colors.PINK_400,funcao=lambda _:cordefundo(_,'PINK_400')),
                        botoes_c(titulo='Salmão',cor=ft.Colors.PINK_200,funcao=lambda _:cordefundo(_,'PINK_200')),
                        botoes_c(titulo='Indigo',cor=ft.Colors.INDIGO_800,funcao=lambda _:cordefundo(_,'INDIGO_800')),
                        botoes_c(titulo='Vinho',cor=ft.Colors.PINK_900,funcao=lambda _:cordefundo(_,'PINK_900')),
                        botoes_c(titulo='Vermelho',cor=ft.Colors.RED_ACCENT_700,funcao=lambda _:cordefundo(_,'RED_ACCENT_700')),
                        botoes_c(titulo='Vermelho claro',cor=ft.Colors.RED_200,funcao=lambda _:cordefundo(_,'RED_200')),
                        botoes_c(titulo='Roxo',cor=ft.Colors.PURPLE,funcao=lambda _:cordefundo(_,'PURPLE')),
                        botoes_c(titulo='Ciano',cor=ft.Colors.CYAN,funcao=lambda _:cordefundo(_,'CYAN')),
                        botoes_c(titulo='Verde',cor=ft.Colors.GREEN,funcao=lambda _:cordefundo(_,'GREEN')),
                        botoes_c(titulo='Verde azulado',cor=ft.Colors.TEAL,funcao=lambda _:cordefundo(_,'TEAL')),
                    ]
                )
            ]
        )
        page.show_dialog(dlg)
        page.update()
        
    page.add(ferramentas.header(titulo='Configurações',icone=ft.Icons.SETTINGS,page=page))
    
    def definir_tema(e):
        selected_index = e.control.selected_index
        if selected_index == 0:
            page.theme_mode = ft.ThemeMode.SYSTEM
        elif selected_index == 1:
            page.theme_mode = ft.ThemeMode.DARK
            page.brightness = ft.Brightness.DARK
        elif selected_index == 2:
            page.theme_mode = ft.ThemeMode.LIGHT
            page.brightness = ft.Brightness.LIGHT
        with open(os.path.join(pasta_global, "bright_mode.txt"), "w") as file:
            file.write(str(selected_index))
        page.update()

    bright_options = ft.CupertinoSlidingSegmentedButton(
        width=page.width,
        selected_index=0,
        on_change=definir_tema,thumb_color=ft.Colors.BLUE_700,
        controls=[
            ft.Text("Auto"),
            ft.Text("Escuro"),
            ft.Text("Claro"),
        ],
    )
    with open(os.path.join(pasta_global, "bright_mode.txt"), "r") as file:
        bright_options.selected_index = int(file.read())
        
    def abrir_termos():
        page.launch_url("https://sites.google.com/view/cubepy/nossos-apps/glicapp/termos-de-uso-e-pol%C3%ADtica-de-privacidade-glicapp")
        page.update()
    #construção da página
    page.add(ft.Column(expand=True,spacing=10,controls=[
        bright_options,
        ft.Divider(height=0.5),
        ft.ElevatedButton(content=ft.Text('Cor de fundo'),icon=ft.Icons.COLOR_LENS_ROUNDED,width=page.width,on_click=color_config),
        ft.Divider(height=0.5),
        ft.ElevatedButton(content=ft.Text('Editar dados'),icon=ft.Icons.INFO_ROUNDED,width=page.width,on_click=editar_dados),
        ft.Divider(height=0.5),
        
        #termos de uso e privacidade
        ft.Column(alignment=ft.MainAxisAlignment.END,expand=True,controls=[
            ft.ElevatedButton(content=ft.Text('Termos de uso e política de privacidade'),icon=ft.Icons.LOCK_ROUNDED,width=page.width,on_click=lambda _:abrir_termos(),style=ft.ButtonStyle(color=ft.Colors.WHITE70,bgcolor=ft.Colors.TRANSPARENT )),
            ft.Text('\n',size=1)
        ])
    ]))
    page.update()
