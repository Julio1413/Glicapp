import flet as ft
import os
import datetime as dt
from pages import home ,ferramentas
import json



def glicapp(page, insulina_calculada=None):
    page.clean()        
    pasta_global = ferramentas.pasta_global()
    #ler informações de login
    nome_variavel = ferramentas.ler_arquivo("nome.txt") or ""

    if ferramentas.arquivo_existe("historico.json"):
        historico_variavel = json.loads(ferramentas.ler_arquivo("historico.json")) 
    else:
        historico_variavel = []
        ferramentas.criar_arquivo("historico.json", json.dumps(historico_variavel, indent=4), metodo='w')

    
    #container da ui superior
    page.add(ferramentas.header(titulo="Controle do diabetes",icone=ft.Icons.BLOODTYPE_ROUNDED,page=page))
    
    
    # Campo de histórico (defina antes de usá-lo em outras funções)
    historico_tela = ft.Container(
        bgcolor=ft.Colors.with_opacity(0.3, ft.Colors.GREY_100),
        border_radius=20,
        padding=10,
        expand=True,width=page.width,
        content=ft.Column(controls=[])
    )

    for registro in historico_variavel:
        historico_tela.content.controls.append(
            ft.Container(
                bgcolor=ft.Colors.with_opacity(0.3, ft.Colors.GREY_100),
                border_radius=10,
                margin=ft.Margin.only(bottom=10),
                padding=ft.Padding.all(10),
                content=ft.Column(
                    controls=[
                        ft.Text(f"{registro['data'].strip()}"),
                        ft.Text(f"Taxa: {registro['taxa']} mg/dL"),
                        ft.Text(f"Carboidratos: {registro['carboidratos']} g"),
                        ft.Text(f"Insulina calculada: {registro['insulina calculada']} U"),
                        ft.Text(f"Observação: {registro['observação']}"),
                    ]
                )
            )
        )
        
    
    # Função para carregar os valores de RIC, FSI e META, caso existam
    def carregar_RIC_FSI_META():
        valor = ferramentas.ler_arquivo("RIC.txt")
        if valor is not None:
            ric.value = valor
        valor = ferramentas.ler_arquivo("FSI.txt")
        if valor is not None:
            fsi.value = valor
        valor = ferramentas.ler_arquivo("META.txt")
        if valor is not None:
            meta.value = valor

    # Função de cálculo
    def calculo(e):
        data = dt.datetime.now().strftime("Dia %d/%m/%y, às %H:%M:\n")
        nonlocal historico_variavel  # Permite modificar a variável no escopo da função externa

        # Salvar os valores dos campos de entrada
        ferramentas.criar_arquivo("RIC.txt", ric.value)
        ferramentas.criar_arquivo("FSI.txt", fsi.value)
        ferramentas.criar_arquivo("META.txt", meta.value)
        page.update()

        try:
            # Obter valores dos campos
            taxa1 = float(taxa.value)
            carb1 = float(carb.value)
            fsi1 = float(fsi.value)
            ric1 = float(ric.value)
            meta1 = float(meta.value)

            # Realizar cálculo de insulina
            if taxa1 >= meta1:
                insu = ((taxa1 - meta1) / fsi1) + (carb1 / ric1)
            else:
                insu = carb1 / ric1


            # Atualizar o resultado
            novo_registro = {
                "data": data,
                "taxa": taxa1,
                "carboidratos": carb1,
                "insulina calculada": f"{insu:.1f}",
                "observação": obs.value.strip() if obs.value.strip() else "Nenhuma observação."
            }
            historico_variavel.append(novo_registro)


            # Salvar no arquivo de histórico
            ferramentas.criar_arquivo("historico.json", json.dumps(historico_variavel,indent=4), metodo='w')

            # Salvar a data e a taxa em um arquivo separado para o banco de dados
            ferramentas.criar_arquivo("base_historico.txt", f"{int(taxa1)}\n", metodo='a')
            
        except ValueError:
            result.value = "Erro: Valores inválidos"
            return

        
        
        glicapp(page, insulina_calculada=f"{insu:.1f}")  # Atualiza a página para refletir as mudanças
        page.update()  # Atualiza a interface da página

    # Função para excluir o histórico
    

    # Função para mostrar o pop-up de confirmação
    def confirmar_exclusao(_):
        def excluir_historico(e):
            # Excluir o arquivo de histórico e limpar o conteúdo na interface
            if ferramentas.arquivo_existe("historico.txt"):
                ferramentas.deletar_arquivo("historico.txt")
                ferramentas.deletar_arquivo("base_historico.txt")
            page.show_dialog(ft.SnackBar(ft.Text("Histórico excluído com sucesso!"), open=True, bgcolor=ft.Colors.GREEN))
            dialogo.open = False
            glicapp(page)
            page.update()

        # Configuração do pop-up
        dialogo=ferramentas.dialog(titulo='Excluir histórico',
                            icone_d=ft.Icons.DELETE,
                            icone_e=ft.Icons.INFO,
                            funcao_btn=excluir_historico,
                            texto_btn='Excluir',
                            page=page,
                            conteudo=[
                                ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                                        ft.Icon(name=ft.Icons.DELETE_FOREVER_ROUNDED,color=ft.Colors.RED,size=130),
                                    ]),
                                ft.Text('Você tem certeza que deseja excluir o histórico?',size=15,weight=ft.FontWeight.BOLD),
                            ]
                            )
        page.show_dialog(dialogo)
        page.update()
        

    # Campos de entrada
    taxa = ft.TextField(label="Taxa", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    carb = ft.TextField(label="Carboidratos", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    fsi = ft.TextField(label="FSI", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    ric = ft.TextField(label="RIC", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    meta = ft.TextField(label="Meta", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    result = ft.TextField(label="Unidades de insulina", value=insulina_calculada, height=50,width=165,expand=True, read_only=True,border_radius=20)
    obs = ft.TextField(label="Observações", value="", height=65,multiline=True, keyboard_type=ft.KeyboardType.TEXT,text_size=15, width=page.width,border_radius=20)

    # Carregar os valores salvos para RIC, FSI e META
    carregar_RIC_FSI_META()

    # Layout da página
    layout1 = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[ 
                ft.Column(controls=[taxa, fsi, meta]), 
                ft.Column(controls=[carb, ric, result]), 
    ])

    #canivete suiço
    def toggle_sheet(e):
        if ferramentas.arquivo_existe("historico.txt"): sheet.open = not sheet.open
        else: page.show_dialog(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído!"), open=True,bgcolor=ft.Colors.RED))
        page.update()
    def copiar_texto(e):
        page.set_clipboard(historico_tela.value)
        page.show_dialog(ft.SnackBar(ft.Text("Histórico copiado para área de transferência!"), open=True,bgcolor=ft.Colors.GREEN))
        toggle_sheet(e)
        page.update()
        

    sheet = ft.CupertinoBottomSheet(
        ft.CupertinoActionSheet(
            title=ft.Text("Ferramentas do Glicapp",size=15),
            cancel=ft.CupertinoActionSheetAction(
                content=ft.Text("Cancelar"), on_click=toggle_sheet
            ),
            actions=[
                ft.CupertinoActionSheetAction(
                    content=ft.Row(alignment=ft.MainAxisAlignment.START,controls=
                                   [ft.Icon(icon=ft.Icons.DELETE),
                                    ft.Text("Apagar histórico", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: confirmar_exclusao(e),
                ),
                ft.CupertinoActionSheetAction(
                    content=ft.Row(alignment=ft.MainAxisAlignment.START,controls=
                                   [ft.Icon(icon=ft.Icons.COPY_ROUNDED),
                                    ft.Text("Copiar Histórico", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: copiar_texto(e),
                ),
                
            ],
        )
    )

    page.overlay.append(sheet)
    # Botões de cálculo e salvar valores
    calcular = ft.ElevatedButton("Calcular",icon=ft.Icons.CALCULATE, on_click=calculo)
    tools = ft.IconButton(icon=ft.Icons.BUILD_ROUNDED,on_click=toggle_sheet)
    uibutton1 = ft.Row(spacing=15, controls=[
        calcular,
        ft.Row(spacing=15,alignment=ft.MainAxisAlignment.END, controls=[tools],expand=True),
        ])

    #action sheet
        
    
    
    
    # Definir cor do container com base no brilho do sistema
    page.add(ferramentas.container(page=page,controles=[
            layout1,
            obs,
            uibutton1,
            historico_tela
    ]))
    page.update()
