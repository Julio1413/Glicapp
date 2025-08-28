import flet as ft
import os
import datetime as dt
from pages import ferramentas, brightness, pasta_global, home

pasta_global = pasta_global.pasta_global()
def hipoe(page):
    page.clean()
    arquivo_historico = os.path.join(pasta_global, "historico_hipoe.txt")
    def excluir_historico_hipoe(_):
        def confirmar_exclusao_hipoe(_):
            if os.path.exists(arquivo_historico):
                os.remove(arquivo_historico)
            page.open(ft.SnackBar(content=ft.Text("Histórico excluído com sucesso!"),bgcolor=ft.Colors.GREEN))
            hipoe_texto.value = " "
            popup_exclusao.open = False
            page.update()

        def cancelar_exclusao_hipoe(_):
            popup_exclusao.open = False
            page.update()

        popup_exclusao = ft.AlertDialog(bgcolor=ft.Colors.TRANSPARENT,barrier_color=ft.Colors.TRANSPARENT,
                content=
                    ft.Container(
                            blur=(15,15),
                            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                            margin=ft.margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.border_radius.all(20),
                            expand=True,
                            height=360,
                            width=400,
                            padding=ft.padding.all(6),
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.START,
                                controls=[
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                        ft.Icon(name=ft.Icons.DELETE_ROUNDED),
                                        ft.Text("Excluir histórico.",size=15,weight=ft.FontWeight.BOLD),
                                        ft.IconButton(tooltip='Seus dados serão excluídos permanentemente.',icon=ft.Icons.INFO),
                                    ]),
                                    ft.Divider(height=1),
                                    ft.Text('\n',size=3),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                                        ft.Icon(name=ft.Icons.DELETE_FOREVER_ROUNDED,color=ft.Colors.RED,size=100),
                                    ]),
                                    ft.Text("Tem certeza que deseja excluir o histórico?",size=15,weight=ft.FontWeight.BOLD),
                                    
                                    ft.Text('\n',expand=True),
                                    
                                    ft.Divider(height=1),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                        ft.TextButton("Cancelar",on_click=cancelar_exclusao_hipoe),
                                        ft.TextButton("Excluir",on_click=confirmar_exclusao_hipoe),
                                    ])
                                    ])))
        page.overlay.append(popup_exclusao)
        popup_exclusao.open = True
        page.update()


    def registro_hipoe(_):
        data = dt.datetime.now().strftime("Dia %d/%m, às %H:%M:\n")
        taxa = taxa_hipoe.value.strip()
        observacao = obs.value.strip()
        if taxa or observacao:  # Apenas salva se houver dados
            registro = f"{data}Taxa: {taxa}, Observação: {observacao}\n \n"
            with open(arquivo_historico, "a", encoding="utf-8") as file:
                file.write(registro)
            hipoe_texto.value += registro
            taxa_hipoe.value = ""
            obs.value = ""
            page.update()

    def carregar_historico():
        if os.path.exists(arquivo_historico):
            with open(arquivo_historico, "r", encoding="utf-8") as file:
                hipoe_texto.value = file.read()
        else:
            hipoe_texto.value = " "

    header = ft.Container(
        margin=ft.margin.only(top=30),
        content=ft.Container(
            padding=ft.padding.only(left=ferramentas.padding(), right=ferramentas.padding()),
            border_radius=ft.border_radius.all(20),
            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.IconButton(icon_color=ft.Colors.WHITE,icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,on_click=lambda _: home.inicial(page)),
                    ft.Text(value="Extremos de glicemia",color=ft.Colors.WHITE,size=20,weight=ft.FontWeight.BOLD),
                    ft.Icon(name=ft.Icons.LOCAL_FIRE_DEPARTMENT,size=30,color=ft.Colors.WHITE)],
            ),
            height=50,
        ),
    )
    page.add(header,ft.Text('\n',size=5))

    #campos de entrada
    taxa_hipoe = ft.TextField(label="Taxa", keyboard_type=ft.KeyboardType.NUMBER)
    obs = ft.TextField(label="Observação")

    linehipoe1 = ft.Column(controls=[taxa_hipoe, obs])

    #linha de botões 1
    hipoebutton1 = (
        ft.Row(
            controls=[ft.ElevatedButton(icon=ft.Icons.SAVE, text="Salvar", on_click=registro_hipoe)]
        )
    )

    #campo de histórico
    hipoe_texto = ft.TextField(label="Histórico de Extremos",value="",height=340,width=365,read_only=True,multiline=True,expand=True,border_color=ft.Colors.with_opacity(0.0,ft.Colors.BLACK))
    carregar_historico()

    #linha de botões 2
    hipoebutton2 = (ft.Row(controls=[
        ft.ElevatedButton("Excluir histórico",icon=ft.Icons.DELETE, on_click=excluir_historico_hipoe),
    ]))
    
    # Definir cor do container com base no brilho do sistema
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
                    linehipoe1,
                    hipoebutton1,
                    hipoe_texto,
                    hipoebutton2,
                ]
            )
        )
    )

    page.update()
