import flet as ft
import pages.home
import pages.pasta_global
import pages.brightness
import os
import datetime as dt
import re
import phonenumbers

#obter pasta global
pasta_global = pages.pasta_global.pasta_global()

def validar_nome(nome):
    return re.fullmatch(r"[A-Za-zÀ-ÿ\s]{2,}", nome.strip()) is not None

def validar_email(email):
    return re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email.strip()) is not None

def validar_e_formatar_telefone(numero):
    try:
        numero = numero.strip().replace(" ", "").replace("-", "")
        if not numero.startswith("+"):
            numero = "+55" + numero
        parsed = phonenumbers.parse(numero, None)
        if not phonenumbers.is_valid_number(parsed):
            return None
        # Formato nacional bonito
        return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)
    except Exception:
        return None

def login_page_1(page):
    page.bgcolor = ft.Colors.LIGHT_BLUE
    def login_process(e):
        nome = nome_fill.value.strip()
        telefone = tel_fill.value.strip()
        email = email_fill.value.strip()

        if not all([nome, telefone, email]):
            page.add(ft.SnackBar(ft.Text("Preencha todos os campos obrigatórios!"), open=True, bgcolor=ft.Colors.RED))
        else:
            telefone_formatado = validar_e_formatar_telefone(telefone)
            if not re.fullmatch(r"[A-Za-zÀ-ÿ\s]{2,}", nome) or not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email) or telefone_formatado is None:
                page.add(ft.SnackBar(ft.Text("Preencha todos os dados corretamente!"), open=True, bgcolor=ft.Colors.RED))
            else:
                with open(os.path.join(pasta_global, "nome.txt"), "w") as f:
                    f.write(nome)
                with open(os.path.join(pasta_global, "telefone.txt"), "w") as f:
                    f.write(telefone_formatado)  # <- Aqui usamos o número formatado!
                with open(os.path.join(pasta_global, "email.txt"), "w") as f:
                    f.write(email)
                with open(os.path.join(pasta_global, "dia_nascimento.txt"), "w") as f:
                    f.write(dia_n.value)
                with open(os.path.join(pasta_global, "mes_nascimento.txt"), "w") as f:
                    f.write(mes_n.value)
                with open(os.path.join(pasta_global, "ano_nascimento.txt"), "w") as f:
                    f.write(ano_n.value)

                pages.home.inicial(page)
                page.add(ft.SnackBar(ft.Text("Bem-vindo(a) ao Glicapp!"), open=True, bgcolor=ft.Colors.GREEN))

        page.update()


    header = ft.Container(
        margin=ft.margin.only(top=15,left=10),
        content=ft.Container(
            padding=0,border_radius=ft.border_radius.all(20),
            content=ft.Row(alignment=ft.MainAxisAlignment.START,
                controls=[
                    ft.Text(value="Bem vindo(a) ao Glicapp!",color=ft.Colors.WHITE,size=23,weight=ft.FontWeight.BOLD),
                ],
            ),
            height=50,
        ),
    )
    #entrada da página
    dia_n = ft.Dropdown(
        width=105,label='Dia',label_style=ft.TextStyle(size=13),
        options=[
            ft.dropdown.Option(i) for i in range(1,32)
        ],
    )
    mes_n = ft.Dropdown(
        width=105,label='Mês',label_style=ft.TextStyle(size=13),
        options=[
            ft.dropdown.Option(i) for i in range(1, 13)
        ],
    )
    ano_atual = dt.datetime.now().year
    ano_n = ft.Dropdown(
        width=105,
        label='Ano',
        label_style=ft.TextStyle(size=13),
        options=[ft.dropdown.Option(str(ano)) for ano in range(ano_atual, ano_atual - 151, -1)]
    )
    #organização das entradas
    data_fill = ft.Row(spacing=10,alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[dia_n,mes_n,ano_n])

    #outras entradas
    nome_fill = ft.TextField(label='Seu nome')
    tel_fill = ft.TextField(label='Telefone',hint_text="(00) 00000-0000",keyboard_type=ft.KeyboardType.PHONE)
    email_fill = ft.TextField(label='E-mail',hint_text='seuemail@email.com',keyboard_type=ft.KeyboardType.EMAIL)
    #outros elementos
    aviso = ft.TextField(expand=True,multiline=True,read_only=True,value='Aviso Importante!\n\nO uso deste aplicativo sem recomendação médica ou sem os dados essenciais (RIC, FSI e META glicêmica) para contagem de carboidratos pode resultar em cálculos incorretos.\n\nConsulte um profissional de saúde antes de utilizar o app.\n\nSeus dados serão salvos para serem utilizados em relatóricos personalizados para o profissional da sua escolha cso use o "Glicapp para Médicos".'
                    )
    
    #botões
    prosseguir_btn = ft.ElevatedButton(icon=ft.Icons.ARROW_CIRCLE_RIGHT,text='Continuar',width=300,on_click=login_process)
    linebtn = ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[prosseguir_btn])
    
    #construção da página
    page.add(header,ft.Text('\n',size=5))
    container_color = pages.brightness.brightness(page)
    page.add(
        ft.Container(
            expand=True,
            margin=ft.margin.all(-10),
            padding=ft.padding.all(17),
            border_radius=ft.border_radius.only(top_left=35, top_right=35),
            bgcolor=container_color,
            alignment=ft.alignment.top_center,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.START,
                controls=[
                    ft.Text('  Seus dados serão salvos localmente.',size=15,weight=ft.FontWeight.BOLD),
                    nome_fill,
                    email_fill,
                    tel_fill,
                    ft.Text('  Data de nascimento.',size=15,weight=ft.FontWeight.BOLD),
                    data_fill,
                    ft.Icon(name=ft.Icons.WARNING_ROUNDED,color=ft.Colors.RED),
                    aviso, 
                    linebtn       
                ]
            )
        )
    )

