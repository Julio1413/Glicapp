import flet as ft
import requests, random, time
from pages import ferramentas, home
import json

API_URL = "https://world.openfoodfacts.org/cgi/search.pl"
def info_nutri(page):


    if ferramentas.arquivo_existe("refeicoes.json"):
        refeicoes = json.loads(ferramentas.ler_arquivo("refeicoes.json")) 
    else:
        refeicoes = []
        ferramentas.criar_arquivo("refeicoes.json", json.dumps(refeicoes, indent=4), metodo='w')




    page.on_view_pop = lambda _: home.inicial(page) 
    progress_bar = ft.ProgressBar(visible=False,bgcolor=ft.Colors.BLUE)
    
     # Inputs
    input_alimento = ft.TextField(label="Nome do alimento",keyboard_type=ft.KeyboardType.TEXT,border_radius=32,width=page.width*0.78, on_submit=lambda e: pesquisar(e))
    input_quantidade = ft.TextField(label="Quantidade (g)", value="100", keyboard_type=ft.KeyboardType.NUMBER,border_radius=32,width=page.width)


    # Container estilo histórico para exibir resultados
    resultados = ft.Container(
        bgcolor=ft.Colors.TRANSPARENT,
        border_radius=32,
        border=ft.Border.all(1, ft.Colors.BLACK_87),
        padding=10,
        expand=True,
        width=page.width,
        content=ft.Column(controls=[], spacing=2, scroll=ft.ScrollMode.AUTO),
    )

    atribuicao = ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[
            ft.Text(
            "Dados fornecidos por Open Food Facts — base aberta e colaborativa.\n"
            "Licença Open Database License (ODbL).\n"
            "https://world.openfoodfacts.org",
            size=7,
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
                        ft.Divider(),
                    ])
                )
            )
        progress_bar.visible= False
        input_alimento.value=''
        page.update()


    page.views.append(
        ft.View(
            route='/alimentos',
            controls=[
                ferramentas.header(titulo="Buscar alimentos",icone=ft.Icons.EMOJI_FOOD_BEVERAGE_ROUNDED,page=page),
                ferramentas.container(page=page,controles=[
                progress_bar,
                ft.Row(
                    spacing=1,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        input_alimento,
                        ft.IconButton(icon=ft.Icons.SEARCH_ROUNDED, on_click=pesquisar,tooltip="Pesquisar",icon_color=ferramentas.brightness(page),bgcolor=page.views[-1].bgcolor,icon_size=30),
                    ]
                ),
                input_quantidade,
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.ElevatedButton('Histórico de refeições',icon=ft.Icons.HISTORY_ROUNDED)
                    ]
                ),
                resultados,
                atribuicao,
            ])
            ]
        )
    )
    
    page.update()