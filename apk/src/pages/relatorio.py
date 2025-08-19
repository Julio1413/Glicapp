import flet as ft
import flet as ft
import socket
import os
import pages.brightness
import pages.pasta_global
import pages.home
import datetime as dt
import requests 
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, NextPageTemplate, PageBreak,Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER
import tkinter as tk
import os  
import segno
pasta_global = pages.pasta_global.pasta_global()

def relatorio(page):
    page.clean()

    fonte_texto = 10
    fonte_titulo = 13
    fonte_titulo_capa = 30
    numero_colunas = 3
    espaco_entre_colunas = 0.6 * cm

    def salvar_pdf(e):
        try:
            rates = []
            # Leitura de dados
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
            with open(os.path.join(pasta_global, "historico_hipoe.txt"), "r") as file:
                historico_hipoe = file.read().strip()
            with open(os.path.join(pasta_global, "base_historico.txt"), "r") as file:
                for line in file:
                    rates.append(int(line.strip()))
                    
            # Dimensões do gráfico
            width, height = 800, 400
            margin = 50

            # Criar janela oculta (não abre na tela)
            root = tk.Tk()
            root.withdraw()

            # Criar canvas
            canvas = tk.Canvas(root, width=width, height=height, bg="white")
            canvas.pack()

            # Eixo X
            n = len(rates)
            x_coords = [margin + i * (width - 2*margin) / (n - 1) for i in range(n)]

            # Eixo Y
            max_rate = max(rates) + 10
            min_rate = min(rates) - 10
            y_coords = [
                height - margin - (r - min_rate) * (height - 2*margin) / (max_rate - min_rate)
                for r in rates
            ]

            # Desenhar grade simples
            for i in range(6):
                y = margin + i * (height - 2*margin) / 5
                canvas.create_line(margin, y, width - margin, y, fill="lightgrey")

            # Desenhar linha
            for i in range(n - 1):
                canvas.create_line(x_coords[i], y_coords[i], x_coords[i+1], y_coords[i+1],
                                fill="skyblue", width=2)

            # Título
            canvas.create_text(width//2, 20, text="Variação Glicêmica", font=("Arial", 16))

            # Eixos
            canvas.create_text(width//2, height - 20, text="Taxas registradas -->", font=("Arial", 12))
            canvas.create_text(100, height//2, text="Glicemia (mg/dL) -->", font=("Arial", 12), angle=90)

            # Salvar em PostScript
            saida_eps = os.path.join(pasta_global, "grafico_glicemia.eps")
            canvas.postscript(file=saida_eps, colormode="color")

            root.destroy()


            #gerar pdf
            data_nasc = f"{dia}/{mes}/{ano}"
            caminho_pdf = os.path.join(pasta_global, "relatorio_glicemia.pdf")

            # =======================
            # Estilos
            # =======================
            styles = getSampleStyleSheet()

            normal = ParagraphStyle(
                name="NormalCustom",
                parent=styles["Normal"],
                fontSize=fonte_texto
            )

            titulo_capa_style = ParagraphStyle(
                name="TituloCapa",
                parent=styles["Title"],
                alignment=TA_CENTER,
                fontSize=fonte_titulo_capa,
                spaceAfter=20
            )

            titulo_secao_style = ParagraphStyle(
                name="TituloSecao",
                parent=styles["Heading2"],
                fontSize=fonte_titulo,
                spaceAfter=12
            )

            footer_style = ParagraphStyle(
                name="Footer",
                parent=styles["Normal"],
                fontSize=fonte_texto,
                spaceBefore=2
            )

            # =======================
            # Documento
            # =======================
            pdf = BaseDocTemplate(
                caminho_pdf,
                pagesize=A4,
                leftMargin=2 * cm,
                rightMargin=2 * cm,
                topMargin=2 * cm,
                bottomMargin=2 * cm
            )

            # Frame de página cheia (capa)
            frame_full = Frame(pdf.leftMargin, pdf.bottomMargin, pdf.width, pdf.height, id='frame_full')

            # Colunas dinâmicas
            col_width = (pdf.width - (espaco_entre_colunas * (numero_colunas - 1))) / numero_colunas
            col_frames = [
                Frame(
                    pdf.leftMargin + (col_width + espaco_entre_colunas) * i,
                    pdf.bottomMargin,
                    col_width,
                    pdf.height,
                    id=f'col{i+1}'
                )
                for i in range(numero_colunas)
            ]

            # Templates
            template_capa = PageTemplate(id='pagina_capa', frames=[frame_full])
            template_colunas = PageTemplate(id='paginas_colunas', frames=col_frames)

            pdf.addPageTemplates([template_capa, template_colunas])

            # =======================
            # Conteúdo
            # =======================
            conteudo = []

            # ----------- Capa -----------
            conteudo.append(Spacer(1, 9 * cm))
            conteudo.append(Paragraph("Relatório de Glicemia", titulo_capa_style))
            conteudo.append(Spacer(1, 7 * cm))
            conteudo.append(Paragraph(f"\n \n \n \n \n", titulo_capa_style))

            # Rodapé da capa
            conteudo.append(Paragraph(f"Nome: {nome}", footer_style))
            conteudo.append(Paragraph(f"E-mail: {email}", footer_style))
            conteudo.append(Paragraph(f"Telefone: {telefone}", footer_style))
            conteudo.append(Paragraph(f"Data de nascimento: {data_nasc}", footer_style))
            conteudo.append(Paragraph(f"Relatório gerado por Glicapp em: {dt.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", footer_style))

            #adicionar gráfico
            

            # ----------- Histórico em colunas -----------
            
            conteudo.append(NextPageTemplate('paginas_colunas'))
            conteudo.append(PageBreak())
            conteudo.append(Paragraph("Histórico de Glicemia:", titulo_secao_style))
            conteudo.append(Paragraph(f"Média glicêmica: {sum(rates)//len(rates)}", footer_style))
            conteudo.append(Paragraph(f"Taxas registradas: {len(rates)}", footer_style))
            conteudo.append(Spacer(1, 6))

            blocos = [b.strip() for b in historico.strip().split("----------") if b.strip()]
            for bloco in blocos:
                for linha in bloco.splitlines():
                    conteudo.append(Paragraph(linha, normal))
                conteudo.append(Spacer(1, 10))

            # ----------- Nova página para Hipoglicemias -----------
            if os.path.exists(os.path.join(pasta_global, "historico_hipoe.txt")):
                conteudo.append(NextPageTemplate('paginas_colunas'))
                conteudo.append(PageBreak())
                conteudo.append(Paragraph("Histórico de Hipoglicemias e Hiperglicemias:", titulo_secao_style))
                conteudo.append(Spacer(1, 6))

                blocos_hipoe = [b.strip() for b in historico_hipoe.strip().split("----------") if b.strip()]
                for bloco in blocos_hipoe:
                    for linha in bloco.splitlines():
                        conteudo.append(Paragraph(linha, normal))
                    conteudo.append(Spacer(1, 10))

            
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
                page.open(ft.SnackBar(ft.Text("PDF gerado com sucesso!"), bgcolor=ft.Colors.GREEN, open=True))
                def copy_link(e):
                    page.set_clipboard(link)
                    page.open(ft.SnackBar(ft.Text('Texto copiado para área de transferência!'),open=True,bgcolor=ft.Colors.GREEN))
                    page.update()    
                #alert dialog
                def fechar (e):
                    dialog.open = False
                    page.update()
                dialog = ft.AlertDialog(scrollable=ft.ScrollMode.ADAPTIVE,bgcolor=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),barrier_color=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),
                    content=ft.Container(
                                    blur=(15,15),
                                    bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                                    margin=ft.margin.only(top=4,left=4,right=4,bottom=4),
                                    border_radius=ft.border_radius.all(20),
                                    width = 400,
                                    height = 460,
                                    padding=ft.padding.all(6),
                                    content=ft.Column(scroll=ft.ScrollMode.AUTO,
                                        alignment=ft.MainAxisAlignment.START,
                                        controls=[
                                            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                                ft.Icon(name=ft.Icons.QR_CODE_ROUNDED),
                                                ft.Text("Relatório de Glicemia",size=15,weight=ft.FontWeight.BOLD),
                                                ft.IconButton(tooltip='Compartilhe seu histórico de glicemia!',icon=ft.Icons.DESCRIPTION_ROUNDED)
                                            ]),
                                            ft.Divider(height=1),
                                            ft.Text('\n',size=3),
                                            
                                            ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                                                ft.Image(src=os.path.join(pasta_global, "qrcode_relatorio.png"),width=150,height=150),
                                            ]),
                                            ft.Divider(height=1),
                                            ft.ElevatedButton(width=400,text='Abrir PDF',icon=ft.Icons.OPEN_IN_NEW_ROUNDED,on_click=lambda _: page.launch_url(link)),
                                            ft.ElevatedButton(width=400,text='Copiar link',icon=ft.Icons.COPY,on_click=lambda _: copy_link(e)),
                                            
                                            ft.Text('\n',size=1,expand=True),
                                            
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
                page.open(ft.SnackBar(ft.Text(f"Erro no upload: {erro_api}"), bgcolor=ft.Colors.RED, open=True))
        except Exception as erro:
            page.open(ft.SnackBar(ft.Text(f"Erro ao gerar PDF: {erro}"), bgcolor=ft.Colors.RED, open=True))
            print(erro)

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
    
    relt = ft.TextField(multiline=True,read_only=True,border_color=ft.Colors.TRANSPARENT,expand=True)
    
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
    page.add(ft.Container(
        expand=True,
        margin=ft.margin.all(-10),
        padding=ft.padding.all(17),
        border_radius=ft.border_radius.only(top_left=35, top_right=35),
        bgcolor=container_color,
        alignment=ft.alignment.center,
        content=ft.Stack([relt,
                          ft.Column(controls=[
                              ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                ft.IconButton(icon=ft.Icons.BUILD_ROUNDED,on_click=toggle_sheet)
                    ])],alignment=ft.MainAxisAlignment.END
                                    )])))
    

    # Adicionando o elementos à página

    carregar_relatorio()
    page.update()
