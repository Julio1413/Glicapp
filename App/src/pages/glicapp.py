import flet as ft
import datetime as dt
from pages import ferramentas
import json



def glicapp(page):
    pasta_global = ferramentas.pasta_global()
    #ler informações de login
    nome_variavel = ferramentas.ler_arquivo("nome.txt") or ""

    if ferramentas.arquivo_existe("historico.json"):
        historico_variavel = json.loads(ferramentas.ler_arquivo("historico.json")) 
    else:
        historico_variavel = []
        ferramentas.criar_arquivo("historico.json", json.dumps(historico_variavel, indent=4), metodo='w')

    
    
    # Campo de histórico (defina antes de usá-lo em outras funções)
    historico_tela = ft.Container(
        bgcolor=ft.Colors.TRANSPARENT,
        border_radius=32,border=ft.Border.all(1, ft.Colors.BLACK_87),
        padding=10,
        expand=True,width=page.width,
        content=ft.Column(controls=[],spacing=2,scroll=ft.ScrollMode.AUTO)
    )

    def info_bloco(titulo, texto):
        return ft.Container(
            bgcolor=ft.Colors.TRANSPARENT,
            border_radius=32,
            border=ft.Border.all(1, ft.Colors.BLACK_87),
            padding=10,
            content=ft.Column(
                controls=[
                    ft.Text(titulo, size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(texto, size=15),
                ]
            )
        )

    async def carregar_historico():
        historico_tela.content.controls.clear()
        page.update()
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
                            ft.Text(f"Carboidratos: {registro['carboidratos']} g",selectable=True,),
                            ft.Text(f"Insulina calculada: {registro['insulina calculada']} UI",selectable=True,),
                            ft.Text(f"Observação: {registro['observação']}",selectable=True,),
                            ft.Divider(),
                        ]
                    )
                )
            )
        page.update()
    

    
    
        
    
    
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
            if taxa1 >= meta1+fsi1:
                insu = ((taxa1 - meta1) / fsi1) + (carb1 / ric1)
            else:
                insu = carb1 / ric1

            result.value = f'{insu:.1f} UI'
            result.color = ft.Colors.GREEN
            result.size = 40
            # Atualizar o resultado
            novo_registro = {
                "data": data,
                "taxa": taxa1,
                "carboidratos": carb1,
                "insulina calculada": f"{insu:.1f}",
                "observação": obs.value if obs.value else "Nenhuma observação."
            }
            
            taxa.value = ""
            carb.value = ""
            obs.value = ""
            historico_variavel.append(novo_registro)


            # Salvar no arquivo de histórico
            ferramentas.criar_arquivo("historico.json", json.dumps(historico_variavel,indent=4), metodo='w')

            # Salvar a data e a taxa em um arquivo separado para o banco de dados
            ferramentas.criar_arquivo("base_historico.txt", f"{int(taxa1)}\n", metodo='a')
            page.run_task(carregar_historico)
            
        except ValueError:
            result.value = "Valores inválidos!"
            result.color = ft.Colors.RED
            result.size = 30

            return

        
        
        page.views[-1].update()  # Atualiza a interface da página

    # Função para excluir o histórico
    

    # Função para mostrar o pop-up de confirmação
    def confirmar_exclusao(_):
        def excluir_historico(e):
            # Excluir o arquivo de histórico e limpar o conteúdo na interface
            if ferramentas.arquivo_existe("historico.json"):
                ferramentas.deletar_arquivo("historico.json")
                ferramentas.deletar_arquivo("base_historico.txt")
            historico_variavel.clear()
            ferramentas.criar_arquivo("historico.json", json.dumps(historico_variavel, indent=4), metodo='w')
            historico_tela.content.controls.clear()
            page.show_dialog(ft.SnackBar(ft.Text("Histórico excluído com sucesso!"), open=True, bgcolor=ft.Colors.GREEN))
            dialogo.open = False
            sheet.open = False
            try:
                carregar_historico()
            except Exception as ex:
                print(f"Erro ao carregar histórico: {ex}")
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
                                        ft.Icon(icon=ft.Icons.DELETE_FOREVER_ROUNDED,color=ft.Colors.RED,size=130),
                                    ]),
                                ft.Text('Você tem certeza que deseja excluir o histórico?',size=15,weight=ft.FontWeight.BOLD),
                            ]
                            )
        page.show_dialog(dialogo)
        page.update()
        




    #Interface

    taxa = ft.TextField(label="Taxa (mg/dL)", value="", height=50,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=32)
    carb = ft.TextField(label="Carboidratos (g)", value="", height=50,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=32)
    fsi = ft.TextField(label="FSI", value="", height=50,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=32)
    ric = ft.TextField(label="RIC", value="", height=50,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=32)
    meta = ft.TextField(label="Meta", value="", height=50,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=32)
    obs = ft.TextField(label="Observações", value="", height=50, keyboard_type=ft.KeyboardType.TEXT,text_size=15,width=page.width,border_radius=32)
    
    #result = ft.TextField( height=50,expand=True, read_only=True,border_radius=32,label_style=ft.TextStyle(weight=ft.FontWeight.BOLD,color=ft.Colors.GREEN),text_size=20,width=page.width)
    result = ft.Text(value='', size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN, text_align=ft.TextAlign.CENTER, selectable=True)
    carregar_RIC_FSI_META()

    def atualizar_borda_fatores(container: ft.Container, expanded: bool):
        cor_atual = ferramentas.bgcolor()
        largura = 1

        if expanded and cor_atual != ft.Colors.BLACK:
            largura = 2

        container.border = ft.Border.all(
            largura,
            cor_atual if expanded else ft.Colors.BLACK_87
        )

    def alerta_fatores():
        if not meta.value or not fsi.value or not ric.value:
            page.show_dialog(
                ft.SnackBar(
                    content=ft.Text("Por favor, preencha os campos de Meta, FSI e RIC antes de calcular."),
                    bgcolor=ft.Colors.RED,
                    open=True,
                )
            )
            return True
        else:
            return False

    fatores_container = ft.Container(
        on_size_change=lambda e: atualizar_borda_fatores(
            fatores_container,
            e.control.content.expanded if hasattr(e.control.content, "expanded") else False
        ),
        bgcolor=ft.Colors.TRANSPARENT,
        border_radius=32,
        border=ft.Border.all(1, ft.Colors.BLACK_87),
        padding=0,
        theme=ft.Theme(
            use_material3=False,
            splash_color=ft.Colors.TRANSPARENT,
            highlight_color=ft.Colors.TRANSPARENT,
            hover_color=ft.Colors.TRANSPARENT,
        ),
        content=ft.ExpansionTile(
            expanded=alerta_fatores(),
            title=ft.Text("Fatores de cálculo", size=17),
            controls_padding=10,
            shape=ft.RoundedRectangleBorder(radius=32),
            on_change=lambda e: atualizar_borda_fatores(fatores_container, e.control.expanded),
            controls=[
                ft.Column(
                    [fsi, ric, meta]
                )
            ],
        )
    )
    atualizar_borda_fatores(fatores_container, fatores_container.content.expanded)

    calcular = ft.ElevatedButton(
        style=ft.ButtonStyle(bgcolor=getattr(ft.Colors, ferramentas.ler_arquivo("page_bgcolor.txt").strip(), ft.Colors.BLACK)),
        content=ft.Row(
            margin=ft.Margin.only(left=1,right=1),
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Icon(icon=ft.Icons.CALCULATE,color=ferramentas.brightness_text(page),size=25),
                ft.Text('Calcular dose',size=20,expand=3,color=ferramentas.brightness_text(page),weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
                ft.Icon(icon=ft.Icons.ARROW_FORWARD_IOS_ROUNDED,color=ft.Colors.TRANSPARENT,size=25),
            ]
        ),
        on_click=calculo,
        width=page.width,
        height=50
        )
    def toggle_sheet(e):
        sheet.open = not sheet.open
        page.update()
    sheet = ft.CupertinoBottomSheet(
        content=ft.CupertinoActionSheet(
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
                                    [ft.Icon(icon=ft.Icons.PICTURE_AS_PDF),
                                    ft.Text("Exportar para PDF", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: page.go('/relatorio'),
                ),
            ],
        )
    )

    page.overlay.append(sheet)
    
    page.views.append(
        ft.View(
            route='/controle',
            floating_action_button = ft.FloatingActionButton(on_click=toggle_sheet, icon=ft.Icons.BUILD_ROUNDED,bgcolor=page.bgcolor),
            controls=[
                ferramentas.header(titulo="Controle do diabetes",icone=ft.Icons.BLOODTYPE_ROUNDED,page=page),
                ferramentas.container(page=page,controles=[
                    ft.Tabs(
                        width=page.width,
                        length=3,
                        selected_index=0,
                        expand=True,

                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            width=page.width,
                            expand=True,
                            controls=[
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                        ft.TabBar(
                                            splash_border_radius=32,
                                            indicator_color=ferramentas.brightness_text(page),
                                            label_color=ferramentas.brightness_text(page),
                                            width=page.width,
                                            divider_color=ft.Colors.TRANSPARENT,
                                            tabs=[
                                                ft.Tab(
                                                    label=ft.Row(
                                                        margin=-5,
                                                        spacing=3,
                                                        controls=[
                                                            ft.Icon(icon=ft.Icons.BLOODTYPE_ROUNDED,size=20),
                                                            ft.Text("Registrar",size=13)
                                                        ]
                                                    )
                                                ),                                                    
                                                ft.Tab(
                                                    label=ft.Row(
                                                        margin=-5,
                                                        spacing=3,
                                                        controls=[
                                                            ft.Icon(icon=ft.Icons.HISTORY_ROUNDED,size=20),
                                                            ft.Text("Histórico",size=13)
                                                        ]
                                                    )
                                                ),                                                    
                                                ft.Tab(
                                                    label=ft.Row(
                                                        margin=-5,
                                                        spacing=3,
                                                        controls=[
                                                            ft.Icon(icon=ft.Icons.INFO_ROUNDED,size=20),
                                                            ft.Text("Informações",size=13)
                                                        ]
                                                    )
                                                ),                                                        
                                                ]
                                            ),
                                        ]
                                ),


                                ft.TabBarView(
                                    expand=True,
                                    controls=[
                                        ft.Container(
                                            alignment=ft.Alignment.CENTER,
                                            content=ft.Column(
                                                scroll=ft.ScrollMode.AUTO,
                                                alignment=ft.MainAxisAlignment.START,
                                                controls=[
                                                    ft.Placeholder(color=ft.Colors.TRANSPARENT,height=5),
                                                    
                                                    ft.Column(
                                                        controls=[
                                                            taxa,
                                                            carb,
                                                            obs
                                                        ]
                                                    ),
                                                    fatores_container,
                                                    calcular,
                                                    ft.Container(
                                                        
                                                        bgcolor=ft.Colors.TRANSPARENT,
                                                        border_radius=32,
                                                        border=ft.Border.all(4, ferramentas.bgcolor()),
                                                        width=page.width,
                                                        height=170,
                                                        padding=10,
                                                        theme=ft.Theme(
                                                            use_material3=False,
                                                            splash_color=ft.Colors.TRANSPARENT,
                                                            highlight_color=ft.Colors.TRANSPARENT,
                                                            hover_color=ft.Colors.TRANSPARENT,  # opcional, tira o leve destaque no hover também
                                                        ),
                                                        content=ft.Column(
                                                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                                            controls=[
                                                                ft.Text('Dose recomendada:',weight=ft.FontWeight.BOLD,size=17),
                                                                result,
                                                                ft.Text('Baseado nas taxas e nos carboidratos informados.',size=15,text_align=ft.TextAlign.CENTER),

                                                            ]
                                                        ),
                                                    )
                                                ]
                                            )
                                        ),

                                        ft.Container(
                                            alignment=ft.Alignment.CENTER,
                                            content=ft.Column(
                                                alignment=ft.MainAxisAlignment.START,
                                                controls=[
                                                    historico_tela
                                                ]
                                            )
                                        ),
                                        ft.Container(
                                            alignment=ft.Alignment.CENTER,
                                            content=ft.Column(
                                                scroll=ft.ScrollMode.AUTO,
                                                alignment=ft.MainAxisAlignment.START,
                                                controls=[
                                                    info_bloco("Meta", "É o valor de glicose usado como referência pelo Glicapp nos cálculos. Ele representa o nível que você deseja alcançar."),
                                                    info_bloco("FSI", "O FSI mostra quanto 1 unidade de insulina pode reduzir sua glicose. Por exemplo, um FSI de 50 significa que 1 unidade pode reduzir aproximadamente 50 mg/dL."),
                                                    info_bloco("RIC", "O RIC mostra quantos gramas de carboidrato são cobertos por 1 unidade de insulina. Por exemplo, um RIC de 10 significa que 1 unidade cobre aproximadamente 10 g de carboidratos."),
                                                    info_bloco("Taxa", "A taxa indica a quantidade de insulina basal administrada por hora, quando esse dado for utilizado. Ela é mais relevante para quem utiliza bomba de insulina."),
                                                    info_bloco("Carboidratos", "É a quantidade total de carboidratos consumida em uma refeição. O Glicapp utiliza esse valor junto ao RIC para estimar a insulina necessária para os carboidratos."),
                                                    info_bloco("Meta", "É o valor de glicose usado como referência pelo Glicapp nos cálculos. Ele representa o nível que você deseja alcançar."),
                                                    info_bloco("Como esses dados trabalham juntos", "O Glicapp utiliza sua glicose atual, meta, FSI, RIC e carboidratos ingeridos para realizar os cálculos. Assim, você consegue entender de onde vem cada valor apresentado no controle."),
                                                ]
                                            )
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ),
                                ]   
                            )
                        ]
                    )
                )
    page.run_task(carregar_historico)
    page.update()
