import flet as ft
import os
from pages import  home, ferramentas
pasta_global = ferramentas.pasta_global()
def graficos(page):
    page.clean()
    header = ft.Container(
        margin=ft.margin.only(top=30),
        content=ft.Container(
            padding=ft.padding.only(left=ferramentas.padding(), right=ferramentas.padding()),
            border_radius=ft.border_radius.all(20),
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon_color=ft.Colors.WHITE,
                        icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,
                        on_click=lambda _: home.inicial(page),
                    ),
                    ft.Text(
                        value="Gráficos de glicemia",
                        color=ft.Colors.WHITE,
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Icon(name=ft.Icons.INSIGHTS, color=ft.Colors.WHITE),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            height=50,
            alignment=ft.alignment.center,
        ),
    )
    page.add(header,ft.Text('\n', size=5))
    coluna_principal=ft.Column(
            alignment=ft.MainAxisAlignment.START,
            controls=[]
            )
    def read_and_process_file():
        rates = []
        file_path = os.path.join(pasta_global, "base_historico.txt")
        
        if os.path.exists(file_path):
            with open(file_path, 'r') as file:
                for line in file:
                    try:
                        rates.append(int(line.strip()))
                    except ValueError:
                        pass
        return rates

    def load_chart(e):
        data = read_and_process_file()
        
        if not data:
            coluna_principal.controls.append(ft.Text("Histórico não encontrado ou excluído.", size=16, weight=ft.FontWeight.BOLD))
            page.open(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído."), open=True,bgcolor=ft.Colors.RED))
            page.update()
            return
        
        media_rates = sum(data) // (len(data)+1)
        quantidade_taxas = len(data) +1
        
        data_points = [ft.LineChartDataPoint(i + 1, rate) for i, rate in enumerate(data)]
        
        data_series = [
            ft.LineChartData(
                data_points=data_points,
                stroke_width=3,
                color=ft.Colors.LIGHT_BLUE,
                curved=True,
                stroke_cap_round=True,
            ),
        ]
        
        chart = ft.LineChart(
            data_series=data_series,
            tooltip_bgcolor=ft.Colors.with_opacity(0.0, ft.Colors.GREY_100),
            width=350,
            height=260,
        )
        
        media_text = ft.Text(f"Média: {media_rates:.0f}", size=14, weight=ft.FontWeight.BOLD)
        quantidade_text = ft.Text(f"Taxas salvas: {quantidade_taxas}", size=14, weight=ft.FontWeight.BOLD)
        vg = ft.Text("Visão geral:", size=25, weight=ft.FontWeight.BOLD)
        coluna_principal.controls.append(vg,media_text, quantidade_text, chart)
        page.clean()
        page.add(header, ft.Text('\n', size=5))
        
        page.update()
        
    container = ft.Container(
        expand=True,
        margin=ft.margin.all(-10),
        padding=ft.padding.all(17),
        border_radius=ft.border_radius.only(top_left=35, top_right=35),
        bgcolor=ferramentas.brightness(page),
        alignment=ft.alignment.center,
        content=coluna_principal
        )
        
    page.add(container)
    
    load_chart(e=None)
    page.update()