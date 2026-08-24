import flet as ft
import os,json
import datetime as dt
from pages import ferramentas
def hipoe(page):
    
    
    if ferramentas.arquivo_existe("historico_extremos.json"):
        historico_variavel = json.loads(ferramentas.ler_arquivo("historico_extremos.json")) 
    else:
        historico_variavel = []
        ferramentas.criar_arquivo("historico_extremos.json", json.dumps(historico_variavel, indent=4), metodo='w')
    
    # Campo de histórico (defina antes de usá-lo em outras funções)
    historico_tela = ft.Container(
        bgcolor=ft.Colors.TRANSPARENT,
        border_radius=32,border=ft.Border.all(1, ft.Colors.BLACK_87),
        padding=10,
        expand=True,width=page.width,
        content=ft.Column(controls=[],spacing=2,scroll=ft.ScrollMode.AUTO)
    )
    def carregar_historico():


        if ferramentas.arquivo_existe("historico_extremos.json"):
            historico_variavel = json.loads(ferramentas.ler_arquivo("historico_extremos.json")) 
        
        historico_tela.content.controls.clear()
        for registro in historico_variavel:
            historico_tela.content.controls.append(
                ft.Container(
                    bgcolor=ft.Colors.TRANSPARENT,
                    width=page.width,
                    border_radius=15,
                    margin=ft.Margin.only(bottom=10),
                    padding=ft.Padding.all(10),
                    content=ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(f"{registro['data'].strip()}",selectable=True,weight=ft.FontWeight.BOLD),
                            ft.Text(f"Taxa: {registro['taxa']} mg/dL",selectable=True,),
                            ft.Text(f"Observação: {registro['observação']}",selectable=True,),
                            ft.Divider(),
                        ]
                    )
                )
            )
    carregar_historico()

    def excluir_historico_hipoe(_):
        def confirmar_exclusao_hipoe(_):
            if ferramentas.arquivo_existe("historico_extremos.json"):
                ferramentas.deletar_arquivo("historico_extremos.json")
            historico_variavel.clear()
            historico_tela.content.controls.clear()
            ferramentas.criar_arquivo("historico_extremos.json", json.dumps(historico_variavel, indent=4), metodo='w')
            page.show_dialog(ft.SnackBar(content=ft.Text("Histórico excluído com sucesso!"),bgcolor=ft.Colors.GREEN))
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
        if ferramentas.arquivo_existe("historico_extremos.json"):
            page.show_dialog(dialogo)
        else:
            page.show_dialog(ft.SnackBar(content=ft.Text("Histórico não encontrado ou excluído!"),bgcolor=ft.Colors.RED))
        carregar_historico()
        page.update()


    def registro_hipoe(_):
        data = dt.datetime.now().strftime("Dia %d/%m, às %H:%M:\n")
        taxa = taxa_hipoe.value.strip()
        observacao = obs.value.strip()
        if taxa and observacao:  # Apenas salva se houver dados
            registro = {
                "data": data,
                "taxa": taxa,
                "observação": observacao
            }
            historico_variavel.append(registro)
            ferramentas.criar_arquivo("historico_extremos.json", json.dumps(historico_variavel, indent=4), metodo='w')
            taxa_hipoe.value = ""
            obs.value = ""
            carregar_historico()
            page.update()
        else:
            page.show_dialog(ft.SnackBar(content=ft.Text("Por favor, preencha ambos os campos!"),bgcolor=ft.Colors.RED))
            page.update()


    #campos de entrada
    taxa_hipoe = ft.TextField(label="Taxa (mg/dL)", keyboard_type=ft.KeyboardType.NUMBER,width=page.width,border_radius=32)
    obs = ft.TextField(label="Observação",width=page.width,border_radius=32, keyboard_type=ft.KeyboardType.TEXT)

    linehipoe1 = ft.Column(controls=[taxa_hipoe, obs])

    #campo de histórico
   

    
    
    page.add()
    page.add()
    page.views.append(
        ft.View(
            route='/extremos',
            controls=[
                ferramentas.header(titulo='Extremos de glicemia',icone=ft.Icons.LOCAL_FIRE_DEPARTMENT,page=page),
                ferramentas.container(page=page,controles=[
                linehipoe1,
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.ElevatedButton(icon=ft.Icons.SAVE, content=ft.Text("Salvar"), on_click=registro_hipoe,height=50,width=page.width*0.45),
                        ft.ElevatedButton("Excluir histórico",icon=ft.Icons.DELETE, on_click=excluir_historico_hipoe,height=50,width=page.width*0.45),
                        ft.IconButton(icon=ft.Icons.INFO_ROUNDED, on_click=page.go('/extremos/informacoes'),tooltip="Informações",icon_color=ferramentas.brightness(page),bgcolor=page.views[-1].bgcolor,icon_size=30),
                ]),
                historico_tela,
                    ]
                )
            ]
        )
    )
    page.update()
