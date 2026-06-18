import flet as ft
import datetime as dt
import os
import platform
import requests as rq
import socket

# Detecta o sistema operacional e define a pasta global
sistema = platform.system()

if sistema == "Windows":
    pasta_global = r'C:\CubePy\Glicapp'
    system_icon = ft.Icons.LAPTOP_WINDOWS_ROUNDED
    os.makedirs(pasta_global, exist_ok=True)
elif "ANDROID_BOOTLOGO" in os.environ or (sistema == "Linux" and "arm" in platform.uname().machine):
    pasta_global = os.getenv("FLET_APP_STORAGE_DATA")  # Pasta de dados do app no Android
    system_icon = ft.Icons.PHONE_ANDROID_ROUNDED
elif sistema == "Linux":
    pasta_global = os.path.expanduser("~/Cubepy/glicapp")  # Diretório oculto no home do usuário
    system_icon = ft.Icons.LAPTOP_CHROMEBOOK_ROUNDED
    os.makedirs(pasta_global, exist_ok=True)
else:
    pasta_global = r'C:\CubePy\Glicapp'  # Valor padrão caso o sistema não seja identificado
    os.makedirs(pasta_global, exist_ok=True)


data = dt.datetime.now().strftime("Dia %d/%m/%y, às %H:%M:\n")


# Garante que a pasta global exista



#ir para paginas (apenas o glicapp, outras paginas deverão ser adicionadas lá)
def bem_vindo_glicapp(page):
    go_glicapp(page)
    snack = ft.SnackBar(content=ft.Text('Bem vindo(a) ao Glicapp!'),bgcolor=ft.Colors.GREEN,open=True)
    page.show_dialog(snack)
    page.update()
def go_glicapp(page):
    page.clean()
    glicapp(page)
    page.scollable = 'false'
    page.update()
#paginas

def notas_rapidas(page):
    #salvar e carregar dados
    def salvar_valores (e):
        with open(os.path.join(pasta_global,'nota1.txt'),'w') as file:
            file.write(texto1.value)
        with open(os.path.join(pasta_global,'nota2.txt'),'w') as file:
            file.write(texto2.value)
        with open(os.path.join(pasta_global,'nota3.txt'),'w') as file:
            file.write(texto3.value)
        with open(os.path.join(pasta_global,'nota4.txt'),'w') as file:
            file.write(texto4.value)
        page.show_dialog(ft.SnackBar(ft.Text("Notas salvas com sucesso!"), open=True, bgcolor=ft.Colors.GREEN))
        page.update()
    
    def carregar_dados(e):
        if os.path.exists(os.path.join(pasta_global,'nota1.txt')):
            with open(os.path.join(pasta_global,'nota1.txt'),'r') as file:
                texto1.value = file.read()
        if os.path.exists(os.path.join(pasta_global,'nota2.txt')):
            with open(os.path.join(pasta_global,'nota2.txt'),'r') as file:
                texto2.value = file.read()
        if os.path.exists(os.path.join(pasta_global,'nota3.txt')):
            with open(os.path.join(pasta_global,'nota3.txt'),'r') as file:
                texto3.value = file.read()
        if os.path.exists(os.path.join(pasta_global,'nota4.txt')):
            with open(os.path.join(pasta_global,'nota4.txt'),'r') as file:
                texto4.value = file.read()
        page.update()
        
    #construção da página
    header = ft.Container(
        margin=ft.Margin.only(top=30),
        content=ft.Container(
            padding=0,border_radius=ft.BorderRadius.all(20),
            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_AROUND,
         
               controls=[
                    ft.IconButton(icon_color=ft.Colors.WHITE,icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,on_click=lambda _: go_glicapp(page)),
                    ft.Text(value="Notas rápidas",color=ft.Colors.WHITE,size=23,weight=ft.FontWeight.BOLD),
                    ft.Icon(name=ft.Icons.EDIT_NOTE_ROUNDED,size=30,color=ft.Colors.WHITE)],
            ),
            height=50,
        ),
    )
    page.add(header,ft.Text('\n',size=5))
    #textfields
    texto1 = ft.TextField(border_color=ft.Colors.TRANSPARENT,text_size=10,multiline=True,expand=True,border_radius=20)
    texto2 = ft.TextField(border_color=ft.Colors.TRANSPARENT,text_size=10,multiline=True,expand=True,border_radius=20)
    texto3 = ft.TextField(border_color=ft.Colors.TRANSPARENT,text_size=10,multiline=True,expand=True,border_radius=20)
    texto4 = ft.TextField(border_color=ft.Colors.TRANSPARENT,text_size=10,multiline=True,expand=True,border_radius=20)
   
    

    #TAB    
    tabs = ft.Tabs(
        scrollable=ft.ScrollMode.ALWAYS,
        indicator_tab_size=0,
        selected_index=0,
        animation_duration=300,
        divider_color=ft.colors.TRANSPARENT,
        tabs=[
            ft.Tab(
                text="Nota 1",
                icon=ft.icons.EDIT_NOTE_ROUNDED,
                content=ft.Column(alignment=ft.MainAxisAlignment.START,controls=[
                    ft.Text('\n',size=1),
                    texto1,
                    ]),
            ),
            ft.Tab(
                text="Nota 2",
                icon=ft.icons.EDIT_NOTE_ROUNDED,
                content=ft.Column(alignment=ft.MainAxisAlignment.START,controls=[
                    ft.Text('\n',size=1),
                    texto2,
                    ]),
            ),
            ft.Tab(
                text="Nota 3",
                icon=ft.icons.EDIT_NOTE_ROUNDED,
                content=ft.Column(alignment=ft.MainAxisAlignment.START,controls=[
                    ft.Text('\n',size=1),
                    texto3,
                    ]),
            ),
            ft.Tab(
                text="Nota 4",
                icon=ft.icons.EDIT_NOTE_ROUNDED,
                content=ft.Column(alignment=ft.MainAxisAlignment.START,controls=[
                    ft.Text('\n',size=1),
                    texto4
                    ]),
            ),
        ],
        expand=True
    )
    container_color = ft.colors.WHITE if page.platform_brightness == ft.Brightness.LIGHT else ft.Colors.BLACK87
    container = ft.Container(
            expand=True,
            margin=ft.Margin.all(-10),
            padding=ft.Padding.all(17),
            border_radius=ft.BorderRadius.only(top_left=35, top_right=35),
            bgcolor=container_color,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.START,
                controls=[
                    tabs,
                    ft.Divider(height=1),    
                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                        ft.IconButton(icon=ft.Icons.SAVE_ROUNDED,on_click=salvar_valores,icon_size=20)
                        ]),
                    ]
            )
        )
        
    page.add(container)
    carregar_dados(e=None)
    page.update()
    
    

