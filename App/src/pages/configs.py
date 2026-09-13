import flet as ft
import os, phonenumbers, re
from pages import ferramentas
def logs (page):
    texto_logs = ft.Text(
        value="Carregando logs...",
        selectable=True,
        size=14
    )
    
    async def carregar_logs():
        try:
            arquivo_log = await ft.StoragePaths().get_console_log_filename()

            if arquivo_log and os.path.isfile(arquivo_log):
                with open(
                    arquivo_log,
                    "r",
                    encoding="utf-8",
                    errors="replace"
                ) as arquivo:
                    texto_logs.value = arquivo.read() or "Nenhum log encontrado."
            else:
                texto_logs.value = (
                    "Os logs do console não estão disponíveis "
                    "nesta plataforma."
                )

        except Exception as erro:
            texto_logs.value = f"Erro ao carregar logs: {erro}"

        page.update()
        

    page.views.append(
        ft.View(
            route='/configuracoes/logs',
            controls=[
                ferramentas.header(destino='/configuracoes',titulo='Logs',icone=ft.Icons.CODE_ROUNDED,page=page),
                ferramentas.container(page=page,controles=[
                    texto_logs
                ])
            ]            
        )
    )
    page.run_task(carregar_logs)
def configs(page):
    pasta_global = ferramentas.pasta_global()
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
        nome_fill = ft.TextField(label='Seu nome', keyboard_type=ft.KeyboardType.TEXT, color=ft.Colors.BLACK,border_radius=32)
        tel_fill = ft.TextField(label='Telefone', hint_text="(00) 00000-0000", keyboard_type=ft.KeyboardType.PHONE, color=ft.Colors.BLACK,border_radius=32)
        email_fill = ft.TextField(label='E-mail', keyboard_type=ft.KeyboardType.EMAIL, color=ft.Colors.BLACK,border_radius=32)

        # Lê os dados salvos
        nome_fill.value = ferramentas.ler_arquivo("nome.txt", "")
        tel_fill.value = ferramentas.ler_arquivo("telefone.txt", "")
        email_fill.value = ferramentas.ler_arquivo("email.txt", "")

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
                ferramentas.criar_arquivo("nome.txt", nome)
                ferramentas.criar_arquivo("telefone.txt", telefone_formatado)
                ferramentas.criar_arquivo("email.txt", email)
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
                                        
                                        border_radius=ft.BorderRadius.all(32),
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
            cor_selecionada = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)
            page.views[-1].bgcolor = cor_selecionada
            ferramentas.criar_arquivo("page_bgcolor.txt", cor_pagina)
            page.theme.color_scheme = ft.ColorScheme(primary=cor_selecionada)
            dlg.open = False
            page.show_dialog(ft.SnackBar(content=ft.Text(f"O tema foi alterado com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def botoes_c(titulo,cor,funcao):
            return ft.ElevatedButton(
            on_click=funcao,
            width=20, height=20,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=20)),
            content=ft.Column(alignment=ft.MainAxisAlignment.CENTER, controls=[
                ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                    ft.Icon(icon=ft.Icons.SQUARE_ROUNDED, size=70, color=cor),
                    ]),
                ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
                    ft.Text(titulo, size=16, text_align=ft.TextAlign.CENTER,color=ferramentas.brightness_text(page)),
                    ]),
            ])
            )
        #canc
        #pop up de configuração
        dlg = ferramentas.dialog(
            titulo='Tema',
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
        ferramentas.criar_arquivo("bright_mode.txt", str(selected_index))
        page.update()

    bright_options = ft.CupertinoSlidingSegmentedButton(
        width=page.width,height=50,
        selected_index=0,
        on_change=definir_tema,thumb_color=ft.Colors.BLUE_700,
        controls=[
            ft.Text("Auto",color=ft.Colors.WHITE,size=15),
            ft.Text("Escuro",color=ft.Colors.WHITE,size=15),
            ft.Text("Claro",color=ft.Colors.WHITE,size=15),
        ],
    )
    bright_options.selected_index = int(ferramentas.ler_arquivo("bright_mode.txt", "0"))
    

    # Tratamento do token da API Gemini REST
    if ferramentas.arquivo_existe("token_ia.txt"):token = ferramentas.ler_arquivo("token_ia.txt")
    else:token = None
    token_ia = ft.TextField(hint_text=f'Token da API Gemini', label_style=ft.TextStyle(color=ft.Colors.PRIMARY, size=16, weight=ft.FontWeight.W_500),
                            value=token, bgcolor=ft.Colors.SURFACE_CONTAINER,
                            width=page.width, height=50,
                            password=True, can_reveal_password=True,
                            border_radius=32,
                            focused_border_color=ft.Colors.TRANSPARENT,border_color=ft.Colors.TRANSPARENT,
                            on_submit=lambda e: ferramentas.criar_arquivo("token_ia.txt", token_ia.value.strip())
                            )
 
    #construção da página
    

    def sair(e):
        def excluir_dados(e):
            from pathlib import Path

            diretorio = Path(ferramentas._Pasta_Global)

            for arquivo in diretorio.iterdir():
                if arquivo.is_file():
                    print(arquivo.name)
                    os.remove(arquivo)
            page.show_dialog(ft.SnackBar(ft.Text("Dados excluídos com sucesso!"), open=True, bgcolor=ft.Colors.GREEN))
            dialogo.open = False
            page.go('/login')
            page.update()

        # Configuração do pop-up
        dialogo=ferramentas.dialog(
            titulo='Excluir histórico',
            icone_d=ft.Icons.DELETE,
            icone_e=ft.Icons.INFO,
            funcao_btn=excluir_dados,
            texto_btn='Excluir',
            page=page,
            conteudo=[
                ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                        ft.Icon(icon=ft.Icons.DELETE_FOREVER_ROUNDED,color=ft.Colors.RED,size=130),
                    ]),
                ft.Text('Você tem certeza que apagar seus dados?',size=15,weight=ft.FontWeight.BOLD),
                ]
            )
        page.show_dialog(dialogo)
        page.update()



    page.views.append(
        ft.View(
            route='/configuracoes',
            controls=[
                ferramentas.header(titulo='Configurações',icone=ft.Icons.SETTINGS,page=page),
                ft.Column(expand=True,spacing=10,controls=[
                bright_options,
                token_ia,

                ft.ElevatedButton(
                    content=ft.Row(
                        margin=ft.Margin.only(left=1,right=1),
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Icon(icon=ft.Icons.COLOR_LENS_ROUNDED,color=ferramentas.brightness_text(page)),
                            ft.Text('Tema',size=16,expand=3,color=ferramentas.brightness_text(page)),
                            ft.Icon(icon=ft.Icons.ARROW_FORWARD_IOS_ROUNDED,color=ferramentas.brightness_text(page)),
                        ]
                    ),
                    width=page.width,
                    on_click=color_config,
                    height=50
                ),
                ft.ElevatedButton(
                    content=ft.Row(
                        margin=ft.Margin.only(left=1,right=1),
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Icon(icon=ft.Icons.INFO_ROUNDED,color=ferramentas.brightness_text(page)),
                            ft.Text('Editar dados',size=18,expand=3,color=ferramentas.brightness_text(page)),
                            ft.Icon(icon=ft.Icons.ARROW_FORWARD_IOS_ROUNDED,color=ferramentas.brightness_text(page)),
                        ]
                    ),
                    width=page.width,on_click=editar_dados,
                    height=50
                ),
                ft.ElevatedButton(
                    content=ft.Row(
                        margin=ft.Margin.only(left=1,right=1),
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Icon(icon=ft.Icons.CODE_ROUNDED,color=ferramentas.brightness_text(page)),
                            ft.Text('Conferir logs',size=18,expand=3,color=ferramentas.brightness_text(page)),
                            ft.Icon(icon=ft.Icons.ARROW_FORWARD_IOS_ROUNDED,color=ferramentas.brightness_text(page)),
                        ]
                    ),
                    width=page.width,
                    on_click=lambda _: page.go('/configuracoes/logs'),
                    height=50),

                ft.Placeholder(expand=True, color=ft.Colors.TRANSPARENT),
                ft.ElevatedButton(
                    content=ft.Row(
                        margin=ft.Margin.only(left=1,right=1),
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Icon(icon=ft.Icons.LOGOUT_ROUNDED,color=ferramentas.brightness_text(page)),
                            ft.Text('Sair',size=18,expand=3,color=ferramentas.brightness_text(page)),
                            ft.Icon(icon=ft.Icons.ARROW_FORWARD_IOS_ROUNDED,color=ferramentas.brightness_text(page)),
                        ]
                    ),
                    width=page.width,
                    on_click=lambda e: sair(e),
                    height=50,
                    bgcolor=ft.Colors.RED
                        ),
                    ]
                )
            ]

        )
    )
    page.update()
