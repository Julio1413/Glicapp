import flet as ft
from flet.controls.services.share import Share

from pages import ferramentas, home
import json, os, statistics
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.graphics.shapes import Drawing, Line, String, Rect
from reportlab.graphics.charts.lineplots import LinePlot
from reportlab.graphics.charts.textlabels import Label
from reportlab.platypus import Flowable
from reportlab.lib import colors
 

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    Image,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)




AZUL_ESCURO = colors.Color(0.1, 0.3, 0.6)
CINZA_TEXTO = colors.Color(0.15, 0.15, 0.15)
CINZA_SUBTITULO = colors.Color(0.4, 0.4, 0.4)
CINZA_CLARO = colors.Color(0.6, 0.6, 0.6)
FUNDO_CABECALHO_TABELA = colors.Color(0.9, 0.9, 0.95)



def _gerar_grafico_variacao(taxas, rotulos, media, largura_pt):
    """
    Versão sem matplotlib -- 100% reportlab.graphics (Python puro).
    Mesma assinatura e mesmo comportamento visual da função original:
    linha de variação, faixa de referência 70-180 mg/dL e linha pontilhada
    da média. Retorna um Flowable pronto pra entrar direto na `story`.
    """
    largura_pol = largura_pt / 72.0
    altura_pol = largura_pol * 0.45
    altura_pt = largura_pt * (altura_pol / largura_pol)  # == largura_pt * 0.45
 
    MARGEM_ESQ = 40
    MARGEM_DIR = 15
    MARGEM_SUP = 10
    MARGEM_INF = 34  # espaço pros rótulos do eixo x (rotacionados)
 
    area_x = MARGEM_ESQ
    area_y = MARGEM_INF
    area_largura = largura_pt - MARGEM_ESQ - MARGEM_DIR
    area_altura = altura_pt - MARGEM_SUP - MARGEM_INF
 
    desenho = Drawing(largura_pt, altura_pt)
 
    if not taxas:
        desenho.add(String(largura_pt / 2, altura_pt / 2,
                            "Sem dados para exibir", fontSize=9,
                            fillColor=colors.Color(0.5, 0.5, 0.5),
                            textAnchor="middle"))
        return desenho
 
    y_min = min(50, min(taxas) - 15)
    y_max = max(200, max(taxas) + 15)
 
    def y_para_pixel(valor):
        proporcao = (valor - y_min) / (y_max - y_min)
        return area_y + proporcao * area_altura
 
    def x_para_pixel(indice):
        if len(taxas) == 1:
            return area_x + area_largura / 2
        return area_x + (indice / (len(taxas) - 1)) * area_largura
 
    # -------- faixa de referência 70-180 mg/dL (fundo verde clarinho) --------
    y_70 = y_para_pixel(max(70, y_min))
    y_180 = y_para_pixel(min(180, y_max))
    desenho.add(Rect(
        area_x, y_70, area_largura, max(y_180 - y_70, 0),
        fillColor=colors.Color(0.18, 0.49, 0.20, alpha=0.08),
        strokeColor=None,
    ))
 
    # -------- grade horizontal + rótulos do eixo y --------
    passo_y = 20
    valor_grade = (int(y_min) // passo_y) * passo_y
    while valor_grade <= y_max:
        y = y_para_pixel(valor_grade)
        desenho.add(Line(area_x, y, area_x + area_largura, y,
                          strokeColor=colors.Color(0.87, 0.87, 0.87), strokeWidth=0.5))
        desenho.add(String(area_x - 6, y - 2.5, str(valor_grade), fontSize=6.5,
                            textAnchor="end", fillColor=colors.Color(0.3, 0.3, 0.3)))
        valor_grade += passo_y
 
    # -------- linha da variação glicêmica --------
    pontos = [(x_para_pixel(i), y_para_pixel(v)) for i, v in enumerate(taxas)]
    for (x1, y1), (x2, y2) in zip(pontos, pontos[1:]):
        desenho.add(Line(x1, y1, x2, y2,
                          strokeColor=colors.HexColor("#1A4D99"), strokeWidth=1.6))
    for x, y in pontos:
        desenho.add(Rect(x - 1.5, y - 1.5, 3, 3, fillColor=colors.HexColor("#1A4D99"), strokeColor=None))
 
    # -------- linha pontilhada da média --------
    if media is not None:
        y_media = y_para_pixel(media)
        desenho.add(Line(
            area_x, y_media, area_x + area_largura, y_media,
            strokeColor=colors.HexColor("#B45309"), strokeWidth=1.2,
            strokeDashArray=[4, 3],
        ))
        desenho.add(String(
            area_x + area_largura, y_media + 4,
            f"Média: {media:.1f} mg/dL", fontSize=8,
            textAnchor="end", fillColor=colors.HexColor("#B45309"),
        ))
 
    # -------- rótulos do eixo x (rotacionados, como no original) --------
    passo_rotulo = max(1, len(rotulos) // 10)  # evita poluir com muitos rótulos
    for i, rotulo in enumerate(rotulos):
        if i % passo_rotulo != 0 and i != len(rotulos) - 1:
            continue
        x = x_para_pixel(i)
        etiqueta = Label()
        etiqueta.setText(rotulo)
        etiqueta.fontSize = 6
        etiqueta.angle = 40
        etiqueta.x = x
        etiqueta.y = area_y - 8
        etiqueta.textAnchor = "end"
        etiqueta.fillColor = colors.Color(0.3, 0.3, 0.3)
        desenho.add(etiqueta)
 
    # -------- eixo y (rótulo vertical) --------
    rotulo_eixo_y = Label()
    rotulo_eixo_y.setText("Taxa (mg/dL)")
    rotulo_eixo_y.fontSize = 7
    rotulo_eixo_y.angle = 90
    rotulo_eixo_y.x = 10
    rotulo_eixo_y.y = area_y + area_altura / 2
    rotulo_eixo_y.textAnchor = "middle"
    rotulo_eixo_y.fillColor = colors.Color(0.2, 0.2, 0.2)
    desenho.add(rotulo_eixo_y)
 
    return desenho



def relatorio(page):
    file_picker = ft.FilePicker()
   
    #gerar pdf
    def gerar_relatorio_glicemico(
        nome,
        data_nascimento,
        email,
        telefone,
        dados_json,
        dados_extremos=None,
        dados_refeicoes=None,
        caminho_saida="Relatorio_Glicemico.pdf",
    ):
       

        NOME = nome
        DATA_NASCIMENTO = data_nascimento
        EMAIL = email
        TELEFONE = telefone

        ## [data]: Coleta automática da data atual de geração do relatório
        DATA_GERACAO = datetime.now().strftime("%d/%m/%Y")

        ## Carrega os registros a partir do JSON (arquivo ou lista já decodificada)
        def carregar_dados(dados):
            if isinstance(dados, str):
                if not os.path.exists(dados):
                    return []
                with open(dados, "r", encoding="utf-8") as f:
                    return json.load(f)
            return dados or []

        DADOS_GLICEMIA = carregar_dados(dados_json)
        DADOS_EXTREMOS = carregar_dados(dados_extremos)
        DADOS_REFEICOES = carregar_dados(dados_refeicoes)

        if isinstance(DADOS_GLICEMIA, dict):
            DADOS_GLICEMIA = DADOS_GLICEMIA.get("registros", DADOS_GLICEMIA.get("taxas", []))

        # =========================================================================
        # LAYOUT: PÁGINA, MARGENS E TEMPLATES (capa / tabela / colunas)
        # =========================================================================

        LARGURA_PAGINA, ALTURA_PAGINA = A4
        MARGEM = 2 * cm

        largura_util = LARGURA_PAGINA - 2 * MARGEM
        altura_util = ALTURA_PAGINA - 2 * MARGEM

        ## --- Template 1: Capa (um único frame ocupando a página toda) ---------
        frame_capa = Frame(MARGEM, MARGEM, largura_util, altura_util, id="capa")

        ## --- Template 2: Tabela (um único frame; a Table quebra página sozinha) -
        frame_tabela = Frame(MARGEM, MARGEM, largura_util, altura_util, id="tabela")

        ## --- Template 3: Tabela de glicemia --------------------------------------
        frame_grafico = Frame(MARGEM, MARGEM, largura_util, altura_util, id="grafico")
        frame_extremos = Frame(MARGEM, MARGEM, largura_util, altura_util, id="extremos")
        frame_refeicoes = Frame(MARGEM, MARGEM, largura_util, altura_util, id="refeicoes")

        doc = BaseDocTemplate(
            caminho_saida,
            pagesize=A4,
            topMargin=MARGEM,
            bottomMargin=MARGEM,
            leftMargin=MARGEM,
            rightMargin=MARGEM,
        )
        doc.addPageTemplates(
            [
                PageTemplate(id="Capa", frames=[frame_capa]),
                PageTemplate(id="Grafico", frames=[frame_grafico]),
                PageTemplate(id="Tabela", frames=[frame_tabela]),
                PageTemplate(id="Extremos", frames=[frame_extremos]),
                PageTemplate(id="Refeicoes", frames=[frame_refeicoes]),
            ]
        )

        # =========================================================================
        # ESTILOS
        # =========================================================================
        titulo_capa_style = ParagraphStyle(
            "TituloCapa", fontName="Helvetica-Bold", fontSize=36, leading=40,
            alignment=TA_CENTER, textColor=AZUL_ESCURO,
        )
        subtitulo_capa_style = ParagraphStyle(
            "SubtituloCapa", fontName="Helvetica-Oblique", fontSize=12,
            alignment=TA_CENTER, textColor=CINZA_SUBTITULO,
        )
        info_paciente_style = ParagraphStyle(
            "InfoPaciente", fontName="Helvetica", fontSize=14, leading=26,
            alignment=TA_LEFT, textColor=CINZA_TEXTO,
        )
        titulo_secao_style = ParagraphStyle(
            "TituloSecao", fontName="Helvetica-Bold", fontSize=16,
            textColor=AZUL_ESCURO,
        )
        estatistica_label_style = ParagraphStyle(
            "EstatisticaLabel", fontName="Helvetica", fontSize=11, leading=16,
            textColor=CINZA_TEXTO,
        )
        celula_style = ParagraphStyle("Celula", fontName="Helvetica", fontSize=9, leading=11)
        celula_bold_style = ParagraphStyle("CelulaBold", fontName="Helvetica-Bold", fontSize=9, leading=11)
        celula_obs_style = ParagraphStyle("CelulaObs", fontName="Helvetica-Oblique", fontSize=9, leading=11)
        celula_obs_vazia_style = ParagraphStyle(
            "CelulaObsVazia", fontName="Helvetica", fontSize=9, leading=11, textColor=CINZA_CLARO
        )
        cabecalho_tabela_style = ParagraphStyle(
            "CabecalhoTabela", fontName="Helvetica-Bold", fontSize=9,
            textColor=colors.black, alignment=TA_CENTER,
        )

        story = []

        # =========================================================================
        # --- PAGE 1 --- (Capa do Relatório)
        # =========================================================================
        story.append(NextPageTemplate("Capa"))

        story.append(Spacer(1, 2 * cm))
        story.append(Paragraph("RELATÓRIO<br/>GLICÊMICO", titulo_capa_style))
        story.append(Spacer(1, 0.4 * cm))
        ## Gerado por Glicapp em: [data]
        story.append(Paragraph(f"Gerado por Glicapp em: {DATA_GERACAO}", subtitulo_capa_style))

        story.append(Spacer(1, 3.2 * cm))
        ## Linha estilizada divisória na capa
        story.append(HRFlowable(width="100%", thickness=1.5, color=AZUL_ESCURO, spaceAfter=14))

        ## Bloco com informações do paciente [nome], [data_nascimento], [email], [telefone]
        texto_info = (
            f"<b>Nome:</b> {NOME}<br/><br/>"
            f"<b>Data de nascimento:</b> {DATA_NASCIMENTO}<br/><br/>"
            f"<b>E-mail:</b> {EMAIL}<br/><br/>"
            f"<b>Telefone:</b> {TELEFONE}"
        )
        story.append(Paragraph(texto_info, info_paciente_style))

        # =========================================================================
        # --- PAGE 2 --- (Variação Glicêmica: gráfico + média + nº de taxas)
        # =========================================================================
        story.append(NextPageTemplate("Grafico"))
        story.append(PageBreak())

        story.append(Paragraph("Variação Glicêmica", titulo_secao_style))
        story.append(Spacer(1, 14))

        ## Extrai as taxas válidas (numéricas) para o gráfico e as estatísticas
        taxas_validas = []
        rotulos_eixo_x = []
        for i, registro in enumerate(DADOS_GLICEMIA, start=1):
            taxa = registro.get("taxa")
            if taxa is None:
                continue
            try:
                taxas_validas.append(float(taxa))
            except (TypeError, ValueError):
                continue
            rotulo = registro.get("data", f"Registro {i}")
            rotulo = str(rotulo).replace("Dia ", "").rstrip(":")
            rotulos_eixo_x.append(rotulo)

        media_taxas = statistics.mean(taxas_validas) if taxas_validas else None
        numero_taxas = len(taxas_validas)

        if taxas_validas:
            largura_grafico_pt = largura_util
            imagem_grafico = _gerar_grafico_variacao(
                taxas_validas, rotulos_eixo_x, media_taxas, largura_grafico_pt
            )
            story.append(imagem_grafico)
            story.append(Spacer(1, 18))
        else:
            story.append(Paragraph("Nenhuma taxa numérica disponível para gerar o gráfico.", celula_style))
            story.append(Spacer(1, 18))

        ## Estatísticas: média das taxas e número de taxas salvas
        story.append(HRFlowable(width="100%", thickness=0.75, color=colors.Color(0.85, 0.85, 0.85), spaceAfter=12))
        texto_media = (
            f"<b>Média das taxas registradas:</b> {media_taxas:.1f} mg/dL" if media_taxas is not None
            else "<b>Média das taxas registradas:</b> —"
        )
        story.append(Paragraph(texto_media, estatistica_label_style))
        story.append(Spacer(1, 4))
        story.append(Paragraph(f"<b>Número de taxas salvas:</b> {numero_taxas}", estatistica_label_style))

        # =========================================================================
        # --- PAGE 3 --- (Tabela de Registros Glicêmicos com {loop})
        # =========================================================================
        story.append(NextPageTemplate("Tabela"))
        story.append(PageBreak())

        story.append(Paragraph("Registros de Taxas Glicêmicas", titulo_secao_style))
        story.append(Spacer(1, 14))

        cabecalho = [
            Paragraph("Data / Hora", cabecalho_tabela_style),
            Paragraph("Taxa", cabecalho_tabela_style),
            Paragraph("Carbo.", cabecalho_tabela_style),
            Paragraph("Insulina Calc.", cabecalho_tabela_style),
            Paragraph("Observação", cabecalho_tabela_style),
        ]
        linhas_tabela = [cabecalho]

        ## {loop} para iterar sobre as informações do seu JSON decodificado
        for registro in DADOS_GLICEMIA:
            # Limpa a string da data para tirar os dois pontos (:) finais, se houver
            data_limpa = str(registro.get("data", "-")).rstrip(":")
            taxa = registro.get("taxa", "-")
            carboidratos = registro.get("carboidratos", "-")
            insulina = registro.get("insulina calculada", registro.get("insulina_calculada", "-"))

            ## Observação (Tratamento caso venha vazia ou nula)
            obs = registro.get("observação", registro.get("observacao", ""))
            if obs:
                celula_obs = Paragraph(str(obs), celula_obs_style)
            else:
                celula_obs = Paragraph("--", celula_obs_vazia_style)

            linhas_tabela.append(
                [
                    Paragraph(data_limpa, celula_style),
                    Paragraph(f"{taxa} mg/dL", celula_style),
                    Paragraph(f"{carboidratos}g", celula_style),
                    Paragraph(f"{insulina} U", celula_bold_style),
                    celula_obs,
                ]
            )

        largura_colunas_tabela = [
            largura_util * 0.26,
            largura_util * 0.16,
            largura_util * 0.16,
            largura_util * 0.20,
            largura_util * 0.22,
        ]

        tabela = Table(linhas_tabela, colWidths=largura_colunas_tabela, repeatRows=1)
        tabela.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), FUNDO_CABECALHO_TABELA),
                    ("LINEBELOW", (0, 0), (-1, 0), 0.75, colors.Color(0.7, 0.7, 0.7)),
                    ("LINEBELOW", (0, 1), (-1, -1), 0.5, colors.Color(0.85, 0.85, 0.85)),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        story.append(tabela)

        if not DADOS_GLICEMIA:
            story.append(Spacer(1, 12))
            story.append(Paragraph("Nenhum registro de taxa encontrado.", celula_style))

        # =========================================================================
        # --- PAGE 4 --- (Histórico de extremos de glicemia)
        # =========================================================================
        story.append(NextPageTemplate("Extremos"))
        story.append(PageBreak())

        story.append(Paragraph("Histórico de Extremos de Glicemia", titulo_secao_style))
        story.append(Spacer(1, 14))

        linhas_extremos = [[
            Paragraph("Data / Hora", cabecalho_tabela_style),
            Paragraph("Taxa", cabecalho_tabela_style),
            Paragraph("Observação", cabecalho_tabela_style),
        ]]
        for registro in DADOS_EXTREMOS:
            linhas_extremos.append([
                Paragraph(escape(str(registro.get("data", "-"))).replace("\n", "<br/>"), celula_style),
                Paragraph(f"{escape(str(registro.get('taxa', '-')))} mg/dL", celula_style),
                Paragraph(escape(str(registro.get("observação", registro.get("observacao", "-")))), celula_obs_style),
            ])

        if DADOS_EXTREMOS:
            tabela_extremos = Table(
                linhas_extremos,
                colWidths=[largura_util * 0.28, largura_util * 0.18, largura_util * 0.54],
                repeatRows=1,
            )
            tabela_extremos.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), FUNDO_CABECALHO_TABELA),
                ("LINEBELOW", (0, 0), (-1, 0), 0.75, colors.Color(0.7, 0.7, 0.7)),
                ("LINEBELOW", (0, 1), (-1, -1), 0.5, colors.Color(0.85, 0.85, 0.85)),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ]))
            story.append(tabela_extremos)
        else:
            story.append(Paragraph("Nenhum registro de extremos encontrado.", celula_style))

        # =========================================================================
        # --- PAGE 5 --- (Histórico de refeições)
        # =========================================================================
        story.append(NextPageTemplate("Refeicoes"))
        story.append(PageBreak())

        story.append(Paragraph("Histórico de Refeições", titulo_secao_style))
        story.append(Spacer(1, 14))

        linhas_refeicoes = [[
            Paragraph("Data / Hora", cabecalho_tabela_style),
            Paragraph("Alimentos e informações nutricionais", cabecalho_tabela_style),
        ]]
        for refeicao in DADOS_REFEICOES:
            alimentos = []
            for alimento in refeicao.get("alimentos", []):
                alimentos.append(
                    "<b>Nome:</b> " + escape(str(alimento.get("nome", "-"))) +
                    "<br/><b>Marca:</b> " + escape(str(alimento.get("marca", "-"))) +
                    "<br/><b>Quantidade:</b> " + escape(str(alimento.get("quantidade", "-"))) +
                    "<br/><b>Carboidratos:</b> " + escape(str(alimento.get("carboidratos", "-"))) +
                    "<br/><b>Proteínas:</b> " + escape(str(alimento.get("proteinas", "-"))) +
                    "<br/><b>Gorduras:</b> " + escape(str(alimento.get("gorduras", "-")))
                )
            linhas_refeicoes.append([
                Paragraph(escape(str(refeicao.get("data", "-"))), celula_style),
                Paragraph("<br/><br/>".join(alimentos) or "Nenhum alimento registrado.", celula_style),
            ])

        if DADOS_REFEICOES:
            tabela_refeicoes = Table(
                linhas_refeicoes,
                colWidths=[largura_util * 0.24, largura_util * 0.76],
                repeatRows=1,
            )
            tabela_refeicoes.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), FUNDO_CABECALHO_TABELA),
                ("LINEBELOW", (0, 0), (-1, 0), 0.75, colors.Color(0.7, 0.7, 0.7)),
                ("LINEBELOW", (0, 1), (-1, -1), 0.5, colors.Color(0.85, 0.85, 0.85)),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ]))
            story.append(tabela_refeicoes)
        else:
            story.append(Paragraph("Nenhuma refeição encontrada.", celula_style))

        # =========================================================================
        # SALVAR DOCUMENTO
        # =========================================================================
        doc.build(story)


        async def compartilhar(caminho_saida):
            import platform
            caminho_pdf = caminho_saida
            sistema = platform.system()

            if sistema == "Linux" or sistema == "Windows":
                file_picker = ft.FilePicker()
                destino = await file_picker.save_file(
                    file_name="relatorio_glicemia.pdf",
                    allowed_extensions=["pdf"],
                )
                
                if destino:
                    import shutil
                    shutil.copy(caminho_pdf, destino)
                    page.show_dialog(ft.SnackBar(ft.Text(f"Salvo em: {destino}"),bgcolor=ft.Colors.GREEN))
            else:
                
                share = ft.Share()
    
                resultado = await share.share_files(
                    files=[
                        ft.ShareFile.from_path(
                            caminho_pdf,
                            name="Relatorio_Glicemico.pdf"
                        )
                    ],
                    title="Compartilhar relatório",
                    text="Relatório glicêmico do Glicapp",
                )
    
                print(f"Compartilhamento: {resultado.status}")
            page.update()

            

        page.run_task(compartilhar, caminho_saida)



        print(f"Relatório Glicêmico gerado com sucesso!\n{caminho_saida}")
        return caminho_saida

    #Carregar elementos da aba inicial
    def CarregarRelatorio():
        historico_variavel = ferramentas.ler_json('historico.json')
        # Campo de histórico (defina antes de usá-lo em outras funções)
        historico_tela = ft.Container(
            bgcolor=ft.Colors.TRANSPARENT,
            border_radius=32,border=ft.Border.all(1, ft.Colors.TRANSPARENT),
            padding=10,
            expand=True,width=page.width,
            content=ft.Column(controls=[],spacing=2,scroll=ft.ScrollMode.AUTO)
        )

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
                            ft.Text(f"Insulina calculada: {registro['insulina calculada']} U",selectable=True,),
                            ft.Text(f"Observação: {registro['observação']}",selectable=True,),
                            ft.Divider(),
                        ]
                    )
                )
            )
            
        
        return historico_tela



    #Travar caso não exista histórico
    if not ferramentas.arquivo_existe('historico.json'):
        conteudo_relatorio = [
            ferramentas.header(page=page,titulo='Relatório de Glicemia', icone=ft.Icons.DESCRIPTION_ROUNDED),
            ferramentas.container(page=page,controles=[ft.Text('Histórico não encontrado ou excluído!')])
        ]
        page.show_dialog(ft.SnackBar(ft.Text('Histórico não encontrado ou excluído!'),bgcolor=ft.Colors.RED))
    else:
        conteudo_relatorio = [
                ferramentas.header(page=page,titulo='Relatório de Glicemia', icone=ft.Icons.DESCRIPTION_ROUNDED),
                ferramentas.container(
                page=page,
                controles=[
                    ft.Column(
                        expand=True,
                        alignment=ft.MainAxisAlignment.START,
                        controls=[CarregarRelatorio()]
                        ),
                    ft.ElevatedButton(
                        height=50,
                        on_click=lambda _:gerar_relatorio_glicemico(
                            nome=ferramentas.ler_arquivo('nome.txt').strip(),
                            data_nascimento=f'{ferramentas.ler_arquivo("dia_nascimento.txt").strip()}/{ferramentas.ler_arquivo("mes_nascimento.txt").strip()}/{ferramentas.ler_arquivo("ano_nascimento.txt").strip()}',   
                            email=ferramentas.ler_arquivo('email.txt').strip(),
                            telefone=ferramentas.ler_arquivo('telefone.txt').strip(),
                            dados_json=os.path.join(ferramentas._Pasta_Global, 'historico.json'),
                            dados_extremos=os.path.join(ferramentas._Pasta_Global, 'historico_extremos.json'),
                            dados_refeicoes=os.path.join(ferramentas._Pasta_Global, 'refeicoes.json'),
                            caminho_saida=os.path.join(ferramentas._Pasta_Global, 'Relatorio_Glicemico.pdf')
                        ),
                        style=ft.ButtonStyle(bgcolor=getattr(ft.Colors, ferramentas.ler_arquivo("page_bgcolor.txt").strip(), ft.Colors.BLACK)),
                        content=ft.Row(
                            margin=ft.Margin.only(left=1,right=1),
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Icon(icon=ft.Icons.DESCRIPTION_ROUNDED,color=ferramentas.brightness_text(page),size=25),
                                ft.Text('Gerar relatório em PDF',size=20,expand=3,color=ferramentas.brightness_text(page), text_align=ft.TextAlign.CENTER),
                                ft.Icon(icon=ft.Icons.ARROW_FORWARD_IOS_ROUNDED,color=ft.Colors.TRANSPARENT,size=25),
                            ]
                        ),
                       
                    )
                ]
            )
        ]    


    page.views.append(
        ft.View(
            route="/relatorio",
            services=[file_picker],
            controls=conteudo_relatorio
        )
    )