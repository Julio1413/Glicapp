import flet as ft
import flet_charts as fc
import os
from pages import  home, ferramentas
def graficos(page):
    page.clean()
    pasta_global = ferramentas.pasta_global()   
    page.add(ferramentas.header(titulo='Gráficos de glicemia',icone=ft.Icons.INSIGHTS,page=page))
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
            coluna_principal.controls=[ft.Text("Histórico não encontrado ou excluído.", size=16, weight=ft.FontWeight.BOLD)]
            page.show_dialog(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído."), open=True,bgcolor=ft.Colors.RED))
            page.update()
            return
        
        media_rates = sum(data) // len(data)
        quantidade_taxas = len(data) 
        
        data_points = [fc.LineChartDataPoint(i + 1, rate) for i, rate in enumerate(data)]
        
        data_series = [
            fc.LineChartData(
                points=data_points,
                stroke_width=2,
                color=page.bgcolor,
                curved=True,
                rounded_stroke_cap=True,
            ),
        ]
        
        chart = fc.LineChart(
            data_series=data_series,
            tooltip=fc.LineChartTooltip(bgcolor=ft.Colors.with_opacity(0.0, ft.Colors.GREY_100)),
            width=350,
            height=260,
        )
        
        media_text = ft.Text(f"Média: {media_rates:.0f}", size=14, weight=ft.FontWeight.BOLD)
        quantidade_text = ft.Text(f"Taxas salvas: {quantidade_taxas}", size=14, weight=ft.FontWeight.BOLD)
        vg = ft.Text("Visão geral:", size=25, weight=ft.FontWeight.BOLD)
        coluna_principal.controls=[vg,media_text, quantidade_text, chart]
        page.update()
        
    
    load_chart(e=None)
    page.add(ferramentas.container(page=page,controles=[coluna_principal]))
    page.update()