import json
import flet as ft
import flet_charts as fc
import requests
from pages import home, ferramentas
import asyncio

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent"


def get_api_key():
    """Lê a chave da API usada nas chamadas REST do Gemini."""
    if ferramentas.arquivo_existe('token_ia.txt'):
        api_key = ferramentas.ler_arquivo('token_ia.txt', '').strip()
        if api_key:
            return api_key
    print('[GEMINI] Token não encontrado')
    return None


def graficos(page):
    """Página de estatísticas com análise IA de dados glicêmicos."""

    api_key = get_api_key()
    if api_key is None:
        snack = ft.SnackBar(
            ft.Text('Chave da API não encontrada! Adicione uma nas configurações!'),
            bgcolor=ft.Colors.RED
        )
        page.show_dialog(snack)
        page.update()
        return

    def read_records():
        """Lê e processa registros de glicemia do histórico."""
        records = []

        if ferramentas.arquivo_existe('historico.json'):
            try:
                historico_variavel = json.loads(ferramentas.ler_arquivo('historico.json', '[]'))
            except Exception as e:
                print(f'[READ] Erro ao ler histórico.json: {e}')
                historico_variavel = []

            if isinstance(historico_variavel, list):
                for registro in historico_variavel:
                    try:
                        taxa = int(float(registro.get('taxa', '')))
                    except (ValueError, TypeError, AttributeError):
                        continue

                    data = registro.get('data', '')
                    if not isinstance(data, str):
                        data = ''
                    data = data.strip()
                    if not data:
                        data = f'registro {len(records) + 1}'
                    records.append({'data': data, 'taxa': taxa})

        if not records and ferramentas.arquivo_existe('base_historico.txt'):
            for idx, line in enumerate(ferramentas.ler_arquivo('base_historico.txt', '').splitlines()):
                try:
                    taxa = int(line.strip())
                except ValueError:
                    continue
                records.append({'data': f'registro {idx + 1}', 'taxa': taxa})

        print(f'[READ] Registros carregados: {len(records)}')
        return records

    def build_prompt(records):
        json_payload = json.dumps(records, ensure_ascii=False, indent=2)
        return f"""Você é um especialista em análise estatística de dados glicêmicos.

            Receberá um JSON contendo registros de glicemia realizados por um usuário.

            Sua tarefa é gerar uma análise estatística objetiva, com linguagem simples e acesivel, consistente e adequada para exibição em um aplicativo móvel de acompanhamento glicêmico.

            ## Regras Obrigatórias

            - Responda APENAS em Markdown.
            - Não utilize blocos de código.
            - Não utilize tabelas.
            - Não utilize HTML.
            - Não forneça diagnósticos médicos.
            - Não prescreva tratamentos.
            - Não sugira medicamentos.
            - Não cite diretrizes clínicas.
            - Não invente dados ausentes.
            - Baseie toda a análise exclusivamente nos registros recebidos.
            - Seja técnico, claro e conciso.
            - Máximo de 180 palavras.
            - Ignore registros inválidos ou incompletos.
            - Não apresente medianas, médias e amplitude.

            ## Análises Necessárias
            Calcule e interprete:

            - Média glicêmica.
            - Mediana.
            - Valor mínimo.
            - Valor máximo.
            - Amplitude glicêmica.
            - Variabilidade glicêmica.
            - Frequência de hipoglicemias (<70 mg/dL).
            - Frequência de hiperglicemias (>180 mg/dL).
            - Percentual de leituras na faixa-alvo (70–180 mg/dL).
            - Tendência geral dos registros.
            - Horários com maior ocorrência de valores fora da faixa.
            - Qualidade geral do controle glicêmico.

            ## Score Glicêmico
            Crie um índice denominado **Score Glicêmico**, variando de 0 a 100.

            Considere:

            - Percentual de leituras na faixa-alvo.
            - Variabilidade glicêmica.
            - Frequência de hipoglicemias.
            - Frequência de hiperglicemias.
            - Consistência dos registros.
            Classificações:

            - 90–100 → Excelente
            - 75–89 → Boa
            - 60–74 → Moderada
            - 40–59 → Insatisfatória
            - 0–39 → Crítica

            ## Tratamento de Poucos Dados
            Se houver menos de 10 medições:

            - Informe que a amostra é limitada.
            - Evite conclusões fortes.
            - Reduza a confiança da análise.
            - Ainda calcule as estatísticas disponíveis.

            ## Formato Obrigatório

            # Análise Glicêmica

            ## Score Glicêmico
            **XX/100** — Classificação

            ## Resumo
            Texto objetivo com no máximo 60 palavras.

            ## Tendência
            Texto curto descrevendo o comportamento geral observado.

            ## Horários Críticos

            - Horário ou período identificado.
            - Horário ou período identificado.

            ## Confiabilidade da Análise
            Alta, Média ou Baixa, com justificativa breve baseada na quantidade e distribuição dos registros.

            Retorne apenas o Markdown final, sem comentários adicionais.

            Dados:
            {json_payload}
            Média Glicêmica: {sum(r['taxa'] for r in records) / len(records) if records else 0:.0f}
            Meta Glicêmica: {ferramentas.ler_arquivo('META.txt').strip()}
            """

    async def gerar_texto(prompt):
        """Gera análise usando a API REST do Gemini via requests."""
        try:
            print('[GEMINI] Iniciando geração de texto via REST...')

            payload = {
                "contents": [
                    {
                        "role": "user",
                        "parts": [
                            {
                                "text": prompt
                            }
                        ]
                    }
                ]
            }

            def post_request():
                return requests.post(
                    GEMINI_API_URL,
                    headers={
                        "x-goog-api-key": api_key,
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=60,
                )

            response = await asyncio.to_thread(post_request)
            if not response.ok:
                detalhe_erro = response.text.strip()
                raise RuntimeError(
                    f'API Gemini retornou HTTP {response.status_code}'
                    + (f': {detalhe_erro[:300]}' if detalhe_erro else '')
                )

            try:
                data = response.json()
            except ValueError:
                raise RuntimeError(f'Resposta inválida da API REST: {response.text[:300]}')

            resposta_texto = ""
            candidates = data.get("candidates", [])
            if candidates:
                content = candidates[0].get("content", {})
                parts = content.get("parts", [])
                if parts:
                    textos = [part.get("text", "") for part in parts if isinstance(part, dict)]
                    resposta_texto = "".join(textos).strip()

            if resposta_texto:
                md_response.value = ''
                page.update()
                for char in resposta_texto:
                    md_response.value += char
                    page.update()
                    await asyncio.sleep(0.01)
                print('[GEMINI] Análise gerada com sucesso')
            else:
                md_response.value = 'Erro: Resposta vazia da API REST'
                print('[GEMINI] Resposta vazia da API REST')
            
            page.update()
            
        except Exception as e:
            error_msg = str(e)
            print(f'[GEMINI] Erro ao gerar texto via REST: {error_msg}')
            md_response.value = f'Erro ao gerar análise: {error_msg}'
            
            page.snack_bar = ft.SnackBar(
                content=ft.Text(error_msg[:200], size=12),
                bgcolor=ft.Colors.RED,
                open=True
            )
            page.update()


    coluna_principal = ft.Column(alignment=ft.MainAxisAlignment.START, expand=True, spacing=12, controls=[])
    records = read_records()

    if len(records) >= 5:
        md_response = ft.Markdown(value='Gerando análise de IA...', selectable=True)
    else:
        md_response = ft.Markdown(value='Dados insuficientes!', selectable=True)


    markdown_column = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        alignment=ft.MainAxisAlignment.START,
        controls=[md_response],
    )
    markdown_container = ft.Container(
        expand=True,
        width=page.width,
        height=320,
        content=markdown_column,
    )

    def load_chart(e=None):
        """Carrega gráfico e inicia geração de análise IA."""
        records = read_records()

        if not records:
            coluna_principal.controls = [
                ft.Text('Histórico não encontrado ou excluído.', size=16, weight=ft.FontWeight.BOLD),
                markdown_container,
            ]
            page.snack_bar = ft.SnackBar(
                ft.Text('Histórico não encontrado ou excluído.'),
                open=True,
                bgcolor=ft.Colors.RED,
            )
            page.update()
            return

        taxas = [registro['taxa'] for registro in records]
        media_rates = sum(taxas) // len(taxas)
        quantidade_taxas = len(taxas)

        data_points = [fc.LineChartDataPoint(i + 1, taxa) for i, taxa in enumerate(taxas)]
        data_series = [
            fc.LineChartData(
                points=data_points,
                stroke_width=2,
                color=page.bgcolor,
                curved=True,
                rounded_stroke_cap=True,
            ),
        ]

        chart = fc.LineChart(
            data_series=data_series,
            tooltip=fc.LineChartTooltip(bgcolor=ft.Colors.with_opacity(0.0, ft.Colors.GREY_100)),
            width=page.width,
            height=150,
        )

        media_text = ft.Text(f'Média: {media_rates:.0f}', size=14, weight=ft.FontWeight.BOLD)
        quantidade_text = ft.Text(f'Taxas salvas: {quantidade_taxas}', size=14, weight=ft.FontWeight.BOLD)
        vg = ft.Text('Visão geral:', size=20, weight=ft.FontWeight.BOLD)
        
        md_response.value = 'Gerando análise com IA...'
        markdown_column.controls = [md_response]
        coluna_principal.controls = [vg, media_text, quantidade_text, chart, markdown_container]
        page.update()

        print('[GRAPH] Gerando prompt e iniciando API REST...')
        if len(records) >= 5:
            prompt = build_prompt(records)
            asyncio.create_task(gerar_texto(prompt))
        else:
            md_response.value = 'Dados insuficientes para gerar uma análise de IA.'
            page.update()

    container_principal = ferramentas.container(page=page, controles=[coluna_principal])
    page.views.append(
        ft.View(
            route='/estatisticas',
            controls=[
                ferramentas.header(titulo='Estatísticas', icone=ft.Icons.INSIGHTS, page=page),
                container_principal,
            ]
        )
    )
    load_chart()
    page.update()
