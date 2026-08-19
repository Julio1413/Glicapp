import flet as ft
from flet.controls.services.share import Share

from pages import ferramentas, home
import io,json, os, matplotlib, statistics
from datetime import datetime
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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
    Gera um gráfico de linha da variação glicêmica com matplotlib e retorna
    um Flowable Image (reportlab) pronto para ser inserido na story.

    Inclui uma faixa de referência (70–180 mg/dL) e uma linha pontilhada
    marcando a média das taxas.
    """
    largura_pol = largura_pt / 72.0  # pontos -> polegadas
    altura_pol = largura_pol * 0.45

    fig, ax = plt.subplots(figsize=(largura_pol, altura_pol), dpi=150)

    eixo_x = list(range(1, len(taxas) + 1))
    ax.plot(eixo_x, taxas, marker="o", markersize=4, linewidth=1.6, color="#1A4D99", zorder=3)

    ## Faixa de referência de glicemia considerada dentro da meta (70-180 mg/dL)
    ax.axhspan(70, 180, color="#2E7D32", alpha=0.08, zorder=1)

    ## Linha pontilhada com a média
    if media is not None:
        ax.axhline(media, color="#B45309", linestyle="--", linewidth=1.2, zorder=2, label=f"Média: {media:.1f} mg/dL")
        ax.legend(loc="upper right", fontsize=8, frameon=False)

    ax.set_ylabel("Taxa (mg/dL)", fontsize=9)
    ax.set_xticks(eixo_x)
    ax.set_xticklabels(rotulos, rotation=40, ha="right", fontsize=7)
    ax.tick_params(axis="y", labelsize=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#dddddd", linewidth=0.6, zorder=0)
    fig.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png")
    plt.close(fig)
    buffer.seek(0)

    altura_pt = largura_pt * (altura_pol / largura_pol)
    return Image(buffer, width=largura_pt, height=altura_pt)



def relatorio(page):
   
    #gerar pdf
    def gerar_relatorio_glicemico(
        nome,
        data_nascimento,
        email,
        telefone,
        dados_json,
        caminho_saida="Relatorio_Glicemico.pdf",
    ):
       

        NOME = nome
        DATA_NASCIMENTO = data_nascimento
        EMAIL = email
        TELEFONE = telefone

        ## [data]: Coleta automática da data atual de geração do relatório
        DATA_GERACAO = datetime.now().strftime("%d/%m/%Y")

        ## Carrega os registros a partir do JSON (arquivo ou lista já decodificada)
        if isinstance(dados_json, str):
            with open(dados_json, "r", encoding="utf-8") as f:
                DADOS_GLICEMIA = json.load(f)
        else:
            DADOS_GLICEMIA = dados_json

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

        ## --- Template 3: Gráfico (um único frame com título, imagem e estatísticas) -
        frame_grafico = Frame(MARGEM, MARGEM, largura_util, altura_util, id="grafico")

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
        # SALVAR DOCUMENTO
        # =========================================================================
        doc.build(story)


        async def compartilhar(caminho_saida):
            caminho_pdf = caminho_saida

            destino = await ft.FilePicker().save_file(
                file_name="relatorio_glicemia.pdf",
                allowed_extensions=["pdf"],
            )
            if destino:
                import shutil
                shutil.copy(caminho_pdf, destino)
                page.show_dialog(ft.SnackBar(ft.Text(f"Salvo em: {destino}"),bgcolor=ft.Colors.GREEN))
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
                        on_click=lambda _:gerar_relatorio_glicemico(
                            nome=ferramentas.ler_arquivo('nome.txt').strip(),
                            data_nascimento=f'{ferramentas.ler_arquivo("dia_nascimento.txt").strip()}/{ferramentas.ler_arquivo("mes_nascimento.txt").strip()}/{ferramentas.ler_arquivo("ano_nascimento.txt").strip()}',   
                            email=ferramentas.ler_arquivo('email.txt').strip(),
                            telefone=ferramentas.ler_arquivo('telefone.txt').strip(),
                            dados_json=os.path.join(ferramentas._Pasta_Global, 'historico.json'),
                            caminho_saida=os.path.join(ferramentas._Pasta_Global, 'Relatorio_Glicemico.pdf')
                        ),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(icon=ft.Icons.DESCRIPTION_ROUNDED,color=ferramentas.brightness_text(page)),
                                ft.Text('Gerar relatório em PDF', weight=ft.FontWeight.BOLD,color=ferramentas.brightness_text(page))
                            ]
                        )
                    )
                ]
            )
        ]    


    page.views.append(
        ft.View(
            route="/relatorio",
            controls=conteudo_relatorio
        )
    )