def relatorio (page):
    def carregar_relatorio():
        with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
                    nome_fill = file.read()
        with open(os.path.join(pasta_global, "telefone.txt"), "r") as file:
                    tel_fill = file.read()
        with open(os.path.join(pasta_global, "email.txt"), "r") as file:
                    email_fill = file.read()
        with open(os.path.join(pasta_global, "dia_nascimento.txt"), "r") as file:
                    dia_fill = file.read()
        with open(os.path.join(pasta_global, "mes_nascimento.txt"), "r") as file:
                    mes_fill = file.read()
        with open(os.path.join(pasta_global, "ano_nascimento.txt"), "r") as file:
                    ano_fill = file.read()
                    
        #confere se o histórico existe e processa a informação
        if os.path.exists(os.path.join(pasta_global, "historico.txt")):
            with open(os.path.join(pasta_global, "historico.txt"), "r") as file:
                        historico = file.read()
                    
            relt.value = f'Nome: {nome_fill}\nData de nascimento: {dia_fill}\{mes_fill}\{ano_fill}\nTelefone: {tel_fill}\nE-mail: {email_fill}\n\nHistórico de glicemia:\n{historico}'
        else:
            relt.value = 'Histórico não encontrado ou excluído.'
            page.show_dialog(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído."), open=True,bgcolor=ft.Colors.RED))
        page.update()
    
    #submenus
    def send(_):
        ip_code = ft.TextField(label='Código Glicapp',hint_text='000.000.000.000',border_radius=20)
        
        def send_cancel(_):
            popup_send.open = False
            page.update()
            
        def enviar (e):
            host = ip_code.value
            porta = 12345

            try:
                # Criando o socket e conectando ao servidor
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.connect((host, porta))
                print(f"Conectado ao servidor {host}:{porta}")
                snack = ft.SnackBar(ft.Text(f"Conectado ao servidor {host}:{porta}"), open=True,bgcolor=ft.Colors.GREEN)
                page.show_dialog(snack)
                page.update()

                # Solicita a mensagem ao usuário
                mensagem = str(relt.value)
                with open(os.path.join(pasta_global,'base_historico.txt'),'r') as file:
                    historico_db = str  (file.read())
                # Envia a mensagem ao servidor
                s.sendall(mensagem.encode())
                s.sendall(b'')
                s.sendall(historico_db.encode())

                # Aguarda resposta do servidor
                resposta = s.recv(1024).decode()
                print("\033[32mResposta do servidor:\033[0m", resposta)
                

                s.close()
            except Exception as e:
                print(f"Erro ao conectar: {e}")
                snack = ft.SnackBar(ft.Text(f"Erro ao conectar: {e}"), open=True,bgcolor=ft.Colors.GREEN)
                page.show_dialog(snack)
                page.update()
                s.close()
            send_cancel(_)
                
        
        popup_send = ft.AlertDialog(bgcolor=ft.Colors.TRANSPARENT,barrier_color=ft.Colors.TRANSPARENT,
            content=
                ft.Container(
                        blur=(15,15),
                        bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                        margin=ft.Margin.only(top=4,left=4,right=4,bottom=4),
                        border_radius=ft.BorderRadius.all(20),
                        expand=True,
                        height=250,
                        width=400,
                        padding=ft.Padding.all(6),
                        content=ft.Column(
                            alignment=ft.MainAxisAlignment.START,
                            controls=[
                                ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                    ft.Icon(name=ft.Icons.DESCRIPTION_ROUNDED),
                                    ft.Text("Enviar relatório",size=20,weight=ft.FontWeight.BOLD),
                                    ft.IconButton(tooltip='certifique-se de que seu médico utililiza o "Glicapp para médicos"',icon=ft.Icons.INFO),
                                ]),
                                ft.Divider(height=1),
                                ft.Text('\n',size=5),
                                
                                ip_code,
                                
                                ft.Text('\n',expand=True),
                                
                                ft.Divider(height=1),
                                
                                ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                    ft.TextButton("Enviar",on_click=enviar),
                                    ft.TextButton("Cancelar",on_click=send_cancel),
                                ])
                                ])))

        page.overlay.append(popup_send)
        popup_send.open = True
        page.update()
        
    def copiar_texto(e):
        page.set_clipboard(relt.value)  # Copia o texto para a área de transferência
        page.show_dialog(ft.SnackBar(ft.Text("Texto copiado para área de transferência!"), open=True,bgcolor=ft.Colors.GREEN))
        toggle_sheet()
        page.update()
        
    header = ft.Container(
        margin=ft.Margin.only(top=30),
        content=ft.Container(
            padding=0,
            border_radius=ft.BorderRadius.all(20),
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon_color=ft.Colors.WHITE,
                        icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,
                        on_click=lambda _: go_glicapp(page),
                    ),
                    ft.Text(
                        value="Relatórios de Glicemia",
                        color=ft.Colors.WHITE,
                        size=23,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Icon(name=ft.Icons.DESCRIPTION_ROUNDED, color=ft.Colors.WHITE),
                ],
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
            ),
            height=50,
            alignment=ft.Alignment.CENTER,
        ),
    )
    page.add(header,ft.Text('\n',size=5))
    
    #elementos da página
    
    relt = ft.TextField(label="Relatório de glicemia:",multiline=True,read_only=True,expand=True,border_color=ft.Colors.with_opacity(0.0,ft.Colors.BLACK),border_radius=20)
    
    #elementos adicionais
    def toggle_sheet(e):
        sheet.open = not sheet.open
        page.update()

    sheet = ft.CupertinoBottomSheet(
        ft.CupertinoActionSheet(
            title=ft.Text("Ferramentas para os relatórios",size=15),
            cancel=ft.CupertinoActionSheetAction(
                content=ft.Text("Cancelar"), on_click=toggle_sheet
            ),
            actions=[
                ft.CupertinoActionSheetAction(
                    content=ft.Row(alignment=ft.MainAxisAlignment.START,controls=
                                   [ft.Icon(name=ft.Icons.COPY_ROUNDED),
                                    ft.Text("Copiar Histórico", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: copiar_texto(e),
                ),
                ft.CupertinoActionSheetAction(
                    content=ft.Row(alignment=ft.MainAxisAlignment.START,controls=
                                   [ft.Icon(name=ft.Icons.MONITOR_HEART_ROUNDED),
                                    ft.Text("Enviar para o(a) Médico(a)", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: send(e),
                ),
                
            ],
        )
    )

    page.overlay.append(sheet)
     
    page.add(ft.FloatingActionButton(icon=ft.Icons.BUILD_ROUNDED,on_click=toggle_sheet))
    
    #construção da página
    
    container_color = ft.colors.WHITE if page.platform_brightness == ft.Brightness.LIGHT else ft.Colors.BLACK87
    container = ft.Container(
        expand=True,
        margin=ft.Margin.all(-10),
        padding=ft.Padding.all(17),
        border_radius=ft.BorderRadius.only(top_left=35, top_right=35),
        bgcolor=container_color,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                relt,
            ]
        )
    )

    # Adicionando o elementos à página
    page.add(container)
    carregar_relatorio()
    page.update()
    

def graficos_f(page):
    header = ft.Container(
        margin=ft.Margin.only(top=30),
        content=ft.Container(
            padding=0,
            border_radius=ft.BorderRadius.all(20),
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon_color=ft.Colors.WHITE,
                        icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,
                        on_click=lambda _: go_glicapp(page),
                    ),
                    ft.Text(
                        value="Gráficos de glicemia",
                        color=ft.Colors.WHITE,
                        size=23,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Icon(name=ft.Icons.INSIGHTS, color=ft.Colors.WHITE),
                ],
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
            ),
            height=50,
            alignment=ft.Alignment.CENTER,
        ),
    )

    def read_and_process_file():
        rates = []
        file_path = os.path.join(pasta_global, "base_historico.txt")
        
        if os.path.exists(file_path):
            with open(file_path, 'r') as file:
                for line in file:
                    try:
                        rates.append(float(line.strip()))
                    except ValueError:
                        pass
        
        return rates

    def load_chart(e):
        data = read_and_process_file()
        
        if not data:
            page.add(header)
            page.add(ft.Text("Histórico não encontrado ou excluído.", size=16, weight=ft.FontWeight.BOLD))
            page.show_dialog(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído."), open=True,bgcolor=ft.Colors.RED))
            page.update()
            return
        
        media_rates = sum(data) / len(data)
        quantidade_taxas = len(data)
        
        data_points = [ft.LineChartDataPoint(i + 1, rate) for i, rate in enumerate(data)]
        
        data_series = [
            ft.LineChartData(
                data_points=data_points,
                stroke_width=3,
                color=ft.colors.LIGHT_BLUE,
                curved=True,
                stroke_cap_round=True,
            ),
        ]
        
        chart = ft.LineChart(
            data_series=data_series,
            tooltip_bgcolor=ft.colors.with_opacity(0.0, ft.colors.GREY_100),
            width=350,
            height=260,
        )
        
        media_text = ft.Text(f"Média: {media_rates:.2f}", size=14, weight=ft.FontWeight.BOLD)
        quantidade_text = ft.Text(f"Taxas salvas: {quantidade_taxas}", size=14, weight=ft.FontWeight.BOLD)
        vg = ft.Text("Visão geral:", size=25, weight=ft.FontWeight.BOLD)
        
        page.clean()
        page.add(header, ft.Text('\n', size=5))
        
        container_color = ft.colors.WHITE if page.platform_brightness == ft.Brightness.LIGHT else ft.Colors.BLACK87
        page.update()
        
        container = ft.Container(
            expand=True,
            margin=ft.Margin.all(-10),
            padding=ft.Padding.all(17),
            border_radius=ft.BorderRadius.only(top_left=35, top_right=35),
            bgcolor=container_color,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.START,
                controls=[vg, media_text, quantidade_text, chart]
            )
        )
        
        page.add(container)
    
    load_chart(e=None)
  
def hipoe(page):
    # Caminho do arquivo de histórico
    arquivo_historico = os.path.join(pasta_global, "historico_hipoe.txt")
    def excluir_historico_hipoe(_):
        def confirmar_exclusao_hipoe(_):
            if os.path.exists(arquivo_historico):
                os.remove(arquivo_historico)
            page.show_dialog(ft.SnackBar(content=ft.Text("Histórico excluído com sucesso!"),bgcolor=ft.Colors.GREEN))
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
                            margin=ft.Margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.BorderRadius.all(20),
                            expand=True,
                            height=360,
                            width=400,
                            padding=ft.Padding.all(6),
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
        margin=ft.Margin.only(top=30),
        content=ft.Container(
            padding=0,border_radius=ft.BorderRadius.all(20),
            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    ft.IconButton(icon_color=ft.Colors.WHITE,icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,on_click=lambda _: go_glicapp(page)),
                    ft.Text(value="Extremos de glicemia",color=ft.Colors.WHITE,size=23,weight=ft.FontWeight.BOLD,text_align=ft.TextAlign.CENTER),
                    ft.Icon(name=ft.Icons.LOCAL_FIRE_DEPARTMENT,size=30,color=ft.Colors.WHITE)],
            ),
            height=50,width=400
        ),
    )
    page.add(header,ft.Text('\n',size=5))

    #campos de entrada
    taxa_hipoe = ft.TextField(label="Taxa", keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    obs = ft.TextField(label="Observação",border_radius=20)

    linehipoe1 = ft.Column(controls=[taxa_hipoe, obs])

    #linha de botões 1
    hipoebutton1 = (
        ft.Row(
            controls=[ft.ElevatedButton(icon=ft.Icons.SAVE, text="Salvar", on_click=registro_hipoe)]
        )
    )

    #campo de histórico
    hipoe_texto = ft.TextField(label="Histórico de Extremos",value="",height=340,width=365,read_only=True,multiline=True,expand=True,border_color=ft.Colors.with_opacity(0.0,ft.Colors.BLACK),border_radius=20)
    carregar_historico()

    #linha de botões 2
    hipoebutton2 = (ft.Row(controls=[
        ft.ElevatedButton("Excluir histórico",icon=ft.Icons.DELETE, on_click=excluir_historico_hipoe),
    ]))
    
    # Definir cor do container com base no brilho do sistema
    if page.platform_brightness == ft.Brightness.LIGHT:
        container_color = ft.colors.WHITE
    else:
        container_color = ft.Colors.BLACK87


    page.add(
        ft.Container(
            expand=True,
            margin=ft.Margin.all(-10),
            padding=ft.Padding.all(17),
            border_radius=ft.BorderRadius.only(top_left=35, top_right=35),
            bgcolor=container_color,
            alignment=ft.Alignment.CENTER,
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
def configs(page):
    
    #configuração de edição de dados
    def editar_dados (_):
        nome_fill = ft.TextField(label='Insira seu nome',keyboard_type=ft.KeyboardType.TEXT,color=ft.Colors.BLACK,border_radius=20)
        tel_fill = ft.TextField(label='Telefone',hint_text="(00) 00000-0000",keyboard_type=ft.KeyboardType.PHONE,color=ft.Colors.BLACK,border_radius=20)
        email_fill = ft.TextField(label='E-mail',keyboard_type=ft.KeyboardType.EMAIL,color=ft.Colors.BLACK,border_radius=20)
        #ler informações de login
        with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
                    nome_fill.value = file.read()
        with open(os.path.join(pasta_global, "telefone.txt"), "r") as file:
                    tel_fill.value = file.read()
        with open(os.path.join(pasta_global, "email.txt"), "r") as file:
                    email_fill.value = file.read()
        #função de salvar dados editados
        def salvar_dados (_):
            with open(os.path.join(pasta_global, "nome.txt"), "w") as file:
                file.write(nome_fill.value)
            with open(os.path.join(pasta_global, "telefone.txt"), "w") as file:
                file.write(tel_fill.value)
            with open(os.path.join(pasta_global, "email.txt"), "w") as file:
                file.write(email_fill.value)
            editar_config.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"{nome_fill.value}, seus dados foram salvos com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()

    
    #cancelar configuração
        def cancel_editar_config(_):
            editar_config.open = False
            page.update()
        #pop up de configuração
        editar_config = ft.AlertDialog(bgcolor=ft.Colors.TRANSPARENT,barrier_color=ft.Colors.TRANSPARENT,
                content=
                    ft.Container(
                            blur=(15,15),
                            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                            margin=ft.Margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.BorderRadius.all(20),
                            expand=True,
                            height=400,
                            width=400,
                            padding=ft.Padding.all(6),
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.START,
                                controls=[
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                        ft.Icon(name=ft.Icons.DATA_USAGE_ROUNDED),
                                        ft.Text("Editar dados",size=17,weight=ft.FontWeight.BOLD),
                                        ft.IconButton(tooltip='Você pode editar seus dados sempre que quiser!',icon=ft.Icons.INFO),
                                    ]),
                                    ft.Divider(height=1),
                                    ft.Text('\n',size=5),
                                    ft.Container(
                                        expand=False,
                                        margin=ft.Margin.only(top=0,left=0,right=0,bottom=0),
                                        
                                        bgcolor=ft.Colors.with_opacity(0.9,ft.Colors.WHITE70),
                                        blur=(15,15),
                                        scale=0.95,
                                        
                                        border_radius=ft.BorderRadius.all(20),
                                        padding=10,
                                        alignment=ft.Alignment.top_center,
                                        content=ft.Column(controls=[
                                            nome_fill,
                                            tel_fill,
                                            email_fill,
                                    ])),
                
                                    
                                    ft.Text('\n',expand=False),
                                    
                                    ft.Divider(height=1),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                        ft.TextButton("Cancelar",on_click=cancel_editar_config),
                                        ft.TextButton("Salvar",on_click=salvar_dados),
                                    ])
                                    ])))
        page.overlay.append(editar_config)
        editar_config.open = True
        page.update()
    #configuração da cor do fundo da página

    def color_config(_):
        #função da mudança das cores
        def color_light_blue (_):
            cor_pagina = "LIGHT_BLUE"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_rosa (_):
            cor_pagina = "PINK_400"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_laranja (_):
            cor_pagina = "ORANGE"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_purple (_):
            cor_pagina = "PURPLE_200"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_indigo (_):
            cor_pagina = "INDIGO_800"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_vinho (_):
            cor_pagina = "PINK_ACCENT_700"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_red (_):
            cor_pagina = "RED"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_verde (_):
            cor_pagina = "LIGHT_GREEN_ACCENT_400"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_red2 (_):
            cor_pagina = "RED_200"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()
        def color_pink2 (_):
            cor_pagina = "PINK_200"  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.show_dialog(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()

        #cancelar configuração
        def cancel_color_config(_):
            popup_color.open = False
            page.update()
        #pop up de configuração
        popup_color = ft.AlertDialog(bgcolor=ft.Colors.TRANSPARENT,barrier_color=ft.Colors.TRANSPARENT,
                content=
                    ft.Container(
                            blur=(15,15),
                            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                            margin=ft.Margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.BorderRadius.all(20),
                            expand=True,
                            height=540,
                            width=400,
                            padding=ft.Padding.all(6),
                            content=ft.Column(scroll=ft.ScrollMode.ADAPTIVE,
                                alignment=ft.MainAxisAlignment.START,
                                controls=[
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                        ft.Icon(name=ft.Icons.FORMAT_COLOR_FILL_ROUNDED),
                                        ft.Text("Alterar cor de funfo",size=15,weight=ft.FontWeight.BOLD),
                                        ft.IconButton(tooltip='Personaize seu aplicativo de acompanhamento do diabetes!!',icon=ft.Icons.INFO),
                                    ]),
                                    ft.Divider(height=1),
                                    
                                    ft.Column(scroll=ft.ScrollMode.ALWAYS, spacing=3, controls=[
                                        ft.ElevatedButton(text='Azul claro (padrão)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.LIGHT_BLUE,on_click=color_light_blue,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Rosa (Liz)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PINK_400,on_click=color_rosa,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Rosa claro (Cristine)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PINK_200,on_click=color_pink2,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Roxo (Kira)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PURPLE_200,on_click=color_purple,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Indigo (Naju)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.INDIGO_800,on_click=color_indigo,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Laranja (Lulu e Jiji)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.ORANGE,on_click=color_laranja,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Vinho (Lúcia)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PINK_ACCENT_700,on_click=color_vinho,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Verde (Mauro)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.LIGHT_GREEN_ACCENT_400,on_click=color_verde,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Vermelho (Lucimary)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.RED,on_click=color_red,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Vermelho claro (Cris)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.RED_200,on_click=color_red2,bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        
                                    ]),
                                    
                                    ft.Text('\n',expand=True),
                                    
                                    ft.Divider(height=1),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                        ft.TextButton("Cancelar",on_click=cancel_color_config),
                                    ])
                                    ])))
        page.overlay.append(popup_color)
        popup_color.open = True
        page.update()

    #página
    header = ft.Container(
        margin=ft.Margin.only(top=30),
        content=ft.Container(
            padding=0,border_radius=ft.BorderRadius.all(20),
            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    ft.IconButton(icon_color=ft.Colors.WHITE,icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,on_click=lambda _: go_glicapp(page)),
                    ft.Text(value="Configurações do app",color=ft.Colors.WHITE,size=23,weight=ft.FontWeight.BOLD,text_align=ft.TextAlign.CENTER),
                    ft.Icon(name=ft.Icons.SETTINGS,color=ft.Colors.GREY,size=30,)],
            ),
            height=50,width=400
        ),
    )
    page.add(header,ft.Text('\n',size=5))
    


    #construção da página
    page.add(ft.Column(spacing=10,controls=[
        ft.Divider(height=0.5),
        ft.ElevatedButton(text='Cor de fundo',icon=ft.Icons.COLOR_LENS_ROUNDED,width=200,on_click=color_config),
        ft.Divider(height=0.5),
        ft.ElevatedButton(text='Editar dados',icon=ft.Icons.INFO_ROUNDED,width=200,on_click=editar_dados),
        ft.Divider(height=0.5),
    ]))

