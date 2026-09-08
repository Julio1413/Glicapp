import flet as ft
import datetime as dt
import re, phonenumbers , os
from pages import ferramentas, home

#obter pasta global
pasta_global = ferramentas.pasta_global()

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


    def confirmar (e):
        async def abrir_termos(e):
            await ft.UrlLauncher().launch_url(
                ft.Url(
                    url="https://sites.google.com/view/cubepy/nossos-apps/glicapp/termos-de-uso-e-política-de-privacidade-glicapp",
                    target=ft.UrlTarget.BLANK,
                )
            )
            page.update()
        def cancelar(e):
            dialog.open = False
            page.update()
        def login_process(e):
            nome = nome_fill.value.strip()
            telefone = tel_fill.value.strip()
            email = email_fill.value.strip()
            cancelar(e)
            if not all([nome, telefone, email]):
                page.overlay.append(ft.SnackBar(ft.Text("Preencha todos os campos obrigatórios!"), open=True, bgcolor=ft.Colors.RED))
                page.update()
            else:
                telefone_formatado = validar_e_formatar_telefone(telefone)
                if not re.fullmatch(r"[A-Za-zÀ-ÿ\s]{2,}", nome) or not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email) or telefone_formatado is None:
                    page.overlay.append(ft.SnackBar(ft.Text("Preencha todos os dados corretamente!"), open=True, bgcolor=ft.Colors.RED))
                    page.update()
                else:
                    ferramentas.criar_arquivo("nome.txt", nome)
                    ferramentas.criar_arquivo("telefone.txt", telefone_formatado)
                    ferramentas.criar_arquivo("email.txt", email)
                    ferramentas.criar_arquivo("dia_nascimento.txt", dia_n.value)
                    ferramentas.criar_arquivo("mes_nascimento.txt", mes_n.value)
                    ferramentas.criar_arquivo("ano_nascimento.txt", ano_n.value)

                    home.inicial(page)
                    page.overlay.append(ft.SnackBar(ft.Text("Bem-vindo(a) ao Glicapp!"), open=True, bgcolor=ft.Colors.GREEN))
        # Configuração do pop-up
        
        dialog = ft.AlertDialog(bgcolor=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),barrier_color=ft.Colors.with_opacity(0.0,ft.Colors.WHITE),
            content=ft.Container(
                            blur=(15,15),
                            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                            margin=ft.Margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.BorderRadius.all(32),
                            expand=True,
                            height=370,
                            width=400,
                            padding=ft.Padding.all(6),
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.START,
                                controls=[
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                        ft.Icon(icon=ft.Icons.DEVICES_OTHER_ROUNDED),
                                        ft.Text("Continuar",size=17,weight=ft.FontWeight.BOLD),
                                        ft.IconButton(icon=ft.Icons.INFO),
                                    ]),
                                    ft.Divider(height=1),
                                    ft.Text('\n',size=3),
                                    
                                    ft.Text('Ao continuar, você concorda com as política de uso e privacidade do Glicapp.',size=15,weight=ft.FontWeight.BOLD),
                                    ft.Column(alignment=ft.MainAxisAlignment.CENTER,expand=True,controls=[
                                        ft.Row(alignment=ft.MainAxisAlignment.CENTER,expand=True,controls=[ft.ElevatedButton(style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=15)),content=ft.Text('Política de uso e privacidade'),icon=ft.Icons.LOCK_ROUNDED,height = 100,on_click=abrir_termos)]),
                                        ]),
                                    
                                    ft.Divider(height=1),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                        ft.TextButton("Cancelar",on_click=cancelar),
                                        ft.TextButton("Continuar",on_click=login_process),
                                    ])
                                    ])),
        
        )
        page.show_dialog(dialog)
        page.update()
    header = ft.Container(
        margin=ft.Margin.only(top=15,left=10),
        content=ft.Container(
            padding=0,border_radius=ft.BorderRadius.all(20),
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
        width=105,label='Dia',label_style=ft.TextStyle(size=13),border_radius=20,
        options=[
            ft.dropdown.Option(i) for i in range(1,32)
        ],
    )
    mes_n = ft.Dropdown(
        width=105,label='Mês',label_style=ft.TextStyle(size=13),border_radius=20,
        options=[
            ft.dropdown.Option(i) for i in range(1, 13)
        ],
    )
    ano_atual = dt.datetime.now().year
    ano_n = ft.Dropdown(
        width=105,border_radius=20,
        label='Ano',
        label_style=ft.TextStyle(size=13),
        options=[ft.dropdown.Option(str(ano)) for ano in range(ano_atual, ano_atual - 151, -1)]
    )
    #organização das entradas
    data_fill = ft.Row(spacing=10,alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[dia_n,mes_n,ano_n])

    #outras entradas
    nome_fill = ft.TextField(label='Seu nome',width=page.width,border_radius=20)
    tel_fill = ft.TextField(label='Telefone',hint_text="(00) 00000-0000",keyboard_type=ft.KeyboardType.PHONE,width=page.width,border_radius=20)
    email_fill = ft.TextField(label='E-mail',hint_text='seuemail@email.com',keyboard_type=ft.KeyboardType.EMAIL,width=page.width,border_radius=20)
    #outros elementos
    aviso = ft.TextField(border_color=ft.Colors.TRANSPARENT,expand=True,multiline=True,read_only=True,value='Aviso Importante!\nO uso deste aplicativo sem recomendação médica ou sem os dados essenciais (RIC, FSI e META glicêmica) para contagem de carboidratos pode resultar em cálculos incorretos.\nConsulte sempre um profissional de saúde antes de utilizar o app.\n Os dados inseridos no aplicativo serão armazenados localmente e poderão ser utilizados para relatórios personalizados destinados ao acompanhamento profissional.',border_radius=20)
    
    #botões
    prosseguir_btn = ft.ElevatedButton(icon=ft.Icons.ARROW_CIRCLE_RIGHT,content=ft.Text("Continuar"),width=300,on_click=confirmar)
    linebtn = ft.Row(alignment=ft.MainAxisAlignment.CENTER,controls=[prosseguir_btn])
    
    #construção da página
    arquivo_cor = "page_bgcolor.txt"
    
    if ferramentas.arquivo_existe(arquivo_cor):
        cor_pagina = ferramentas.ler_arquivo(arquivo_cor).strip()
    else:
        cor_pagina = "LIGHT_BLUE"
        page.views[-1].bgcolor = getattr(ft.Colors, cor_pagina, ft.Colors.BLACK)
        ferramentas.criar_arquivo(arquivo_cor, cor_pagina)
    page.views.append(
        ft.View(
            route='/login',
            bgcolor=getattr(ft.Colors, cor_pagina, ft.Colors.BLACK),
            controls=[
                header,
                ft.Text('\n',size=5),
                ferramentas.container(page=page,controles=[
                ft.Text('  Seus dados serão salvos localmente.',size=15,weight=ft.FontWeight.BOLD),
                nome_fill,
                email_fill,
                tel_fill,
                ft.Text('  Data de nascimento.',size=15,weight=ft.FontWeight.BOLD),
                data_fill,
                aviso, 
                linebtn       
                    ]
                )
            ]
        )
    )

