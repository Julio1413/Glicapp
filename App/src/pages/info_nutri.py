import flet as ft
import requests, random, time, json, datetime, copy
from pages import ferramentas, home

API_URL = "https://world.openfoodfacts.org/cgi/search.pl"


def _salvar_refeicoes(refeicoes):
    ferramentas.criar_arquivo("refeicoes.json", json.dumps(refeicoes, indent=4), metodo='w')


def remover_refeicao(e, refeicao, carregar_historico):
    if ferramentas.arquivo_existe("refeicoes.json"):
        refeicoes = json.loads(ferramentas.ler_arquivo("refeicoes.json"))
    else:
        refeicoes = []

    try:
        refeicoes.remove(refeicao)
    except ValueError:
        return

    _salvar_refeicoes(refeicoes)
    carregar_historico()


def duplicar_refeicao(e, refeicao, carregar_historico):
    if ferramentas.arquivo_existe("refeicoes.json"):
        refeicoes = json.loads(ferramentas.ler_arquivo("refeicoes.json"))
    else:
        refeicoes = []

    refeicao_duplicada = copy.deepcopy(refeicao)
    refeicao_duplicada['data'] = datetime.datetime.now().strftime("%Y/%m/%d às %H:%M:%S")
    refeicoes.append(refeicao_duplicada)
    _salvar_refeicoes(refeicoes)
    carregar_historico()


def historico_refeicoes(page):
    historico_tela = ferramentas.container(scroll=ft.ScrollMode.ADAPTIVE, page=page, controles=[])

    def carregar_historico():
        historico_tela.content.controls.clear()
        if ferramentas.arquivo_existe("refeicoes.json"):
            refeicoes = json.loads(ferramentas.ler_arquivo("refeicoes.json"))
        else:
            refeicoes = []

        for refeicao in refeicoes:
            alimentos = []
            for alimento in refeicao['alimentos']:
                alimentos.append(
                    ft.Column(
                        spacing=1,
                        controls=[
                            ft.Divider(),
                            ft.Text(f"Nome: {alimento['nome']}", selectable=True),
                            ft.Text(f"Marca: {alimento['marca']}", selectable=True),
                            ft.Text(f"Quantidade: {alimento['quantidade']}", selectable=True),
                            ft.Text(f"Carboidratos: {alimento['carboidratos']}", selectable=True),
                            ft.Text(f"Proteínas: {alimento['proteinas']}", selectable=True),
                            ft.Text(f"Gorduras: {alimento['gorduras']}", selectable=True),
                        ],
                    )
                )

            historico_tela.content.controls.append(
                ft.Container(
                    bgcolor=ft.Colors.TRANSPARENT,
                    width=page.width,
                    border_radius=32,
                    border=ft.Border.all(1, ft.Colors.BLACK_87),
                    padding=10,
                    content=ft.Column(
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                        ft.Text(f"Data: {refeicao['data']}", selectable=True, weight=ft.FontWeight.BOLD),
                                        ft.IconButton(icon=ft.Icons.FASTFOOD_ROUNDED, icon_color=ferramentas.brightness_text(page=page), icon_size=30),
                                ]
                            ),
                            ft.Column(controls=alimentos, spacing=2, scroll=ft.ScrollMode.AUTO),
                            ft.Row(
                                controls=[
                                    ft.ElevatedButton(
                                        "Remover",
                                        on_click=lambda e, r=refeicao: remover_refeicao(e, r, carregar_historico),
                                        icon=ft.Icons.DELETE_ROUNDED,bgcolor=ft.Colors.RED,
                                        expand=True,style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=22))
                                    ),
                                    ft.ElevatedButton(
                                        "Duplicar",
                                        on_click=lambda e, r=refeicao: duplicar_refeicao(e, r, carregar_historico),
                                        icon=ft.Icons.CONTENT_COPY_ROUNDED,
                                        expand=True,style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=22))
                                    ),
                                ],
                            ),
                        ]
                    ),
                )
            )
        page.update()

    carregar_historico()
    page.views.append(
        ft.View(
            route='/alimentos/historico_refeicoes',
            controls=[
                ferramentas.header(titulo="Histórico de refeições", icone=ft.Icons.HISTORY_ROUNDED, page=page, destino='/alimentos'),
                historico_tela,
            ],
        )
    )