#página principal
def glicapp(page):
   
    #ir para paginas

    def go_hipoe(e):
        page.clean()
        hipoe(page)
        page.drawer.open = False
        page.update()

    def go_graficos (e):
        page.clean()
        graficos_f(page)
        page.scollable = 'false'
        page.drawer.open = False
        page.update()
    
    def go_relatorio (page):
        page.clean()
        relatorio(page)
        page.scollable = 'false'
        page.drawer.open = False
        page.update()
        
    
    def go_configs (page):
        page.clean()
        configs(page)
        page.scollable = 'false'
        page.drawer.open = False
        page.update()
        
    def go_notas_rapidas(page):
        page.clean()
        notas_rapidas(page)
        page.scollable = 'false'
        page.drawer.open = False
        page.update()
        
    #ler informações de login
    with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
                nome_variavel = file.read()
    with open(os.path.join(pasta_global, "telefone.txt"), "r") as file:
                telefone_variavel = file.read()
    with open(os.path.join(pasta_global, "email.txt"), "r") as file:
                email_variavel = file.read()

    arquivo_cor = os.path.join(pasta_global, "page_bgcolor.txt")

    if os.path.exists(arquivo_cor):
        with open(arquivo_cor, "r") as file:
            cor_pagina = file.read().strip()
            page.bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.LIGHT_BLUE)  # Se a cor for inválida, usa preto como fallback
    else:
        cor_pagina = "LIGHT_BLUE"  # Apenas o nome da cor, sem "ft.Colors."
        page.bgcolor = getattr(ft.Colors, cor_pagina, ft.colors.BLACK)
        with open(arquivo_cor, "w") as file:
            file.write(cor_pagina)  # Salva só o nome da cor

    


    if page.platform_brightness == ft.Brightness.LIGHT:
        drawer_color = ft.colors.WHITE70
        drawer_opacity = float(0.6)
    else:
        drawer_color = ft.Colors.GREY_900
        drawer_opacity = float(0.6)
        
   
        
    #menu
    drawer = ft.NavigationDrawer(bgcolor=ft.Colors.TRANSPARENT,
            controls=[
                
                ft.Container(
                    blur=(10,15),
                    bgcolor=ft.Colors.WHITE.with_opacity(drawer_opacity,drawer_color),
                    margin=ft.Margin.only(top=4,left=4,right=4,bottom=4),
                    border_radius=ft.BorderRadius.all(20),
                    expand=True,
                    height=800,
                    padding=ft.Padding.all(6),
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.START,
                        controls=[
                                ft.Container(
                                    expand=False,
                                    margin=ft.Margin.only(top=0,left=0,right=0,bottom=0),
                                    height=180,
                                    bgcolor=ft.Colors.with_opacity(0.9,ft.Colors.WHITE70),
                                    blur=(15,15),
                                    scale=0.95,
                                    
                                    border_radius=ft.BorderRadius.all(20),
                                    padding=10,
                                    alignment=ft.Alignment.top_center,
                                    content=ft.Column(controls=[
                                        ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                            controls=[
                                                ft.Icon(name=system_icon, size=30, color=ft.Colors.BLUE),
                                                ft.Text(value="Menu",size=28,color=ft.Colors.BLACK,weight=ft.FontWeight.BOLD,text_align=ft.TextAlign.CENTER),
                                                ft.IconButton(icon=ft.Icons.SETTINGS,icon_color=ft.Colors.GREY,icon_size=30,on_click=lambda _: go_configs(page)),
                                                    ],
                                                ),
                                        ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,expand=True,controls=[
                                            ft.Column(alignment=ft.MainAxisAlignment.START,controls=[
                                                ft.Text(f'Nome: {nome_variavel}',size=11,color=ft.Colors.GREY_900,weight=ft.FontWeight.BOLD),
                                                ft.Text(f'Telefone: {telefone_variavel}',size=11,color=ft.Colors.GREY_900,weight=ft.FontWeight.BOLD),
                                                ft.Text(f'E-mail: {email_variavel}',size=11,color=ft.Colors.GREY_900,weight=ft.FontWeight.BOLD),
                                            ]),
                                        ]
                                        ),
                                        
                                        ],
                                )),
                                ft.Container(margin=ft.Margin.only(top=10,left=25,right=24),content=ft.Column(
                                    controls=[
                                        ft.Row(controls=[
                                            ft.Column(controls=[ft.Icon(scale=1.15,name=ft.Icons.LOCAL_FIRE_DEPARTMENT)]),
                                            ft.Column(controls=[ft.TextButton(scale=1.15,height=40,text='Extremos de glicemia',on_click=lambda _: go_hipoe(page))])
                                        ]),
                                        ft.Divider(height=0.5),
                                        ft.Row(controls=[
                                            ft.Column(controls=[ft.Icon(scale=1.15,name=ft.Icons.INSIGHTS)]),
                                            ft.Column(controls=[ft.TextButton(scale=1.15,height=40,text='Gráficos de glicemia',on_click=lambda _: go_graficos(page))])
                                        ]),
                                        ft.Divider(height=0.5),
                                        ft.Row(controls=[
                                            ft.Column(controls=[ft.Icon(scale=1.15,name=ft.Icons.DESCRIPTION_ROUNDED)]),
                                            ft.Column(controls=[ft.TextButton(scale=1.15,height=40,text='Relatório de glicemia',on_click=lambda _: go_relatorio(page))])
                                        ]),
                                        ft.Divider(height=0.5),
                                        ft.Row(controls=[
                                            ft.Column(controls=[ft.Icon(scale=1.15,name=ft.Icons.EDIT_NOTE_ROUNDED)]),
                                            ft.Column(controls=[ft.TextButton(scale=1.15,height=40,text='Notas rápidas',on_click=lambda _: go_notas_rapidas(page))])
                                        ]),
                                        ft.Divider(height=0.5),
                        ])),
]))])

    def open_drawer(e):
        e.control.page.drawer = drawer
        drawer.open = True
        e.control.page.update()
    #container da ui superior
    page.add(ft.Container(
        margin=ft.Margin.only(top=30), 
        content=ft.Container(padding=0,border_radius=ft.BorderRadius.all(10),alignment=ft.Alignment.CENTER,
            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_AROUND,controls=[
                    ft.IconButton(icon=ft.Icons.MENU_ROUNDED,on_click=open_drawer,icon_color=ft.Colors.WHITE,icon_size=30),
                    ft.Text(value="Controle do diabetes",size=23, weight=ft.FontWeight.BOLD,color=ft.Colors.WHITE),
                    ft.Icon(name=ft.Icons.HOME_ROUNDED,color=ft.Colors.WHITE,size=30),
                    ],
            ),expand=True,
            height=50)))
    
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
        expand=True,border_radius=20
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
            if taxa1 > meta1:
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
            page.show_dialog(ft.SnackBar(ft.Text("Histórico excluído com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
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
                            margin=ft.Margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.BorderRadius.all(20),
                            expand=True,
                            height=370,
                            width=400,
                            padding=ft.Padding.all(6),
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
    taxa = ft.TextField(label="Taxa", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    carb = ft.TextField(label="Carboidratos", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    fsi = ft.TextField(label="FSI", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    ric = ft.TextField(label="RIC", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    meta = ft.TextField(label="Meta", value="", height=50,width=165,expand=True, keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    result = ft.TextField(label="Unidades de insulina", value="", height=50,width=165,expand=True, read_only=True,border_radius=20)
    obs = ft.TextField(label="Observações", value="", height=50,multiline=True, keyboard_type=ft.KeyboardType.TEXT,text_size=15,border_radius=20)

    # Carregar os valores salvos para RIC, FSI e META
    carregar_RIC_FSI_META()

    # Layout da página
    layout1 = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[ 
                ft.Column(controls=[taxa, fsi, meta]), 
                ft.Column(controls=[carb, ric, result]), 
    ])


    # Botões de cálculo e salvar valores
    calcular = ft.ElevatedButton("Calcular",icon=ft.Icons.CALCULATE, on_click=calculo)
    uibutton1 = ft.Row(spacing=15, controls=[calcular])

    #action sheet
        
    
    
    
    
    def toggle_sheet(e):
        sheet.open = not sheet.open
        page.update()
    def copiar_texto(e):
        page.set_clipboard(historico_tela.value)  # Copia o texto para a área de transferência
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
    
    page.add(
        ft.FloatingActionButton(
            icon=ft.Icons.BUILD_ROUNDED,
            on_click=toggle_sheet,
        )
    )

    
    # Definir cor do container com base no brilho do sistema
    if page.platform_brightness == ft.Brightness.LIGHT:
        container_color = ft.colors.WHITE
    else:
        container_color = ft.Colors.BLACK87

    page.add(
        ft.Container(
            expand=True,
            margin=ft.Margin.all(-10),
            padding=ft.Padding.all(17),
            border_radius=ft.BorderRadius.only(top_left=35, top_right=35),
            bgcolor=container_color,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    layout1,
                    obs,
                    uibutton1,
                    historico_tela,
                ]
            )
        )
    )

    
   

    page.update()

def login_page_1(page):
    page.bgcolor = ft.Colors.LIGHT_BLUE
    def login_process(e):
        login_list = [dia_n.value, mes_n.value, ano_n.value, nome_fill.value, tel_fill.value, email_fill.value]
        
        # Verifica se algum campo está vazio
        if any(not campo.strip() for campo in login_list):
            page.show_dialog(ft.SnackBar(ft.Text("Preencha todos os campos corretamente!"), open=True,bgcolor=ft.Colors.RED))
        else:
            # Salva os dados em um arquivo de texto na pasta_global
            with open(os.path.join(pasta_global, "dia_nascimento.txt"), "w") as file:
                file.write(dia_n.value)
            with open(os.path.join(pasta_global, "mes_nascimento.txt"), "w") as file:
                file.write(mes_n.value)
            with open(os.path.join(pasta_global, "ano_nascimento.txt"), "w") as file:
                file.write(ano_n.value)
            with open(os.path.join(pasta_global, "nome.txt"), "w") as file:
                file.write(nome_fill.value)
            with open(os.path.join(pasta_global, "telefone.txt"), "w") as file:
                file.write(tel_fill.value)
            with open(os.path.join(pasta_global, "email.txt"), "w") as file:
                file.write(email_fill.value)
            # Defina o endpoint da API

            bem_vindo_glicapp(page)
        
        page.update()


    header = ft.Container(
        margin=ft.Margin.only(top=30,left=10),
        content=ft.Container(
            padding=0,border_radius=ft.BorderRadius.all(20),
            content=ft.Row(alignment=ft.MainAxisAlignment.START,
                controls=[
                    ft.Text(value="Bem vindo(a) ao Glicapp!",color=ft.Colors.WHITE,size=23,weight=ft.FontWeight.BOLD),
                ],
            ),
            height=50,
        ),
    )
    #entrada da página
    dia_n = ft.TextField(label='Dia',hint_text="00",width=105,keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    mes_n = ft.TextField(label='Mês',hint_text="00",width=105,keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    ano_n = ft.TextField(label='Ano',hint_text="0000",width=105,keyboard_type=ft.KeyboardType.NUMBER,border_radius=20)
    data_fill = ft.Row(spacing=10,alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[dia_n,mes_n,ano_n],border_radius=20)


    nome_fill = ft.TextField(label='Insira seu nome',border_radius=20)
    tel_fill = ft.TextField(label='Telefone',hint_text="(00) 00000-0000",keyboard_type=ft.KeyboardType.PHONE,border_radius=20)
    email_fill = ft.TextField(label='E-mail',keyboard_type=ft.KeyboardType.EMAIL,border_radius=20)
    #outros elementos
    aviso = ft.TextField(expand=True,multiline=True,read_only=True,value='Aviso Importante!\n\nO uso deste aplicativo sem recomendação médica ou sem os dados essenciais (RIC, FSI e META glicêmica) para contagem de carboidratos pode resultar em cálculos incorretos.\n\nConsulte um profissional de saúde antes de utilizar o app.\n\nSeus dados serão salvos para serem utilizados em relatóricos personalizados para o profissional da sua escolha cso use o "Glicapp para Médicos".',border_radius=20)
    
    #botões
    prosseguir_btn = ft.ElevatedButton(icon=ft.Icons.ARROW_CIRCLE_RIGHT,text='Continuar',width=300,on_click=login_process)
    linebtn = ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[prosseguir_btn])
    
    #construção da página
    page.add(header,ft.Text('\n',size=5))
    if page.platform_brightness == ft.Brightness.LIGHT:
        container_color = ft.colors.WHITE
    else:
        container_color = ft.Colors.BLACK87

    page.add(
        ft.Container(
            expand=True,
            margin=ft.Margin.all(-10),
            padding=ft.Padding.all(17),
            border_radius=ft.BorderRadius.only(top_left=35, top_right=35),
            bgcolor=container_color,
            alignment=ft.Alignment.top_center,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.START,
                controls=[
                    ft.Text('  Seus dados serão salvos localmente.',size=15,weight=ft.FontWeight.BOLD),
                    nome_fill,
                    email_fill,
                    tel_fill,
                    ft.Text('  Data de nascimento.',size=15,weight=ft.FontWeight.BOLD),
                    data_fill,
                    ft.Icon(name=ft.Icons.WARNING_ROUNDED,color=ft.Colors.RED),
                    aviso, 
                    linebtn       
                ]
            )
        )
    )


def main (page= ft.Page):
    page.title = "Glicapp"
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.window.width = 400
    page.window.height = 700
    page.window.maximizable = True
    page.window.resizable = True
    page.scroll = 'none'
    arquivos = ['nome.txt', 'dia_nascimento.txt', 'mes_nascimento.txt', 'ano_nascimento.txt', 'telefone.txt', 'email.txt']
    # Verifica se todos os arquivos existem no diretório especificado
    todos_existem = all(os.path.exists(os.path.join(pasta_global, arquivo)) for arquivo in arquivos)

    if not todos_existem:
        for arquivo in arquivos:
            caminho_arquivo = os.path.join(pasta_global, arquivo)
            if os.path.exists(caminho_arquivo):
                os.remove(caminho_arquivo)
        login_page_1(page)
    else:
        bem_vindo_glicapp(page)

ft.app(target=main,assets_dir='assets')