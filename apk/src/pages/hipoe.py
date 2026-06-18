import flet as ft
import os
import datetime as dt
from pages import ferramentas
def hipoe(page):
    pasta_global = ferramentas.pasta_global()
    page.clean()
    arquivo_historico = ferramentas.caminho_arquivo("historico_hipoe.txt")
    def excluir_historico_hipoe(_):
        def confirmar_exclusao_hipoe(_):
            if ferramentas.arquivo_existe("historico_hipoe.txt"):
                ferramentas.deletar_arquivo("historico_hipoe.txt")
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
        if ferramentas.arquivo_existe("historico_hipoe.txt"):
            page.show_dialog(dialogo)
        else:
            page.show_dialog(ft.SnackBar(content=ft.Text("Histórico não encontrado ou excluído!"),bgcolor=ft.Colors.RED))
        page.update()


    def registro_hipoe(_):
        data = dt.datetime.now().strftime("Dia %d/%m, às %H:%M:\n")
        taxa = taxa_hipoe.value.strip()
        observacao = obs.value.strip()
        if taxa or observacao:  # Apenas salva se houver dados
            registro = f"{data}Taxa: {taxa}, Observação: {observacao}\n \n"
            ferramentas.criar_arquivo("historico_hipoe.txt", registro, metodo='a')
            hipoe_texto.value += registro
            taxa_hipoe.value = ""
            obs.value = ""
            page.update()

    def carregar_historico():
        hipoe_texto.value = ferramentas.ler_arquivo("historico_hipoe.txt", " ")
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
