import flet as ft
import requests
from pages import ferramentas, brightness, home, pasta_global

API_URL = "https://world.openfoodfacts.org/cgi/search.pl"
pasta_global = pasta_global.pasta_global()
def info_nutri(page):
    page.clean()
    progress_bar = ft.ProgressBar(visible=False,bgcolor=ft.Colors.BLUE)
    page.add(ft.Container(
        margin=ft.margin.only(top=30),
        content=ft.Container(
            padding=ft.padding.only(left=ferramentas.padding(), right=ferramentas.padding()),
            border_radius=ft.border_radius.all(20),
            content=ft.Row(
                controls=[
                    ft.IconButton(icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,on_click=lambda _:home.inicial(page),icon_color=ft.Colors.WHITE),
                    ft.Text(value="Buscar alimentos",size=20, weight=ft.FontWeight.BOLD,color=ft.Colors.WHITE),
                    ft.Icon(name=ft.Icons.FASTFOOD_ROUNDED,color=ft.Colors.WHITE,size=30),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            height=50,
            alignment=ft.alignment.center,
        ),
    ),
      ft.Text(f'\n',size=5)       
             )
    
     # Inputs
    input_alimento = ft.TextField(label="Nome do alimento",keyboard_type=ft.KeyboardType.TEXT)
    input_quantidade = ft.TextField(label="Quantidade (g)", value="100", keyboard_type=ft.KeyboardType.NUMBER)

    btn_pesquisar = ft.ElevatedButton(text="Pesquisar",icon=ft.Icons.SEARCH_ROUNDED)

    resultados = ft.ListView(expand=True, spacing=8, padding=10, auto_scroll=False)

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
    def pesquisar(e):
        progress_bar.visible = True
        nome = input_alimento.value.strip()
        page.update()
        try:
            quantidade = float(input_quantidade.value)
            if quantidade <= 0:
                raise ValueError()
        except ValueError:
            quantidade = 100.0  # padrão

        resultados.controls.clear()

        if not nome:
            resultados.controls.append(
                ft.Text("Por favor, insira o nome do alimento.", color=ft.Colors.RED)
            )
            progress_bar.visible= False
            input_alimento.value=''
            page.update()
            return

        params = {
            "search_terms": nome,
            "search_simple": 1,
            "action": "process",
            "json": 1,
            "page_size": 20,
        }

        try:
            r = requests.get(API_URL, params=params, timeout=10)
            r.raise_for_status()
            data = r.json()
        except Exception as err:
            resultados.controls.append(
                ft.Text(f"Erro ao consultar a API: {err}", color=ft.Colors.RED)
            )
            progress_bar.visible= False
            input_alimento.value=''
            page.update()
            return

        produtos = data.get("products", [])
        if not produtos:
            resultados.controls.append(
                ft.Text("Nenhum resultado encontrado.", color=ft.Colors.RED)
            )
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

            item_text = (
                f"{nome_prod} - {marca}\n"
                f"  Energia: {energia} | Carboidratos: {carbo} | Proteínas: {proteina} | Gorduras: {gordura}"
            )


            resultados.controls.append(
                ft.Container(opacity=0.5,
                    content=ft.Text(item_text, size=12,selectable=True,color=brightness.brightness_text(page)),
                    padding=ft.padding.all(6),
                    bgcolor=ft.Colors.GREY,
                    border_radius=ft.border_radius.all(8),
                )
            )
        progress_bar.visible= False
        input_alimento.value=''
        page.update()

    btn_pesquisar.on_click = pesquisar

    # Layout principal
    container_color = brightness.brightness(page)
    page.add(
        ft.Container(
            expand=True,
            margin=ft.margin.all(-10),
            padding=ft.padding.all(17),
            border_radius=ft.border_radius.only(top_left=35, top_right=35),
            bgcolor=container_color,
            alignment=ft.alignment.center,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    progress_bar,
                    input_alimento,
                    input_quantidade,
                    btn_pesquisar,
                    resultados,
                    atribuicao,
                ]
            )
        )
    )
    
    page.update()