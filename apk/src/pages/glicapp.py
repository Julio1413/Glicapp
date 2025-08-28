import flet as ft
import os
import datetime as dt
from pages import pasta_global ,home , brightness,ferramentas


pasta_global = pasta_global.pasta_global()

def glicapp(page):
    page.clean()        
    #ler informações de login
    with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
                nome_variavel = file.read()
    
    #container da ui superior
    page.add(ft.Container(
        margin=ft.margin.only(top=30),
        content=ft.Container(
            padding=ft.padding.only(left=ferramentas.padding(), right=ferramentas.padding()),
            border_radius=ft.border_radius.all(20),
            content=ft.Row(
                controls=[
                    ft.IconButton(icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,on_click=lambda _:home.inicial(page),icon_color=ft.Colors.WHITE),
                    ft.Text(value="Controle do diabetes",size=20, weight=ft.FontWeight.BOLD,color=ft.Colors.WHITE),
                    ft.Icon(name=ft.Icons.BLOODTYPE_ROUNDED,color=ft.Colors.WHITE,size=30),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            height=50,
            alignment=ft.alignment.center,
        ),
    ))
    
    # Caminho do arquivo de histórico
    arquivo_historico = os.path.join(pasta_global, "historico.txt")
    page.add(ft.Text('\n',size=5))
    # Verifica se o arquivo de histórico existe
    if os.path.exists(arquivo_historico):
        with open(arquivo_historico, "r") as file:
            historico_variavel = file.read()
    else:
        historico_variavel = ""

    
    # Campo de histórico (defina antes de usá-lo em outras funções)
    historico_tela = ft.TextField(label="Histórico",
        value=historico_variavel,
        border_color=ft.Colors.with_opacity(0.0,ft.Colors.BLACK),
        read_only=True,
        multiline=True,
        expand=True,
    )
    
    
    # Função para carregar os valores de RIC, FSI e META, caso existam
    def carregar_RIC_FSI_META():
        if os.path.exists(os.path.join(pasta_global, "RIC.txt")):
            with open(os.path.join(pasta_global, "RIC.txt"), "r") as file:
                ric.value = file.read()
        if os.path.exists(os.path.join(pasta_global, "FSI.txt")):
            with open(os.path.join(pasta_global, "FSI.txt"), "r") as file:
                fsi.value = file.read()
        if os.path.exists(os.path.join(pasta_global, "META.txt")):
            with open(os.path.join(pasta_global, "META.txt"), "r") as file:
                meta.value = file.read()

    # Função de cálculo
    def calculo(e):
        data = dt.datetime.now().strftime("Dia %d/%m/%y, às %H:%M:\n")
        nonlocal historico_variavel  # Permite modificar a variável no escopo da função externa

        # Salvar os valores dos campos de entrada
        with open(os.path.join(pasta_global, "RIC.txt"), "w") as file:
            file.write(ric.value)
        with open(os.path.join(pasta_global, "FSI.txt"), "w") as file:
            file.write(fsi.value)
        with open(os.path.join(pasta_global, "META.txt"), "w") as file:
            file.write(meta.value)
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
            result.value = f"{insu:.1f}"  # Exibe o valor calculado com uma casa decimal
            if obs.value:
                novo_registro = f"{nome_variavel}:\n{data}Taxa: {taxa1:.0f} | Carboidratos: {carb1:.0f}\nObservação: {obs.value}\n----------\n"
            else:
                novo_registro = f"{nome_variavel}:\n{data}Taxa: {taxa1:.0f} | Carboidratos: {carb1:.0f}\n----------\n"
            historico_variavel += novo_registro


            # Salvar no arquivo de histórico
            with open(arquivo_historico, "a") as file:
                file.write(novo_registro)

            # Salvar a data e a taxa em um arquivo separado para o banco de dados
           
            with open(os.path.join(pasta_global, "base_historico.txt"), "a") as file:
                file.write(f"{int(taxa1)}\n")
            
        except ValueError:
            result.value = "Erro: Valores inválidos"
            return

        taxa.value = ''
        carb.value = ''
        obs.value = ''
        
        # Atualizar o histórico na tela
        historico_tela.value = historico_variavel
        page.update()  # Atualiza a interface da página

    # Função para excluir o histórico
    

    # Função para mostrar o pop-up de confirmação
    def confirmar_exclusao(_):
        def excluir_historico(e):
            # Excluir o arquivo de histórico e limpar o conteúdo na interface
            if os.path.exists(arquivo_historico):
                os.remove(arquivo_historico)
                os.remove(os.path.join(pasta_global, "base_historico.txt"))
            global historico_variavel
            historico_variavel = ""
            historico_tela.value = historico_variavel
            page.open(ft.SnackBar(ft.Text("Histórico excluído com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            dialog.open = False
            page.update()

        def cancelar(e):
            dialog.open = False
            page.update()
        # Configuração do pop-up
        
        dialog = ft.AlertDialog(bgcolor=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),barrier_color=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),
            content=ft.Container(
                            blur=(15,15),
                            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                            margin=ft.margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.border_radius.all(20),
                            expand=True,
                            height=370,
                            width=400,
                            padding=ft.padding.all(6),
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.START,
                                controls=[
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                        ft.Icon(name=ft.Icons.DELETE),
                                        ft.Text("Excluir histórico",size=17,weight=ft.FontWeight.BOLD),
                                        ft.IconButton(tooltip='Seu histórico será excluido permanentemente.',icon=ft.Icons.INFO),
                                    ]),
                                    ft.Divider(height=1),
                                    ft.Text('\n',size=3),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                                        ft.Icon(name=ft.Icons.DELETE_FOREVER_ROUNDED,color=ft.Colors.RED,size=100),
                                    ]),
                                    ft.Text('Você tem certeza que deseja excluir o histórico?',size=15,weight=ft.FontWeight.BOLD),
                                    
                                    ft.Text('\n',expand=True),
                                    
                                    ft.Divider(height=1),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                        ft.TextButton("Cancelar",on_click=cancelar),
                                        ft.TextButton("Excluir",on_click=excluir_historico),
                                    ])
                                    ])),
            open=True,
        )
        page.overlay.append(dialog)
        page.update()
        

    # Campos de entrada
    taxa = ft.TextField(label="Taxa", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER)
    carb = ft.TextField(label="Carboidratos", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER)
    fsi = ft.TextField(label="FSI", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER)
    ric = ft.TextField(label="RIC", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER)
    meta = ft.TextField(label="Meta", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER)
    result = ft.TextField(label="Unidades de insulina", value="", height=50,width=165,expand=True, read_only=True)
    obs = ft.TextField(label="Observações", value="", height=65,multiline=True, keyboard_type=ft.KeyboardType.TEXT,text_size=15)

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
        sheet.open = not sheet.open
        page.update()
    def copiar_texto(e):
        page.set_clipboard(historico_tela.value)  # Copia o texto para a área de transferência
        page.open(ft.SnackBar(ft.Text("Histórico copiado para área de transferência!"), open=True,bgcolor=ft.Colors.GREEN))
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
                                   [ft.Icon(name=ft.Icons.DELETE),
                                    ft.Text("Apagar histórico", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: confirmar_exclusao(e),
                ),
                ft.CupertinoActionSheetAction(
                    content=ft.Row(alignment=ft.MainAxisAlignment.START,controls=
                                   [ft.Icon(name=ft.Icons.COPY_ROUNDED),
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
    container_color = brightness.brightness(page)
    page.add(ft.Stack([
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
                    layout1,
                    obs,
                    uibutton1,
                    historico_tela,
                ]
            )
        ),

    ],expand=True))
    page.update()
