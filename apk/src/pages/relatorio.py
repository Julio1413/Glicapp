import flet as ft
import flet as ft
import socket
import os
from fpdf import FPDF
import pages.brightness
import pages.pasta_global
import pages.home
import datetime as dt

pasta_global = pages.pasta_global.pasta_global()

def relatorio(page):
    page.clean()

    # Declarar FilePicker e configurar callback depois
    file_picker = ft.FilePicker()
    page.overlay.append(file_picker)
    page.update()

    def on_result_pdf(e: ft.FilePickerResultEvent):
        if e.path:
            try:
                with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
                    nome = file.read()
                with open(os.path.join(pasta_global, "telefone.txt"), "r") as file:
                    telefone = file.read()
                with open(os.path.join(pasta_global, "email.txt"), "r") as file:
                    email = file.read()
                with open(os.path.join(pasta_global, "dia_nascimento.txt"), "r") as file:
                    dia = file.read()
                with open(os.path.join(pasta_global, "mes_nascimento.txt"), "r") as file:
                    mes = file.read()
                with open(os.path.join(pasta_global, "ano_nascimento.txt"), "r") as file:
                    ano = file.read()
                with open(os.path.join(pasta_global, "historico.txt"), "r") as file:
                    historico = file.read()

                data_nasc = f"{dia}/{mes}/{ano}"

                pdf = FPDF()
                pdf.set_auto_page_break(auto=True, margin=15)
                pdf.add_page()
                pdf.set_font("Arial", size=12)
                pdf.cell(200, 10, txt=f"Nome: {nome}", ln=True)
                pdf.cell(200, 10, txt=f"E-mail: {email}", ln=True)
                pdf.cell(200, 10, txt=f"Telefone: {telefone}", ln=True)
                pdf.cell(200, 10, txt=f"Data de nascimento: {data_nasc}", ln=True)
                pdf.cell(200, 10, txt=f"Relatório gerado: {dt.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", ln=True)
                pdf.ln(5)
                pdf.set_font("Arial", style="B", size=12)
                pdf.cell(200, 10, txt="Histórico de Glicemia:", ln=True)
                pdf.set_font("Arial", size=11)

                col_width = 90
                line_height = 8
                margin = 10
                x_left = margin
                x_right = margin + col_width + 10
                y = pdf.get_y()
                col = 0

                for line in historico.strip().splitlines():
                    if col == 0:
                        if y > 270:
                            pdf.add_page()
                            y = 10
                        pdf.set_xy(x_left, y)
                        pdf.multi_cell(col_width, line_height, line)
                        y = pdf.get_y()
                        col = 1
                    else:
                        pdf.set_xy(x_right, y)
                        pdf.multi_cell(col_width, line_height, line)
                        y = pdf.get_y()
                        col = 0

                pdf.output(e.path)
                page.snack_bar = ft.SnackBar(ft.Text("PDF gerado com sucesso!"), bgcolor=ft.Colors.GREEN)
            except Exception as erro:
                page.snack_bar = ft.SnackBar(ft.Text(f"Erro ao gerar PDF: {erro}"), bgcolor=ft.Colors.RED)
            page.snack_bar.open = True
            page.update()

    file_picker.on_result = on_result_pdf

    def salvar_pdf(_: ft.ControlEvent):
        file_picker.save_file(
            dialog_title="Salvar Relatório em PDF",
            file_name="relatorio_glicemia.pdf",
            allowed_extensions=["pdf"]
        )

    # ...
    # AQUI VOCÊ CONTINUA COM O RESTO DO SEU CÓDIGO DA INTERFACE NORMALMENTE
    # Adicione o item no CupertinoActionSheet:
    sheet = ft.CupertinoBottomSheet(
        ft.CupertinoActionSheet(
            title=ft.Text("Ferramentas para os relatórios", size=15),
            cancel=ft.CupertinoActionSheetAction(
                content=ft.Text("Cancelar"), on_click=lambda e: toggle_sheet(e)
            ),
            actions=[
                ft.CupertinoActionSheetAction(
                    content=ft.Row(alignment=ft.MainAxisAlignment.START, controls=[
                        ft.Icon(name=ft.Icons.PICTURE_AS_PDF_ROUNDED),
                        ft.Text("Exportar como PDF", expand=True)
                    ]),
                    on_click=salvar_pdf
                )
            ]
        )
    )
    page.overlay.append(sheet)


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
            page.open(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído."), open=True,bgcolor=ft.Colors.RED))
        page.update()
    
    #submenus
    def send(_):
        ip_code = ft.TextField(label='Código Glicapp',hint_text='000.000.000.000')
        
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
                page.open(snack)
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
                page.open(snack)
                page.update()
                s.close()
            send_cancel(_)
                
        
        popup_send = ft.AlertDialog(bgcolor=ft.Colors.TRANSPARENT,barrier_color=ft.Colors.TRANSPARENT,
            content=
                ft.Container(
                        blur=(15,15),
                        bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                        margin=ft.margin.only(top=4,left=4,right=4,bottom=4),
                        border_radius=ft.border_radius.all(20),
                        expand=True,
                        height=250,
                        width=400,
                        padding=ft.padding.all(6),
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
        page.open(ft.SnackBar(ft.Text("Texto copiado para área de transferência!"), open=True,bgcolor=ft.Colors.GREEN))
        toggle_sheet(e)
        page.update()


    
    header = ft.Container(
        margin=ft.margin.only(top=30),
        content=ft.Container(
            padding=0,
            border_radius=ft.border_radius.all(20),
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon_color=ft.Colors.WHITE,
                        icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,
                        on_click=lambda _: pages.home.inicial(page),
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
            alignment=ft.alignment.center,
        ),
    )
    page.add(header,ft.Text('\n',size=5))
    
    #elementos da página
    
    relt = ft.TextField(label="Relatório de glicemia:",multiline=True,read_only=True,expand=True,border_color=ft.Colors.with_opacity(0.0,ft.Colors.BLACK))
    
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
                ft.CupertinoActionSheetAction(
                    content=ft.Row(alignment=ft.MainAxisAlignment.START,controls=
                                   [ft.Icon(name=ft.Icons.PICTURE_AS_PDF_ROUNDED),
                                    ft.Text("Gerar PDF com relatório", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: salvar_pdf(page),
                ),
                
            ],
        )
    )

    page.overlay.append(sheet)
     
    page.floating_action_button = ft.FloatingActionButton(icon=ft.Icons.BUILD_ROUNDED,on_click=toggle_sheet)
    
    #construção da página
    
    container_color = pages.brightness.brightness(page)
    container = ft.Container(
        expand=True,
        margin=ft.margin.all(-10),
        padding=ft.padding.all(17),
        border_radius=ft.border_radius.only(top_left=35, top_right=35),
        bgcolor=container_color,
        alignment=ft.alignment.center,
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