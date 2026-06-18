import flet as ft
import os
import datetime as dt
from pages import ferramentas
def hipoe(page):
    pasta_global = ferramentas.pasta_global()
    page.clean()
    arquivo_historico = os.path.join(pasta_global, "historico_hipoe.txt")
    def excluir_historico_hipoe(_):
        def confirmar_exclusao_hipoe(_):
            if os.path.exists(arquivo_historico):
                os.remove(arquivo_historico)
            page.show_dialog(ft.SnackBar(content=ft.Text("Histórico excluído com sucesso!"),bgcolor=ft.Colors.GREEN))
            hipoe_texto.value = ''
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
                ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                                        ft.Icon(icon=ft.Icons.DELETE_FOREVER_ROUNDED,color=ft.Colors.RED,size=130),
                                    ]),
                                    ft.Text("Tem certeza que deseja excluir o histórico?",size=15,weight=ft.FontWeight.BOLD),
            ]
        )
        if os.path.exists(os.path.join(pasta_global,'historico_hipoe.txt')):page.show_dialog(dialogo)
        else: page.show_dialog(ft.SnackBar(content=ft.Text("Hostórico não encontrado ou excluído!"),bgcolor=ft.Colors.RED))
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
    #header da pagina
    page.add(ferramentas.header(titulo='Extremos de glicemia',icone=ft.Icons.LOCAL_FIRE_DEPARTMENT,page=page))

    #campos de entrada
    taxa_hipoe = ft.TextField(label="Taxa", keyboard_type=ft.KeyboardType.NUMBER,width=page.width,border_radius=20)
    obs = ft.TextField(label="Observação",width=page.width,border_radius=20)

    linehipoe1 = ft.Column(controls=[taxa_hipoe, obs])

    #linha de botões 1
    hipoebutton1 = (
        ft.Row(
            controls=[ft.ElevatedButton(icon=ft.Icons.SAVE, content=ft.Text("Salvar"), on_click=registro_hipoe)]
        )
    )

    #campo de histórico
    hipoe_texto = ft.TextField(label="Histórico de Extremos",value="",height=340,width=365,read_only=True,multiline=True,expand=True,border_color=ft.Colors.with_opacity(0.0,ft.Colors.BLACK),border_radius=20)
    carregar_historico()

    #linha de botões 2
    hipoebutton2 = (ft.Row(controls=[
        ft.ElevatedButton("Excluir histórico",icon=ft.Icons.DELETE, on_click=excluir_historico_hipoe),
    ]))
    
    page.add(ferramentas.container(page=page,controles=[
            linehipoe1,
            hipoebutton1,
            hipoe_texto,
            hipoebutton2
    ]))
    

    page.update()
