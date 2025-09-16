from flet import Page, Text, ProgressBar, Colors, ThemeMode, Icons, Column, MainAxisAlignment, ElevatedButton, ButtonStyle, RoundedRectangleBorder, GridView, ScrollMode, Container, Row, Icon, TextAlign, Brightness, TextField, KeyboardType, ListView, padding, border_radius
import requests
from pages import ferramentas, home

API_URL = "https://world.openfoodfacts.org/cgi/search.pl"
def info_nutri(page):
    page.clean()
    progress_bar = ProgressBar(visible=False,bgcolor=Colors.BLUE)
    page.add(ferramentas.header(titulo="Buscar alimentos",icone=Icons.EMOJI_FOOD_BEVERAGE_ROUNDED,page=page))
    
     # Inputs
    input_alimento = TextField(label="Nome do alimento",keyboard_type=KeyboardType.TEXT)
    input_quantidade = TextField(label="Quantidade (g)", value="100", keyboard_type=KeyboardType.NUMBER)

    btn_pesquisar = ElevatedButton(text="Pesquisar",icon=Icons.SEARCH_ROUNDED)

    resultados = ListView(expand=True, spacing=8, padding=10, auto_scroll=False)

    atribuicao = Row(alignment=MainAxisAlignment.CENTER, controls=[
            Text(
            "Dados fornecidos por Open Food Facts — base aberta e colaborativa.\n"
            "Licença Open Database License (ODbL).\n"
            "https://world.openfoodfacts.org",
            size=7,
            italic=True,
            color=Colors.GREY_600,
            text_align=TextAlign.CENTER,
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
                Text("Por favor, insira o nome do alimento.", color=Colors.RED)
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
                Text(f"Erro ao consultar a API: {err}", color=Colors.RED)
            )
            progress_bar.visible= False
            input_alimento.value=''
            page.update()
            return

        produtos = data.get("products", [])
        if not produtos:
            resultados.controls.append(
                Text("Nenhum resultado encontrado.", color=Colors.RED)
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
                Container(opacity=0.5,
                    content=Text(item_text, size=12,selectable=True,color=ferramentas.brightness_text(page)),
                    padding=padding.all(6),
                    bgcolor=Colors.GREY,
                    border_radius=border_radius.all(8),
                )
            )
        progress_bar.visible= False
        input_alimento.value=''
        page.update()

    btn_pesquisar.on_click = pesquisar

    # Layout principal
    page.add(ferramentas.container(page=page,controles=[
        progress_bar,
        input_alimento,
        input_quantidade,
        btn_pesquisar,
        resultados,
        atribuicao,
    ]))
    
    page.update()