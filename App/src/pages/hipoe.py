import flet as ft
import os,json
import datetime as dt
from pages import ferramentas

def informacoes(page):
    def info_bloco(titulo, texto):
        return ft.Container(
            bgcolor=ft.Colors.TRANSPARENT,
            border_radius=32,
            border=ft.Border.all(1, ft.Colors.BLACK_87),
            padding=10,
            content=ft.Column(
                controls=[
                    ft.Text(titulo, size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(texto, size=15),
                ]
            )
        )


    page.views.append(
        ft.View(
            route='/extremos/informacoes',
            controls=[
                ferramentas.header(titulo="Informações do Glicapp",icone=ft.Icons.INFO,destino='/extremos',page=page),
                ferramentas.container(
                    page=page,
                    scroll='auto',
                    controles=[
                        info_bloco("Hipoglicemia", "É quando a glicose no sangue está baixa, geralmente abaixo de 70 mg/dL. Pode causar tremores, suor, fome, tontura, fraqueza, confusão e dificuldade de concentração. É importante reconhecer os sinais e seguir o plano de tratamento orientado pela equipe de saúde."),
                        info_bloco("Hiperglicemia", "É quando a glicose no sangue está alta. Pode causar muita sede, vontade frequente de urinar, cansaço e visão embaçada. Quando permanece muito elevada ou vem acompanhada de sintomas importantes, é necessário ter atenção e seguir as orientações de tratamento."),
                        info_bloco("No Glicapp", "A aba Extremos de Glicemia ajuda a identificar registros de glicose muito baixos ou muito altos, facilitando o acompanhamento das variações e a percepção de padrões ao longo do tempo.\n\n⚠️ Importante: os valores exibidos pelo Glicapp são para acompanhamento e não substituem as orientações da equipe de saúde."),
                    ]
                )
            ]
        )
    )


def hipoe(page):
    if ferramentas.arquivo_existe("historico_extremos.json"):
        historico_variavel = json.loads(ferramentas.ler_arquivo("historico_extremos.json"))
    else:
        historico_variavel = []
        ferramentas.criar_arquivo("historico_extremos.json", json.dumps(historico_variavel, indent=4), metodo='w')

    historico_tela = ft.Container(
        bgcolor=ft.Colors.TRANSPARENT,
        border_radius=32,
        border=ft.Border.all(1, ft.Colors.BLACK_87),
        padding=10,
        expand=True,
        width=page.width,
        content=ft.Column(controls=[], spacing=2, scroll=ft.ScrollMode.AUTO),
    )

    def carregar_historico():
        nonlocal historico_variavel
        if ferramentas.arquivo_existe("historico_extremos.json"):
            historico_variavel = json.loads(ferramentas.ler_arquivo("historico_extremos.json"))

        historico_tela.content.controls.clear()
        for registro in historico_variavel:
            historico_tela.content.controls.append(
                ft.Container(
                    bgcolor=ft.Colors.TRANSPARENT,
                    width=page.width,
                    border_radius=15,
                    margin=ft.Margin.only(bottom=10),
                    padding=ft.Padding.all(10),
                    content=ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(
                                f"{registro['data'].strip()}",
                                selectable=True,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(f"Taxa: {registro['taxa']} mg/dL", selectable=True),
                            ft.Text(f"Observação: {registro['observação']}", selectable=True),
                            ft.Divider(),
                        ],
                    )
                )
            )
        page.update()

    carregar_historico()

    def excluir_historico_hipoe(_):
        def confirmar_exclusao_hipoe(_):
            if ferramentas.arquivo_existe("historico_extremos.json"):
                ferramentas.deletar_arquivo("historico_extremos.json")
            historico_variavel.clear()
            ferramentas.criar_arquivo("historico_extremos.json", json.dumps(historico_variavel, indent=4), metodo='w')
            carregar_historico()
            page.show_dialog(ft.SnackBar(content=ft.Text("Histórico excluído com sucesso!"), bgcolor=ft.Colors.GREEN))
            dialogo.open = False
            page.update()
        dialogo = ferramentas.dialog(
            page=page,
            titulo='Excluir histórico',
            icone_d=ft.Icons.DELETE,
            icone_e=ft.Icons.INFO,
            funcao_btn=confirmar_exclusao_hipoe,
            texto_btn='Excluir',
            conteudo=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            icon=ft.Icons.DELETE_FOREVER_ROUNDED,
                            color=ft.Colors.RED,
                            size=130,
                        ),
                    ],
                ),
                ft.Text(
                    "Tem certeza que deseja excluir o histórico?",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                ),
            ],
        )
        if ferramentas.arquivo_existe("historico_extremos.json"):
            page.show_dialog(dialogo)
        else:
            page.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Histórico não encontrado ou excluído!"),
                    bgcolor=ft.Colors.RED,
                )
            )

    def registro_hipoe(_):
        data = dt.datetime.now().strftime("Dia %d/%m, às %H:%M:\n")
        taxa = taxa_hipoe.value.strip()
        observacao = obs.value.strip()
        if taxa and observacao:  # Apenas salva se houver dados
            registro = {
                "data": data,
                "taxa": taxa,
                "observação": observacao
            }
            historico_variavel.append(registro)
            ferramentas.criar_arquivo("historico_extremos.json", json.dumps(historico_variavel, indent=4), metodo='w')
            taxa_hipoe.value = ""
            obs.value = ""
            carregar_historico()
        else:
            page.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Por favor, preencha ambos os campos!"),
                    bgcolor=ft.Colors.RED,
                )
            )
            page.update()

    taxa_hipoe = ft.TextField(
        label="Taxa (mg/dL)",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=page.width,
        border_radius=32,
    )
    obs = ft.TextField(
        label="Observação",
        width=page.width,
        border_radius=32,
        keyboard_type=ft.KeyboardType.TEXT,
    )

    extremos_tela = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
        controls=[
            ft.Column(controls=[taxa_hipoe, obs]),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.ElevatedButton(
                        style=ft.ButtonStyle(bgcolor=getattr(ft.Colors, ferramentas.ler_arquivo("page_bgcolor.txt").strip(), ft.Colors.BLACK)),
                        content=ft.Row(
                            margin=ft.Margin.only(left=1,right=1),
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Icon(icon=ft.Icons.SAVE,color=ferramentas.brightness_text(page),size=25),
                                ft.Text('Salvar',size=17,expand=3,color=ferramentas.brightness_text(page), text_align=ft.TextAlign.CENTER),
                            ]
                        ),
                        on_click=registro_hipoe,
                        height=50,
                        expand=True,
                    ),
                    ft.ElevatedButton(
                        style=ft.ButtonStyle(bgcolor=getattr(ft.Colors, ferramentas.ler_arquivo("page_bgcolor.txt").strip(), ft.Colors.BLACK)),
                        content=ft.Row(
                            margin=ft.Margin.only(left=1,right=1),
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Icon(icon=ft.Icons.DELETE,color=ferramentas.brightness_text(page),size=25),
                                ft.Text('Excluir histórico',size=17,expand=3,color=ferramentas.brightness_text(page), text_align=ft.TextAlign.CENTER),
                            ]
                        ),
                        on_click=excluir_historico_hipoe,
                        height=50,
                        expand=True,
                    ),
                ],
            ),
            historico_tela,
        ],
    )

    informacoes_tela = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        alignment=ft.MainAxisAlignment.START,
        controls=[
            ft.Container(
                bgcolor=ft.Colors.TRANSPARENT,
                border_radius=32,
                border=ft.Border.all(1, ft.Colors.BLACK_87),
                padding=10,
                content=ft.Column(
                    controls=[
                        ft.Text("Hipoglicemia", size=20, weight=ft.FontWeight.BOLD),
                        ft.Text(
                            "É quando a glicose no sangue está baixa, geralmente abaixo de 70 mg/dL. "
                            "Pode causar tremores, suor, fome, tontura, fraqueza, confusão e dificuldade "
                            "de concentração. É importante reconhecer os sinais e seguir o plano de "
                            "tratamento orientado pela equipe de saúde.",
                            size=15,
                        ),
                    ]
                ),
            ),
            ft.Container(
                bgcolor=ft.Colors.TRANSPARENT,
                border_radius=32,
                border=ft.Border.all(1, ft.Colors.BLACK_87),
                padding=10,
                content=ft.Column(
                    controls=[
                        ft.Text("Hiperglicemia", size=20, weight=ft.FontWeight.BOLD),
                        ft.Text(
                            "É quando a glicose no sangue está alta. Pode causar muita sede, vontade "
                            "frequente de urinar, cansaço e visão embaçada. Quando permanece muito elevada "
                            "ou vem acompanhada de sintomas importantes, é necessário ter atenção e seguir "
                            "as orientações de tratamento.",
                            size=15,
                        ),
                    ]
                ),
            ),
            ft.Container(
                bgcolor=ft.Colors.TRANSPARENT,
                border_radius=32,
                border=ft.Border.all(1, ft.Colors.BLACK_87),
                padding=10,
                content=ft.Column(
                    controls=[
                        ft.Text("No Glicapp", size=20, weight=ft.FontWeight.BOLD),
                        ft.Text(
                            "A aba Extremos de Glicemia ajuda a identificar registros de glicose muito "
                            "baixos ou muito altos, facilitando o acompanhamento das variações e a percepção "
                            "de padrões ao longo do tempo.\n\n"
                            "⚠️ Importante: os valores exibidos pelo Glicapp são para acompanhamento e não "
                            "substituem as orientações da equipe de saúde.",
                            size=15,
                        ),
                    ]
                ),
            ),
        ],
    )

    page.views.append(
        ft.View(
            route='/extremos',
            controls=[
                ferramentas.header(
                    titulo='Extremos de glicemia',
                    icone=ft.Icons.LOCAL_FIRE_DEPARTMENT,
                    page=page,
                ),
                ferramentas.container(
                    page=page,
                    controles=[
                        ft.Tabs(
                            width=page.width,
                            length=2,
                            selected_index=0,
                            expand=True,
                            content=ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                width=page.width,
                                expand=True,
                                controls=[
                                    ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        controls=[
                                            ft.TabBar(
                                                splash_border_radius=32,
                                                indicator_color=ferramentas.brightness_text(page),
                                                label_color=ferramentas.brightness_text(page),
                                                width=page.width,
                                                divider_color=ft.Colors.TRANSPARENT,
                                                tabs=[
                                                    ft.Tab(
                                                        label=ft.Row(
                                                            margin=-5,
                                                            spacing=3,
                                                            controls=[
                                                                ft.Icon(
                                                                    icon=ft.Icons.LOCAL_FIRE_DEPARTMENT,
                                                                    size=20,
                                                                ),
                                                                ft.Text("Extremos", size=13),
                                                            ],
                                                        )
                                                    ),
                                                    ft.Tab(
                                                        label=ft.Row(
                                                            margin=-5,
                                                            spacing=3,
                                                            controls=[
                                                                ft.Icon(
                                                                    icon=ft.Icons.INFO_ROUNDED,
                                                                    size=20,
                                                                ),
                                                                ft.Text("Informações", size=13),
                                                            ],
                                                        )
                                                    ),
                                                ],
                                            ),
                                        ],
                                    ),
                                    ft.TabBarView(
                                        expand=True,
                                        controls=[
                                            ft.Container(
                                                alignment=ft.Alignment.CENTER,
                                                content=extremos_tela,
                                            ),
                                            ft.Container(
                                                alignment=ft.Alignment.CENTER,
                                                content=informacoes_tela,
                                            ),
                                        ],
                                    ),
                                ],
                            ),
                        )
                    ],
                ),
            ]
        )
    )
    page.update()
