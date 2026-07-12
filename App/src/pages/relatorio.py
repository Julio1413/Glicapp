import flet as ft
import datetime as dt
import os
import shutil
import subprocess
import segno
import requests
from pages import home, ferramentas
from fpdf import FPDF
from fpdf.enums import XPos, YPos


class RelatorioPDF(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_auto_page_break(auto=True, margin=15)
        self.set_margins(20, 20, 20)
        fonte_regular, fonte_bold = self._resolver_fontes()
        if fonte_regular and fonte_bold:
            self.add_font("Glicapp", "", fonte_regular)
            self.add_font("Glicapp", "B", fonte_bold)
            self._font_family = "Glicapp"
        else:
            self._font_family = "Helvetica"

    @staticmethod
    def _resolver_fontes():
        candidatos = [
            (
                "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf",
                "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
            ),
            (
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            ),
            (
                "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
                "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
            ),
            (
                r"C:\\Windows\\Fonts\\arial.ttf",
                r"C:\\Windows\\Fonts\\arialbd.ttf",
            ),
            (
                r"C:\\Windows\\Fonts\\segoeui.ttf",
                r"C:\\Windows\\Fonts\\segoeuib.ttf",
            ),
        ]

        if shutil.which("fc-match"):
            for familia in ("DejaVu Sans", "Arial", "Segoe UI"):
                try:
                    regular = subprocess.run(
                        ["fc-match", "-f", "%{file}\\n", familia],
                        check=True,
                        capture_output=True,
                        text=True,
                    ).stdout.strip()
                    bold = subprocess.run(
                        ["fc-match", "-f", "%{file}\\n", f"{familia}:style=Bold"],
                        check=True,
                        capture_output=True,
                        text=True,
                    ).stdout.strip()
                    if regular and bold and os.path.exists(regular) and os.path.exists(bold):
                        return regular, bold
                except Exception:
                    pass

        for regular, bold in candidatos:
            if os.path.exists(regular) and os.path.exists(bold):
                return regular, bold

        return None, None


def relatorio(page):
    pasta_global = ferramentas.pasta_global()
    page.clean()

    def salvar_pdf(e):
        try:
            rates = []
            # Leitura de dados
            nome = ferramentas.ler_arquivo("nome.txt", "").strip()
            telefone = ferramentas.ler_arquivo("telefone.txt", "").strip()
            email = ferramentas.ler_arquivo("email.txt", "").strip()
            dia = ferramentas.ler_arquivo("dia_nascimento.txt", "").strip()
            mes = ferramentas.ler_arquivo("mes_nascimento.txt", "").strip()
            ano = ferramentas.ler_arquivo("ano_nascimento.txt", "").strip()
            historico = ferramentas.ler_arquivo("historico.txt", "").strip()
            for line in ferramentas.ler_arquivo("base_historico.txt", "").splitlines():
                try:
                    rates.append(int(line.strip()))
                except ValueError:
                    pass
                    
            #gerar pdf
            data_nasc = f"{dia}/{mes}/{ano}"
            caminho_pdf = ferramentas.caminho_arquivo("relatorio_glicemia.pdf")
            pdf = RelatorioPDF()
            pdf.set_title("Relatório de Glicemia")
            pdf.set_author("Glicapp")
            pdf.set_creator("Glicapp")

            def escrever_multilinha(texto, alinhamento="L", altura=6):
                pdf.multi_cell(0, altura, texto, align=alinhamento)

            # Capa
            pdf.add_page()
            pdf.set_font(pdf._font_family, "B", 24)
            pdf.ln(45)
            pdf.cell(0, 12, "Relatório de Glicemia", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(110)
            pdf.set_font(pdf._font_family, "", 11)
            escrever_multilinha(f"Nome: {nome}")
            escrever_multilinha(f"E-mail: {email}")
            escrever_multilinha(f"Telefone: {telefone}")
            escrever_multilinha(f"Data de nascimento: {data_nasc}")
            escrever_multilinha(
                f"Relatório gerado por Glicapp em: {dt.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
            )

            # Histórico
            pdf.add_page()
            pdf.set_font(pdf._font_family, "B", 14)
            pdf.cell(0, 8, "Histórico de Glicemia:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.set_font(pdf._font_family, "", 10)
            escrever_multilinha(f"Média glicêmica: {sum(rates)//len(rates) if rates else 0}")
            escrever_multilinha(f"Taxas registradas: {len(rates)}")
            pdf.ln(2)

            blocos = [b.strip() for b in historico.strip().split("----------") if b.strip()]
            for bloco in blocos:
                for linha in bloco.splitlines():
                    escrever_multilinha(linha)
                pdf.ln(2)

            # Histórico de extremos
            if ferramentas.arquivo_existe("historico_hipoe.txt"):
                historico_hipoe = ferramentas.ler_arquivo("historico_hipoe.txt", "").strip()
                pdf.add_page()
                pdf.set_font(pdf._font_family, "B", 14)
                pdf.cell(0, 8, "Histórico de Hipoglicemias e Hiperglicemias:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                pdf.set_font(pdf._font_family, "", 10)
                pdf.ln(2)

                blocos_hipoe = [b.strip() for b in historico_hipoe.strip().split("----------") if b.strip()]
                for bloco in blocos_hipoe:
                    for linha in bloco.splitlines():
                        escrever_multilinha(linha)
                    pdf.ln(2)

            pdf.output(caminho_pdf)

            # Upload para Gofile
            with open(caminho_pdf, "rb") as f:
                files = {'file': ("relatorio_glicemia.pdf", f)}
                resposta = requests.post("https://store1.gofile.io/uploadFile", files=files)

            if resposta.status_code == 200 and resposta.json()["status"] == "ok":
                link = resposta.json()["data"]["downloadPage"]
                #qr code
                qr = segno.make_qr(link)
                qr.save(ferramentas.caminho_arquivo("qrcode_relatorio.png"), scale=20)
                page.show_dialog(ft.SnackBar(ft.Text("PDF gerado com sucesso!"), bgcolor=ft.Colors.GREEN, open=True))
                async def copy_link(e):
                    await ft.Clipboard().set(link)
                    page.show_dialog(ft.SnackBar(ft.Text('Link copiado para área de transferência!'),open=True,bgcolor=ft.Colors.GREEN))
                    page.update()

                async def abrir_pdf(e):
                    await ft.UrlLauncher().launch_url(ft.Url(url=link, target=ft.UrlTarget.BLANK))

                #alert dialog
                dialogo = ferramentas.dialog(
                    page=page,
                    titulo='Relatório',
                    icone_d=ft.Icons.PICTURE_AS_PDF_ROUNDED,
                    icone_e=ft.Icons.QR_CODE_ROUNDED,
                    conteudo=[
                        
                            ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[
                                                ft.Image(src=ferramentas.caminho_arquivo("qrcode_relatorio.png"), width=150, height=150),
                            ]),
                            ft.Divider(height=1),
                            ft.ElevatedButton(width=400,text='Abrir PDF',icon=ft.Icons.OPEN_IN_NEW_ROUNDED,on_click=abrir_pdf),
                            ft.ElevatedButton(width=400,text='Copiar link',icon=ft.Icons.COPY,on_click=copy_link),
                    ]
                )
                page.show_dialog(dialogo)
                page.update()
            else:
                erro_api = resposta.json().get("status", "Erro desconhecido")
                page.show_dialog(ft.SnackBar(ft.Text(f"Erro no upload: {erro_api}"), bgcolor=ft.Colors.RED, open=True))
        except Exception as erro:
            page.show_dialog(ft.SnackBar(ft.Text(f"Erro ao gerar PDF: {erro}"), bgcolor=ft.Colors.RED, open=True))
            print(erro)

        page.update()

    def carregar_relatorio():
        nome_fill = ferramentas.ler_arquivo("nome.txt", "")
        tel_fill = ferramentas.ler_arquivo("telefone.txt", "")
        email_fill = ferramentas.ler_arquivo("email.txt", "")
        dia_fill = ferramentas.ler_arquivo("dia_nascimento.txt", "")
        mes_fill = ferramentas.ler_arquivo("mes_nascimento.txt", "")
        ano_fill = ferramentas.ler_arquivo("ano_nascimento.txt", "")
                    
        #confere se o histórico existe e processa a informação
        if ferramentas.arquivo_existe("historico.txt"):
            historico = ferramentas.ler_arquivo("historico.txt", "")
                    
            relt.value = f'Nome: {nome_fill}\nData de nascimento: {dia_fill}/{mes_fill}/{ano_fill}\nTelefone: {tel_fill}\nE-mail: {email_fill}\n\nHistórico de glicemia:\n{historico}'
        else:
            relt.value = 'Histórico não encontrado ou excluído.'
            page.show_dialog(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído."), open=True,bgcolor=ft.Colors.RED))
        page.update()
    #submenus
   

    page.add(ferramentas.header(titulo='Relatório de glicemia',icone=ft.Icons.DESCRIPTION_ROUNDED,page=page))
    
    #elementos da página
    
    relt = ft.TextField(multiline=True,read_only=True,border_color=ft.Colors.TRANSPARENT,expand=True,border_radius=32)
    
    #elementos adicionais
    def toggle_sheet(e):
        if ferramentas.arquivo_existe("historico.txt"): sheet.open = not sheet.open
        else: page.show_dialog(ft.SnackBar(ft.Text("Histórico não encontrado ou excluído."), open=True,bgcolor=ft.Colors.RED))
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
                                   [ft.Icon(icon=ft.Icons.PICTURE_AS_PDF_ROUNDED),
                                    ft.Text("Gerar PDF com relatório", text_align=ft.TextAlign.CENTER, expand=True)]),
                    on_click=salvar_pdf,
                ),
                
            ],
        )
    )

    page.overlay.append(sheet)
     
    
    
    # Adicionando o elementos à página
    page.add(ferramentas.container(page=page,controles=[
        ft.Stack([relt,
        ft.Column(controls=[
            ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
            ft.IconButton(icon=ft.Icons.BUILD_ROUNDED,on_click=toggle_sheet)
            ])],alignment=ft.MainAxisAlignment.END
                )])
    ]))

    carregar_relatorio()
    page.update()
