from flet import Page, Text, SnackBar, Colors, ThemeMode, Icons, Column, Row, TextField, ElevatedButton, KeyboardType, FontWeight, MainAxisAlignment, IconButton, AlertDialog, Container, Divider, Dropdown, dropdown, TextStyle, margin, padding, border_radius, ElevatedButton, ButtonStyle, RoundedRectangleBorder, TextButton,Icon, Stack, CupertinoActionSheet, CupertinoActionSheetAction, CupertinoBottomSheet, TextAlign
import datetime as dt
import os, segno,requests
from pages import home, ferramentas
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, NextPageTemplate, PageBreak,Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER

def relatorio(page):
    pasta_global = ferramentas.pasta_global()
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
            with open(os.path.join(pasta_global, "base_historico.txt"), "r") as file:
                for line in file:
                    rates.append(int(line.strip()))
                    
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
            conteudo.append(Paragraph(f"Média glicêmica: {sum(rates)//len(rates) if rates else 0}", footer_style))
            conteudo.append(Paragraph(f"Taxas registradas: {len(rates)}", footer_style))
            conteudo.append(Spacer(1, 6))

            blocos = [b.strip() for b in historico.strip().split("----------") if b.strip()]
            for bloco in blocos:
                for linha in bloco.splitlines():
                    conteudo.append(Paragraph(linha, normal))
                conteudo.append(Spacer(1, 10))

            # ----------- Nova página para Hipoglicemias -----------
            if os.path.exists(os.path.join(pasta_global, "historico_hipoe.txt")):
                with open(os.path.join(pasta_global, "historico_hipoe.txt"), "r") as file:
                    historico_hipoe = file.read().strip()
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
                page.open(SnackBar(Text("PDF gerado com sucesso!"), bgcolor=Colors.GREEN, open=True))
                def copy_link(e):
                    page.set_clipboard(link)
                    page.open(SnackBar(Text('Texto copiado para área de transferência!'),open=True,bgcolor=Colors.GREEN))
                    page.update()    
                #alert dialog
                dialogo = ferramentas.dialog(
                    page=page,
                    titulo='Relatório',
                    icone_d=Icons.PICTURE_AS_PDF_ROUNDED,
                    icone_e=Icons.QR_CODE_ROUNDED,
                    conteudo=[
                        
                            Row(alignment=MainAxisAlignment.CENTER,controls=[
                                Image(src=os.path.join(pasta_global, "qrcode_relatorio.png"),width=150,height=150),
                            ]),
                            Divider(height=1),
                            ElevatedButton(width=400,text='Abrir PDF',icon=Icons.OPEN_IN_NEW_ROUNDED,on_click=lambda _: page.launch_url(link)),
                            ElevatedButton(width=400,text='Copiar link',icon=Icons.COPY,on_click=lambda _: copy_link(e)),
                    ]
                )
                page.open(dialogo)
                page.update()
            else:
                erro_api = resposta.json().get("status", "Erro desconhecido")
                page.open(SnackBar(Text(f"Erro no upload: {erro_api}"), bgcolor=Colors.RED, open=True))
        except Exception as erro:
            page.open(SnackBar(Text(f"Erro ao gerar PDF: {erro}"), bgcolor=Colors.RED, open=True))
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
            page.open(SnackBar(Text("Histórico não encontrado ou excluído."), open=True,bgcolor=Colors.RED))
        page.update()
    #submenus
        
    def copiar_texto(e):
        page.set_clipboard(relt.value)  # Copia o texto para a área de transferência
        page.open(SnackBar(Text("Texto copiado para área de transferência!"), open=True,bgcolor=Colors.GREEN))
        toggle_sheet(e)
        page.update()

    page.add(ferramentas.header(titulo='Relatório de glicemia',icone=Icons.DESCRIPTION_ROUNDED,page=page))
    
    #elementos da página
    
    relt = TextField(multiline=True,read_only=True,border_color=Colors.TRANSPARENT,expand=True)
    
    #elementos adicionais
    def toggle_sheet(e):
        if os.path.exists(os.path.join(pasta_global, "historico.txt")): sheet.open = not sheet.open
        else: page.open(SnackBar(Text("Histórico não encontrado ou excluído."), open=True,bgcolor=Colors.RED))
        page.update()
        

        
        
    sheet = CupertinoBottomSheet(
        CupertinoActionSheet(
            title=Text("Ferramentas para os relatórios",size=15),
            cancel=CupertinoActionSheetAction(
                content=Text("Cancelar"), on_click=toggle_sheet
            ),
            actions=[
                CupertinoActionSheetAction(
                    content=Row(alignment=MainAxisAlignment.START,controls=
                                   [Icon(name=Icons.COPY_ROUNDED),
                                    Text("Copiar Histórico", text_align=TextAlign.CENTER, expand=True)]),
                    on_click=lambda e: copiar_texto(e),
                ),
                CupertinoActionSheetAction(
                    content=Row(alignment=MainAxisAlignment.START,controls=
                                   [Icon(name=Icons.PICTURE_AS_PDF_ROUNDED),
                                    Text("Gerar PDF com relatório", text_align=TextAlign.CENTER, expand=True)]),
                    on_click=salvar_pdf,
                ),
                
            ],
        )
    )

    page.overlay.append(sheet)
     
    
    
    # Adicionando o elementos à página
    page.add(ferramentas.container(page=page,controles=[
        Stack([relt,
        Column(controls=[
            Row(alignment=MainAxisAlignment.END,controls=[
            IconButton(icon=Icons.BUILD_ROUNDED,on_click=toggle_sheet)
            ])],alignment=MainAxisAlignment.END
                )])
    ]))

    carregar_relatorio()
    page.update()
