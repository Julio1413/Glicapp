import flet as ft
import requests

API_URL = "https://world.openfoodfacts.org/cgi/search.pl"

def main(page: ft.Page):
    page.title = "Consulta Nutricional - Open Food Facts"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.window_width = 480
    page.window_height = 640
    page.padding = 20
    page.bgcolor = ft.Colors.WHITE

    # Header simples e limpo
    header = ft.Container(
        bgcolor=ft.Colors.BLUE_700,
        padding=ft.Padding.all(12),
        border_radius=ft.BorderRadius.all(8),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.FASTFOOD, color=ft.Colors.WHITE),
                ft.Text(
                    "Consulta Nutricional",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.WHITE,
                ),
            ],
        ),
    )

    # Inputs
    input_alimento = ft.TextField(label="Nome do alimento", width=400, autofocus=True,border_radius=20)
    input_quantidade = ft.TextField(label="Quantidade (g)", width=150, value="100", keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)

    btn_pesquisar = ft.ElevatedButton(text="Pesquisar")

    resultados = ft.ListView(expand=True, spacing=8, padding=10, auto_scroll=False)

    atribuicao = ft.Text(
        "Dados fornecidos por Open Food Facts — base aberta e colaborativa.\n"
        "Licença Open Database License (ODbL).\n"
        "https://world.openfoodfacts.org",
        size=10,
        italic=True,
        color=ft.Colors.GREY_600,
        text_align=ft.TextAlign.CENTER,
    )

    def pesquisar(e):
        nome = input_alimento.value.strip()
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
            r = requests.get(API_URL, params=params, timeout=10)
            r.raise_for_status()
            data = r.json()
        except Exception as err:
            resultados.controls.append(
                ft.Text(f"Erro ao consultar a API: {err}", color=ft.Colors.RED)
            )
            page.update()
            return

        produtos = data.get("products", [])
        if not produtos:
            resultados.controls.append(
                ft.Text("Nenhum resultado encontrado.", color=ft.Colors.ORANGE_700)
            )
            page.update()
            return

        for p in produtos:
            nome_prod = p.get("product_name", "Nome indisponível")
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
                f"{nome_prod}\n"
                f"  Energia: {energia} | Carboidratos: {carbo} | Proteínas: {proteina} | Gorduras: {gordura}"
            )

            resultados.controls.append(
                ft.Container(
                    content=ft.Text(item_text, size=12),
                    padding=ft.Padding.all(6),
                    bgcolor=ft.Colors.BLUE_GREY_50,
                    border_radius=ft.BorderRadius.all(8),
                )
            )

        page.update()

    btn_pesquisar.on_click = pesquisar

    # Layout principal
    page.add(
        header,
        ft.Row([input_alimento, input_quantidade, btn_pesquisar], alignment=ft.MainAxisAlignment.START, spacing=12, height=50),
        resultados,
        atribuicao,
    )

ft.app(target=main)