def info_nutri(page):
    refeicao_adicionada = []

    if ferramentas.arquivo_existe("refeicoes.json"):
        refeicoes = json.loads(ferramentas.ler_arquivo("refeicoes.json"))
    else:
        refeicoes = []
        ferramentas.criar_arquivo("refeicoes.json", json.dumps(refeicoes, indent=4), metodo='w')

    historico_tela = ft.Container(
        bgcolor=ft.Colors.TRANSPARENT,
        border_radius=32,
        padding=0,
        expand=True,
        width=page.width,
        content=ft.Column(controls=[], scroll=ft.ScrollMode.AUTO),
    )

    resultados = ft.Container(
        bgcolor=ft.Colors.TRANSPARENT,
        border_radius=32,
        border=ft.Border.all(1, ft.Colors.BLACK_87),
        padding=10,
        expand=True,
        width=page.width,
        content=ft.Column(controls=[], spacing=2, scroll=ft.ScrollMode.AUTO),
    )

    def carregar_historico():
        nonlocal refeicoes
        if ferramentas.arquivo_existe("refeicoes.json"):
            refeicoes = json.loads(ferramentas.ler_arquivo("refeicoes.json"))
        else:
            refeicoes = []
        historico_tela.content.controls.clear()
        for refeicao in refeicoes:
            alimentos = [
                ft.Column(
                    spacing=1,
                    controls=[
                        ft.Divider(),
                        ft.Text(f"Nome: {alimento['nome']}", selectable=True),
                        ft.Text(f"Marca: {alimento['marca']}", selectable=True),
                        ft.Text(f"Quantidade: {alimento['quantidade']}", selectable=True),
                        ft.Text(f"Carboidratos: {alimento['carboidratos']}", selectable=True),
                        ft.Text(f"Proteínas: {alimento['proteinas']}", selectable=True),
                        ft.Text(f"Gorduras: {alimento['gorduras']}", selectable=True),
                    ],
                )
                for alimento in refeicao['alimentos']
            ]
            historico_tela.content.controls.append(
                ft.Container(
                    bgcolor=ft.Colors.TRANSPARENT,
                    width=page.width,
                    border_radius=32,
                    border=ft.Border.all(1, ft.Colors.BLACK_87),
                    padding=10,
                    content=ft.Column(
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        f"Data: {refeicao['data']}",
                                        selectable=True,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Icon(
                                        icon=ft.Icons.FASTFOOD_ROUNDED,
                                        color=ferramentas.brightness_text(page),
                                        size=30,
                                    ),
                                ],
                            ),
                            ft.Column(controls=alimentos, spacing=2, scroll=ft.ScrollMode.AUTO),
                            ft.Row(
                                controls=[
                                    ft.ElevatedButton(
                                        "Remover",
                                        on_click=lambda e, r=refeicao: remover_refeicao(
                                            e, r, carregar_historico
                                        ),
                                        icon=ft.Icons.DELETE_ROUNDED,
                                        bgcolor=ft.Colors.RED,
                                        expand=True,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(radius=22)
                                        ),
                                    ),
                                    ft.ElevatedButton(
                                        "Duplicar",
                                        on_click=lambda e, r=refeicao: duplicar_refeicao(
                                            e, r, carregar_historico
                                        ),
                                        icon=ft.Icons.CONTENT_COPY_ROUNDED,
                                        expand=True,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(radius=22)
                                        ),
                                    ),
                                ],
                            ),
                        ]
                    ),
                )
            )
        page.update()


    def adicionar_refeicao():

        if refeicao_adicionada:

            refeicoes.append(
                {
                    'data': datetime.datetime.now().strftime("%Y/%m/%d às %H:%M:%S"),
                    'alimentos':refeicao_adicionada
                }
            )

            ferramentas.criar_arquivo("refeicoes.json", json.dumps(refeicoes, indent=4), metodo='w')
            refeicao_adicionada.clear()
            carregar_historico()
            page.show_dialog(ft.SnackBar(ft.Text("Refeição adicionada ao histórico."), open=True, bgcolor=ft.Colors.GREEN))
            resultados.content.controls.clear()
            page.update()
        else:
            page.show_dialog(ft.SnackBar(ft.Text("Nenhuma refeição para adicionar."), open=True, bgcolor=ft.Colors.RED))



    page.on_view_pop = lambda _: home.inicial(page) 
    progress_bar = ft.ProgressBar(visible=False,bgcolor=ft.Colors.BLUE)
    
     # Inputs
    input_alimento = ft.TextField(label="Nome do alimento",keyboard_type=ft.KeyboardType.TEXT,border_radius=32,expand=3, on_submit=lambda e: pesquisar(e))
    input_quantidade = ft.TextField(label="Quantidade (g)", value="100", keyboard_type=ft.KeyboardType.NUMBER,border_radius=32,width=page.width)


    # Container estilo histórico para exibir resultados

    atribuicao = ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
            ft.Text(
            "Dados fornecidos por Open Food Facts — base aberta e colaborativa.\n"
            "Licença Open Database License (ODbL).\n"
            "https://world.openfoodfacts.org",
            size=5,
            italic=True,
            color=ft.Colors.GREY_600,
            text_align=ft.TextAlign.CENTER,
        )

    ])

    
    def view_pop(e):
        progress_bar.visible = True
        page.update()


    def pesquisar(e):
        view_pop(None)
        page.update()
        nome = input_alimento.value.strip()
        page.update()
        try:
            quantidade = float(input_quantidade.value)
            if quantidade <= 0:
                raise ValueError()
        except ValueError:
            quantidade = 100.0  # padrão

        # limpar resultados (conteúdo do Column)
        resultados.content.controls.clear()

        if not nome:
            page.show_dialog(ft.SnackBar(ft.Text("Por favor, insira o nome do alimento."), open=True, bgcolor=ft.Colors.RED))
            progress_bar.visible= False
            input_alimento.value=''
            page.update()
            return

        params = {
            "search_terms": nome,
            "search_simple": 1,
            "action": "process",
            "json": 1,
            "page_size": 10,
        }
    
        try:
            r = requests.get(API_URL, params=params, timeout=10,headers={"User-Agent": f'{random.randint(1000,999999999999999999999)}'})
            r.raise_for_status()
            data = r.json()
        except Exception as err:
            page.show_dialog(ft.SnackBar(ft.Text(f"Erro ao consultar a API: {err}"), open=True, bgcolor=ft.Colors.RED))
            progress_bar.visible= False
            input_alimento.value=''
            page.update()
            return

        produtos = data.get("products", [])
        if not produtos:
            page.show_dialog(ft.SnackBar(ft.Text("Nenhum alimento encontrado."), open=True, bgcolor=ft.Colors.RED))
            progress_bar.visible= False
            input_alimento.value=''
            page.update()
            return

        for p in produtos:
            nome_prod = p.get("product_name", "Nome indisponível")
            marca = p.get("brands", "Marca indisponível")
            nutr = p.get("nutriments", {})

            energia_100g = nutr.get("energy-kcal_100g") or nutr.get("energy_100g") or 0
            carbo_100g = nutr.get("carbohydrates_100g") or 0
            proteina_100g = nutr.get("proteins_100g") or 0
            gordura_100g = nutr.get("fat_100g") or 0

            fator = quantidade / 100

            energia = f"{energia_100g * fator:.2f} kcal" if energia_100g else "N/D"
            carbo = f"{carbo_100g * fator:.2f} g" if carbo_100g else "N/D"
            proteina = f"{proteina_100g * fator:.2f} g" if proteina_100g else "N/D"
            gordura = f"{gordura_100g * fator:.2f} g" if gordura_100g else "N/D"

            def adicionar_refeicao_produto(e, nome_prod=nome_prod, marca=marca, carbo=carbo, proteina=proteina, gordura=gordura):
                refeicao_adicionada.append({
                    "nome": nome_prod,
                    "marca": marca,
                    "quantidade": f'{int(input_quantidade.value)}.00 g',
                    "carboidratos": carbo,
                    "proteinas": proteina,
                    "gorduras": gordura,
                    "data": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                e.control.disabled = True
                e.control.update()
                page.show_dialog(ft.SnackBar(ft.Text(f"{nome_prod} adicionado à refeição."), open=True, bgcolor=ft.Colors.GREEN))

            resultados.content.controls.append(
                ft.Container(
                    bgcolor=ft.Colors.TRANSPARENT,
                    width=page.width,
                    border_radius=15,
                    margin=ft.Margin.only(bottom=10),
                    padding=ft.Padding.all(10),
                    content=ft.Column(spacing=2, controls=[
                        ft.Text(f"{nome_prod}", selectable=True, weight=ft.FontWeight.BOLD,size=15),
                        ft.Text(f"Marca: {marca}", selectable=True),
                        ft.Text(f'Energia: {energia}', selectable=True),
                        ft.Text(f'Carboidratos: {carbo}', selectable=True),
                        ft.Text(f'Proteínas: {proteina}', selectable=True),
                        ft.Text(f'Gorduras: {gordura}', selectable=True),
                        ft.ElevatedButton("Adicionar à refeição", on_click=adicionar_refeicao_produto,icon=ft.Icons.ADD,width=page.width),
                        ft.Divider(),
                    ])
                )
            )
        progress_bar.visible= False
        input_alimento.value=''
        page.update()


    busca_tela = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
        controls=[
            progress_bar,
            ft.Placeholder(color=ft.Colors.TRANSPARENT,height=5),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    input_alimento,
                    ft.IconButton(
                        icon=ft.Icons.SEARCH_ROUNDED,
                        on_click=pesquisar,
                        tooltip="Pesquisar",
                        icon_color=ferramentas.brightness_text(page),
                        bgcolor=page.views[-1].bgcolor,
                        icon_size=30
                    ),
                ],
            ),
            input_quantidade,
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.ElevatedButton(
                        "Salvar refeição",
                        icon=ft.Icons.SAVE_ROUNDED,
                        height=50,
                        on_click=lambda e: adicionar_refeicao(),
                        expand=True,
                    ),
                ],
            ),
            resultados,
            atribuicao,
        ],
    )

    abas = ft.Tabs(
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
                                            ft.Icon(icon=ft.Icons.SEARCH_ROUNDED, size=20),
                                            ft.Text("Buscar", size=13),
                                        ],
                                    )
                                ),
                                ft.Tab(
                                    label=ft.Row(
                                        margin=-5,
                                        spacing=3,
                                        controls=[
                                            ft.Icon(icon=ft.Icons.HISTORY_ROUNDED, size=20),
                                            ft.Text("Histórico", size=13),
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
                            content=busca_tela,
                        ),
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.START,
                                controls=[historico_tela],
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    carregar_historico()
    page.views.append(
        ft.View(
            route='/alimentos',
            controls=[
                ferramentas.header(
                    titulo="Buscar alimentos",
                    icone=ft.Icons.EMOJI_FOOD_BEVERAGE_ROUNDED,
                    page=page,
                ),
                ferramentas.container(page=page, controles=[abas]),
            ],
        )
    )
    
    page.update()