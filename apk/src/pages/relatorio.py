import flet as ft
import flet as ft
import socket
import os
import pages.brightness
import pages.pasta_global
import pages.home
import datetime as dt
import requests 
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, NextPageTemplate, PageBreak
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER
import os  
import segno
pasta_global = pages.pasta_global.pasta_global()

def relatorio(page):
    page.clean()

    def salvar_pdf(e):
        try:
            with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
                nome = file.read().strip()
            with open(os.path.join(pasta_global, "telefone.txt"), "r") as file:
                telefone = file.read().strip()
            with open(os.path.join(pasta_global, "email.txt"), "r") as file:
                email = file.read().strip()
            with open(os.path.join(pasta_global, "dia_nascimento.txt"), "r") as file:
                dia = file.read().strip()
            with open(os.path.join(pasta_global, "mes_nascimento.txt"), "r") as file:
                mes = file.read().strip()
            with open(os.path.join(pasta_global, "ano_nascimento.txt"), "r") as file:
                ano = file.read().strip()
            with open(os.path.join(pasta_global, "historico.txt"), "r") as file:
                historico = file.read().strip()

            data_nasc = f"{dia}/{mes}/{ano}"

            caminho_pdf = os.path.join(pasta_global, "relatorio_glicemia.pdf")

            # Estilos
            styles = getSampleStyleSheet()
            normal = styles["Normal"]
            centered_title = ParagraphStyle(
                name="CenteredTitle",
                parent=styles["Title"],
                alignment=TA_CENTER,
                spaceAfter=20
            )

            footer_style = ParagraphStyle(
                name="Footer",
                parent=styles["Normal"],
                fontSize=10,
                spaceBefore=2
            )

            # Documento
            pdf = BaseDocTemplate(
                caminho_pdf,
                pagesize=A4,
                leftMargin=2 * cm,
                rightMargin=2 * cm,
                topMargin=2 * cm,
                bottomMargin=2 * cm
            )

            # Frames
            frame_full = Frame(pdf.leftMargin, pdf.bottomMargin, pdf.width, pdf.height, id='frame_full')

            # Duas colunas para páginas internas
            col_spacing = 1 * cm
            col_width = (pdf.width - col_spacing) / 2
            frame1 = Frame(pdf.leftMargin, pdf.bottomMargin, col_width, pdf.height, id='col1')
            frame2 = Frame(pdf.leftMargin + col_width + col_spacing, pdf.bottomMargin, col_width, pdf.height, id='col2')

            # Templates
            template_capa = PageTemplate(id='pagina_capa', frames=[frame_full])
            template_colunas = PageTemplate(id='paginas_colunas', frames=[frame1, frame2])

            pdf.addPageTemplates([template_capa, template_colunas])

            # Conteúdo do PDF
            conteudo = []

            # ----------- Capa -----------
            conteudo.append(Spacer(1, 9 * cm))
            conteudo.append(Paragraph("Relatório de Glicemia", centered_title))
            conteudo.append(Spacer(1, 7 * cm))
            conteudo.append(Paragraph(f"\n \n \n \n \n", centered_title))

            # Rodapé da capa com informações do usuário
            conteudo.append(Paragraph(f"Nome: {nome}", footer_style))
            conteudo.append(Paragraph(f"E-mail: {email}", footer_style))
            conteudo.append(Paragraph(f"Telefone: {telefone}", footer_style))
            conteudo.append(Paragraph(f"Data de nascimento: {data_nasc}", footer_style))
            conteudo.append(Paragraph(f"Relatório gerado: {dt.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", footer_style))


            # Mudar para template de colunas e nova página
            conteudo.append(NextPageTemplate('paginas_colunas'))
            conteudo.append(PageBreak())

            # ----------- Histórico em colunas -----------

            # Título do histórico (página 2 em diante)
            conteudo.append(Paragraph("Histórico de Glicemia:", styles["Heading2"]))
            conteudo.append(Spacer(1, 6))

            blocos = [b.strip() for b in historico.strip().split("----------") if b.strip()]
            for bloco in blocos:
                for linha in bloco.splitlines():
                    conteudo.append(Paragraph(linha, normal))
                conteudo.append(Spacer(1, 10))

            # Gerar PDF
            pdf.build(conteudo)

            # Upload para Gofile
            with open(caminho_pdf, "rb") as f:
                files = {'file': ("relatorio_glicemia.pdf", f)}
                resposta = requests.post("https://store1.gofile.io/uploadFile", files=files)

            if resposta.status_code == 200 and resposta.json()["status"] == "ok":
                link = resposta.json()["data"]["downloadPage"]
                #qr code
                qr = segno.make_qr(link)
                qr.save(os.path.join(pasta_global, "qrcode_relatorio.png"),scale=20)
                page.add(ft.SnackBar(ft.Text("PDF enviado com sucesso!"), bgcolor=ft.Colors.GREEN, open=True))
                def copy_link(e):
                    page.set_clipboard(link)
                    page.add(ft.SnackBar(ft.Text('Texto copiado para área de transferência!'),open=True,bgcolor=ft.Colors.GREEN))
                    page.update()    
                #alert dialog
                def fechar (e):
                    dialog.open = False
                    page.update()
                dialog = ft.AlertDialog(scrollable=ft.ScrollMode.ALWAYS,bgcolor=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),barrier_color=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),
                    content=ft.Container(
                                    blur=(15,15),
                                    bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                                    margin=ft.margin.only(top=4,left=4,right=4,bottom=4),
                                    border_radius=ft.border_radius.all(20),
                                    width = 400,
                                    height = 500,
                                    padding=ft.padding.all(6),
                                    content=ft.Column(
                                        alignment=ft.MainAxisAlignment.START,
                                        controls=[
                                            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                                ft.Icon(name=ft.Icons.QR_CODE_ROUNDED),
                                                ft.Text("Relatório de Glicemia",size=12,weight=ft.FontWeight.BOLD),
                                                ft.IconButton(tooltip='Compartilhe seu histórico de glicemia!',icon=ft.Icons.DESCRIPTION_ROUNDED)
                                            ]),
                                            ft.Divider(height=1),
                                            ft.Text('\n',size=3),
                                            
                                            ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                                                ft.Image(src=os.path.join(pasta_global, "qrcode_relatorio.png"),width=150,height=150),
                                            ]),
                                            ft.ElevatedButton(width=300,text='Abrir PDF',icon=ft.Icons.OPEN_IN_NEW_ROUNDED,on_click=lambda _: page.launch_url(link)),
                                            ft.ElevatedButton(width=300,text='Copiar link',icon=ft.Icons.COPY,on_click=lambda _: copy_link(e)),
                                            
                                            ft.Text('\n',expand=True),
                                            
                                            ft.Divider(height=1),
                                            
                                            ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                                ft.TextButton("Cancelar",on_click=lambda _:fechar(e)),
                                            ])
                                            ])),
                    open=True,
                )
                page.overlay.append(dialog)
                page.update()
            else:
                erro_api = resposta.json().get("status", "Erro desconhecido")
                page.add(ft.SnackBar(ft.Text(f"Erro no upload: {erro_api}"), bgcolor=ft.Colors.RED, open=True))
        except Exception as erro:
            page.add(ft.SnackBar(ft.Text(f"Erro ao gerar PDF: {erro}"), bgcolor=ft.Colors.RED, open=True))

        page.update()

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
                    
            relt.value = f'Nome: {nome_fill}\nData de nascimento: {dia_fill}/{mes_fill}/{ano_fill}\nTelefone: {tel_fill}\nE-mail: {email_fill}\n\nHistórico de glicemia:\n{historico}'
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
        margin=ft.margin.only(top=30,right=10,left=10),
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
                        value="Relatório de Glicemia",
                        color=ft.Colors.WHITE,
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Icon(name=ft.Icons.DESCRIPTION_ROUNDED, color=ft.Colors.WHITE),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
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
                    on_click=salvar_pdf,
                ),
                
            ],
        )
    )

    page.overlay.append(sheet)
     
    
    #construção da página
    
    container_color = pages.brightness.brightness(page)
    container = ft.Container(
        expand=True,
        margin=ft.margin.all(-10),
        padding=ft.padding.all(17),
        border_radius=ft.border_radius.only(top_left=35, top_right=35),
        bgcolor=container_color,
        alignment=ft.alignment.center,
        content=ft.Column(scroll=ft.ScrollMode.AUTO, expand=True,
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                relt,
            ]
        )
    )

    # Adicionando o elementos à página
    page.add(ft.Stack([
        container,
        ft.Column(expand=True,alignment=ft.MainAxisAlignment.END,controls=[
            ft.Row(expand=True,alignment=ft.MainAxisAlignment.END,controls=[
            ft.IconButton(icon=ft.Icons.BUILD_ROUNDED,on_click=toggle_sheet)
         ])
        ])
                       ]))
    carregar_relatorio()
    page.update()
