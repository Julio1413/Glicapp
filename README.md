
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

            for line in historico.splitlines():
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

            # Salvar localmente
            caminho_pdf = os.path.join(pasta_global, "relatorio_glicemia.pdf")
            pdf.output(caminho_pdf)

            # Upload para Gofile
            with open(caminho_pdf, "rb") as f:
                files = {'file': ("relatorio_glicemia.pdf", f)}
                resposta = requests.post("https://store1.gofile.io/uploadFile", files=files)

            if resposta.status_code == 200 and resposta.json()["status"] == "ok":
                link = resposta.json()["data"]["downloadPage"]
                page.add(ft.SnackBar(ft.Text("PDF enviado com sucesso!"), bgcolor=ft.Colors.GREEN, open=True))
                page.launch_url(link)
            else:
                erro_api = resposta.json().get("status", "Erro desconhecido")
                page.add(ft.SnackBar(ft.Text(f"Erro no upload: {erro_api}"), bgcolor=ft.Colors.RED, open=True))
        except Exception as erro:
            page.add(ft.SnackBar(ft.Text(f"Erro ao gerar PDF: {erro}"), bgcolor=ft.Colors.RED, open=True))

        page.update()
