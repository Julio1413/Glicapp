from flet import Page,Text, SnackBar, Colors, ThemeMode, TextField, Icons, Container, Column, Row, MainAxisAlignment, Divider, GridView, Brightness,KeyboardType,Icon,FontWeight, ElevatedButton, CupertinoBottomSheet, CupertinoActionSheet, CupertinoActionSheetAction, TextAlign, IconButton
import os
import datetime as dt
from pages import home ,ferramentas



def glicapp(page):
    page.clean()        
    pasta_global = ferramentas.pasta_global()
    #ler informações de login
    with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
                nome_variavel = file.read()
    
    #container da ui superior
    page.add(ferramentas.header(titulo="Controle do diabetes",icone=Icons.BLOODTYPE_ROUNDED,page=page))
    
    # Caminho do arquivo de histórico
    arquivo_historico = os.path.join(pasta_global, "historico.txt")
    # Verifica se o arquivo de histórico existe
    if os.path.exists(arquivo_historico):
        with open(arquivo_historico, "r") as file:
            historico_variavel = file.read()
    else:
        historico_variavel = ""

    
    # Campo de histórico (defina antes de usá-lo em outras funções)
    historico_tela = TextField(label="Histórico",
        value=historico_variavel,
        border_color=Colors.with_opacity(0.0,Colors.BLACK),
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
            page.open(SnackBar(Text("Histórico excluído com sucesso!"), open=True,bgcolor=Colors.GREEN))
            dialogo.open = False
            page.update()

        # Configuração do pop-up
        dialogo=ferramentas.dialog(titulo='Excluir histórico',
                            icone_d=Icons.DELETE,
                            icone_e=Icons.INFO,
                            funcao_btn=excluir_historico,
                            texto_btn='Excluir',
                            page=page,
                            conteudo=[
                                Row(alignment=MainAxisAlignment.CENTER,controls=[
                                        Icon(name=Icons.DELETE_FOREVER_ROUNDED,color=Colors.RED,size=130),
                                    ]),
                                Text('Você tem certeza que deseja excluir o histórico?',size=15,weight=FontWeight.BOLD),
                            ]
                            )
        page.open(dialogo)
        page.update()
        

    # Campos de entrada
    taxa = TextField(label="Taxa", value="", height=50,width=165,expand=True, keyboard_type=KeyboardType.NUMBER)
    carb = TextField(label="Carboidratos", value="", height=50,width=165,expand=True, keyboard_type=KeyboardType.NUMBER)
    fsi = TextField(label="FSI", value="", height=50,width=165,expand=True, keyboard_type=KeyboardType.NUMBER)
    ric = TextField(label="RIC", value="", height=50,width=165,expand=True, keyboard_type=KeyboardType.NUMBER)
    meta = TextField(label="Meta", value="", height=50,width=165,expand=True, keyboard_type=KeyboardType.NUMBER)
    result = TextField(label="Unidades de insulina", value="", height=50,width=165,expand=True, read_only=True)
    obs = TextField(label="Observações", value="", height=65,multiline=True, keyboard_type=KeyboardType.TEXT,text_size=15)

    # Carregar os valores salvos para RIC, FSI e META
    carregar_RIC_FSI_META()

    # Layout da página
    layout1 = Row(
            alignment=MainAxisAlignment.SPACE_BETWEEN,
            controls=[ 
                Column(controls=[taxa, fsi, meta]), 
                Column(controls=[carb, ric, result]), 
    ])

    #canivete suiço
    def toggle_sheet(e):
        if os.path.exists(os.path.join(pasta_global, "historico.txt")): sheet.open = not sheet.open
        else: page.open(SnackBar(Text("Histórico não encontrado ou excluído!"), open=True,bgcolor=Colors.RED))
        page.update()
    def copiar_texto(e):
        page.set_clipboard(historico_tela.value)
        page.open(SnackBar(Text("Histórico copiado para área de transferência!"), open=True,bgcolor=Colors.GREEN))
        toggle_sheet(e)
        page.update()
        

    sheet = CupertinoBottomSheet(
        CupertinoActionSheet(
            title=Text("Ferramentas do Glicapp",size=15),
            cancel=CupertinoActionSheetAction(
                content=Text("Cancelar"), on_click=toggle_sheet
            ),
            actions=[
                CupertinoActionSheetAction(
                    content=Row(alignment=MainAxisAlignment.START,controls=
                                   [Icon(name=Icons.DELETE),
                                    Text("Apagar histórico", text_align=TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: confirmar_exclusao(e),
                ),
                CupertinoActionSheetAction(
                    content=Row(alignment=MainAxisAlignment.START,controls=
                                   [Icon(name=Icons.COPY_ROUNDED),
                                    Text("Copiar Histórico", text_align=TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: copiar_texto(e),
                ),
                
            ],
        )
    )

    page.overlay.append(sheet)
    # Botões de cálculo e salvar valores
    calcular = ElevatedButton("Calcular",icon=Icons.CALCULATE, on_click=calculo)
    tools = IconButton(icon=Icons.BUILD_ROUNDED,on_click=toggle_sheet)
    uibutton1 = Row(spacing=15, controls=[
        calcular,
        Row(spacing=15,alignment=MainAxisAlignment.END, controls=[tools],expand=True),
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
