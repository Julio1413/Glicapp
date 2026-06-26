import json
import flet as ft
import flet_charts as fc
from google.genai import Client
from pages import home, ferramentas
import asyncio

# Cliente Gemini singleton global - evita destruição por garbage collection
_gemini_client = None


def get_client():
    """Retorna o cliente singleton Gemini, criando-o apenas uma vez se necessário."""
    global _gemini_client
    
    if _gemini_client is not None:
        return _gemini_client
    
    if ferramentas.arquivo_existe('token_ia.txt'):
        api_key = ferramentas.ler_arquivo('token_ia.txt', '').strip()
        if api_key:
            try:
                _gemini_client = Client(api_key=api_key)
                print('[GEMINI] Cliente criado com sucesso')
                return _gemini_client
            except Exception as e:
                print(f'[GEMINI] Erro ao criar cliente: {e}')
                return None
    
    print('[GEMINI] Token não encontrado')
    return None


def graficos(page):
    """Página de estatísticas com análise IA de dados glicêmicos."""
    
    client = get_client()
    if client is None:
        snack = ft.SnackBar(
            ft.Text('Chave de API não encontrada! Adicione uma nas configurações!'),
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
        """Constrói o prompt para análise estatística com regras específicas."""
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
        """Gera análise usando Gemini API de forma assíncrona com cliente reutilizável."""
        try:
            print('[GEMINI] Iniciando geração de texto...')
            print(f'[GEMINI] Estado do cliente: {client is not None}')
            
            if client is None:
                md_response.value = 'Cliente não disponível.'
                page.update()
                return
            
            # Executar em thread para não bloquear UI
            response = await asyncio.to_thread(
                client.models.generate_content,
                model='gemini-3.1-flash-lite',
                contents=prompt
            )
            
            if response and hasattr(response, 'text') and response.text:
                md_response.value = ''
                page.update()
                for char in response.text:
                    md_response.value += char
                    page.update()
                    await asyncio.sleep(0.01)
                print('[GEMINI] Análise gerada com sucesso')
            else:
                md_response.value = 'Erro: Resposta vazia da API'
                print('[GEMINI] Resposta vazia ou sem atributo text')
            
            page.update()
            
        except Exception as e:
            error_msg = str(e)
            print(f'[GEMINI] Erro ao gerar texto: {error_msg}')
            md_response.value = f'Erro ao gerar análise: {error_msg}'
            
            page.snack_bar = ft.SnackBar(
                content=ft.Text(error_msg[:200], size=12),
                bgcolor=ft.Colors.RED,
                open=True
            )
            page.update()

    page.clean()
    page.add(ferramentas.header(titulo='Estatísticas', icone=ft.Icons.INSIGHTS, page=page))

    coluna_principal = ft.Column(alignment=ft.MainAxisAlignment.START, expand=True, spacing=12, controls=[])
    md_response = ft.Markdown(value='Gerando análise de IA...', selectable=True)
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

        print('[GRAPH] Gerando prompt e iniciando IA...')
        prompt = build_prompt(records)
        asyncio.create_task(gerar_texto(prompt))

    container_principal = ferramentas.container(page=page, controles=[coluna_principal])
    page.add(container_principal)
    load_chart()
    page.update()
