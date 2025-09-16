from flet import Page, Text, SnackBar, Colors, ThemeMode,Icons,Column,LineChart,LineChartData,LineChartDataPoint,FontWeight,Container,MainAxisAlignment
import os
from pages import  home, ferramentas
def graficos(page):
    page.clean()
    pasta_global = ferramentas.pasta_global()   
    page.add(ferramentas.header(titulo='Gráficos de glicemia',icone=Icons.INSIGHTS,page=page))
    coluna_principal=Column(
            alignment=MainAxisAlignment.START,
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
            coluna_principal.controls=[Text("Histórico não encontrado ou excluído.", size=16, weight=FontWeight.BOLD)]
            page.open(SnackBar(Text("Histórico não encontrado ou excluído."), open=True,bgcolor=Colors.RED))
            page.update()
            return
        
        media_rates = sum(data) // len(data)
        quantidade_taxas = len(data) 
        
        data_points = [LineChartDataPoint(i + 1, rate) for i, rate in enumerate(data)]
        
        data_series = [
            LineChartData(
                data_points=data_points,
                stroke_width=2,
                color=page.bgcolor,
                curved=True,
                stroke_cap_round=True,
            ),
        ]
        
        chart = LineChart(
            data_series=data_series,
            tooltip_bgcolor=Colors.with_opacity(0.0, Colors.GREY_100),
            width=350,
            height=260,
        )
        
        media_text = Text(f"Média: {media_rates:.0f}", size=14, weight=FontWeight.BOLD)
        quantidade_text = Text(f"Taxas salvas: {quantidade_taxas}", size=14, weight=FontWeight.BOLD)
        vg = Text("Visão geral:", size=25, weight=FontWeight.BOLD)
        coluna_principal.controls=[vg,media_text, quantidade_text, chart]
        page.update()
        
    
    load_chart(e=None)
    page.add(ferramentas.container(page=page,controles=[coluna_principal]))
    page.update()