# Glicapp👀️😊

Aplicativo para Controle do Diabetes Baseado na Contagem de Carboidratos

## Descrição

Glicapp é um aplicativo desenvolvido para auxiliar pessoas com diabetes no monitoramento da glicemia e na contagem de carboidratos, facilitando o controle alimentar e o acompanhamento de dados nutricionais. O app utiliza dados confiáveis de alimentos e oferece ferramentas para registro, análise e geração de relatórios personalizados.

## Funcionalidades Principais

- **Registro de glicemia**: Permite ao usuário registrar valores de glicemia ao longo do dia.
- **Contagem de carboidratos**: Calcula a quantidade de carboidratos ingeridos com base em alimentos cadastrados.
- **Consulta de alimentos**: Busca dados nutricionais de alimentos utilizando a API USDA FoodData Central.
- **Geração de relatórios**: Cria relatórios em PDF para acompanhamento médico e pessoal.
- **Gráficos e estatísticas**: Exibe gráficos de evolução da glicemia e consumo de carboidratos.
- **Configurações personalizadas**: Permite ajustar metas, horários e preferências do usuário.
- **Login e autenticação**: Garante segurança e privacidade dos dados.

## Estrutura dos Arquivos

- `src/main.py`: Arquivo principal de inicialização do aplicativo.
- `src/pages/`: Contém as páginas do app, como:
  - `home.py`: Página inicial e dashboard.
  - `login_page.py`: Tela de login e autenticação.
  - `glicapp.py`: Lógica principal do app.
  - `graficos.py`: Geração de gráficos estatísticos.
  - `relatorio.py`: Criação de relatórios em PDF.
  - `ferramentas.py`: Ferramentas auxiliares para cálculos e utilidades.
  - `configs.py`: Configurações do usuário e do app.
  - `hipoe.py`, `info_nutri.py`: Funcionalidades específicas (ex.: informações nutricionais, hipoglicemia).
- `src/assets/`: Imagens e ícones utilizados na interface.
- `src/phonenumbers/`: Biblioteca para manipulação e validação de números de telefone.
- `src/segno/`: Biblioteca para geração de QR Codes.
- `src/reportlab.zip`: Biblioteca para geração de PDFs.
- `apk/build/apk/`: Arquivos APK gerados para distribuição do app em Android.
- `pyproject.toml`: Configuração do projeto Python.

## Como Usar

1. **Instalação**: Baixe o APK na pasta `apk/build/apk/` e instale em seu dispositivo Android.
2. **Cadastro/Login**: Abra o app, realize o cadastro ou login.
3. **Registro de dados**: Insira valores de glicemia e alimentos consumidos.
4. **Consulta de alimentos**: Utilize a busca para encontrar dados nutricionais.
5. **Visualização**: Acesse gráficos e relatórios para acompanhamento.
6. **Configurações**: Ajuste metas e preferências conforme necessário.

## Licenças de Software

- **Python**: Licença PSF (Python Software Foundation License)
- **Flet**: Apache License 2.0
- **ReportLab**: BSD License
- **Segno**: MIT License
- **phonenumbers**: Apache License 2.0
- **Outras bibliotecas**: Consulte os arquivos de licença individuais nas respectivas pastas.

## API Utilizada

### USDA FoodData Central

O Glicapp utiliza a API USDA FoodData Central para obter dados nutricionais detalhados de alimentos. Esta API fornece informações como quantidade de carboidratos, proteínas, gorduras, calorias e outros nutrientes, permitindo ao usuário realizar uma contagem precisa e confiável.

- **Documentação**: https://fdc.nal.usda.gov/api-key-signup.html
- **Como funciona**: O app realiza requisições à API, recebe os dados em formato JSON e os apresenta ao usuário de forma organizada.

## Tecnologias Utilizadas

- **Python**: Linguagem principal do projeto, responsável pela lógica e integração das funcionalidades.
- **Flet**: Framework para desenvolvimento da interface gráfica multiplataforma.
- **ReportLab**: Geração de relatórios em PDF.
- **Segno**: Criação de QR Codes para compartilhamento de informações.
- **phonenumbers**: Validação e manipulação de números de telefone.

## Informações Adicionais

- **Repositório**: [Adicionar link do repositório aqui]
- **Contato**: [Adicionar e-mail ou canal de contato]
- **Referências**:

  - [USDA FoodData Central](https://fdc.nal.usda.gov/)
  - [Flet Framework](https://flet.dev/)
  - [ReportLab](https://www.reportlab.com/)
  - [Segno](https://segno.readthedocs.io/)
  - [phonenumbers](https://github.com/daviddrysdale/python-phonenumbers)
