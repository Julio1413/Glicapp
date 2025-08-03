import flet as ft
import pages.home
import pages.pasta_global
import tools.permission_handler
import os
import phonenumbers
import re
pasta_global = pages.pasta_global.pasta_global()
def configs(page):
    page.clean()
    #configuração de edição de dados
    def editar_dados(_):
        def validar_e_formatar_telefone(numero):
            try:
                numero = numero.strip().replace(" ", "").replace("-", "")
                if not numero.startswith("+"):
                    numero = "+55" + numero
                parsed = phonenumbers.parse(numero, None)
                if not phonenumbers.is_valid_number(parsed):
                    return None
                return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)
            except Exception:
                return None
        nome_fill = ft.TextField(label='Insira seu nome', keyboard_type=ft.KeyboardType.TEXT, color=ft.Colors.BLACK)
        tel_fill = ft.TextField(label='Telefone', hint_text="(00) 00000-0000", keyboard_type=ft.KeyboardType.PHONE, color=ft.Colors.BLACK)
        email_fill = ft.TextField(label='E-mail', keyboard_type=ft.KeyboardType.EMAIL, color=ft.Colors.BLACK)

        # Lê os dados salvos
        with open(os.path.join(pasta_global, "nome.txt"), "r") as file:
            nome_fill.value = file.read()
        with open(os.path.join(pasta_global, "telefone.txt"), "r") as file:
            tel_fill.value = file.read()
        with open(os.path.join(pasta_global, "email.txt"), "r") as file:
            email_fill.value = file.read()

        # Função de salvar dados editados
        def salvar_dados(_):
            nome = nome_fill.value.strip()
            telefone = tel_fill.value.strip()
            email = email_fill.value.strip()

            telefone_formatado = validar_e_formatar_telefone(telefone)

            if not nome or not telefone or not email:
                page.open(ft.SnackBar(ft.Text("Preencha todos os campos obrigatórios!"), open=True, bgcolor=ft.Colors.RED))
            elif not re.fullmatch(r"[A-Za-zÀ-ÿ\s]{2,}", nome) or not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email) or telefone_formatado is None:
                page.open(ft.SnackBar(ft.Text("Preencha todos os dados corretamente!"), open=True, bgcolor=ft.Colors.RED))
            else:
                with open(os.path.join(pasta_global, "nome.txt"), "w") as file:
                    file.write(nome)
                with open(os.path.join(pasta_global, "telefone.txt"), "w") as file:
                    file.write(telefone_formatado)
                with open(os.path.join(pasta_global, "email.txt"), "w") as file:
                    file.write(email)
                editar_config.open = False
                page.open(ft.SnackBar(ft.Text(f"{nome}, seus dados foram salvos com sucesso!"), open=True, bgcolor=ft.Colors.GREEN))
            page.update()

        # Cancelar configuração
        def cancel_editar_config(_):
            editar_config.open = False
            page.update()
        #pop up de configuração
        editar_config = ft.AlertDialog(bgcolor=ft.Colors.TRANSPARENT,barrier_color=ft.Colors.TRANSPARENT,
                content=
                    ft.Container(
                            blur=(15,15),
                            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                            margin=ft.margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.border_radius.all(20),
                            expand=True,
                            height=400,
                            width=400,
                            padding=ft.padding.all(6),
                            content=ft.Column(scroll=ft.ScrollMode.ALWAYS,
                                alignment=ft.MainAxisAlignment.START,
                                controls=[
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                        ft.Icon(name=ft.Icons.DATA_USAGE_ROUNDED),
                                        ft.Text("Editar dados",size=17,weight=ft.FontWeight.BOLD),
                                        ft.IconButton(tooltip='Você pode editar seus dados sempre que quiser!',icon=ft.Icons.INFO),
                                    ]),
                                    ft.Divider(height=1),
                                    ft.Text('\n',size=5),
                                    ft.Container(
                                        expand=False,
                                        margin=ft.margin.only(top=0,left=0,right=0,bottom=0),
                                        
                                        bgcolor=ft.Colors.with_opacity(0.9,ft.Colors.WHITE70),
                                        blur=(15,15),
                                        scale=0.95,
                                        
                                        border_radius=ft.border_radius.all(20),
                                        padding=10,
                                        alignment=ft.alignment.top_center,
                                        content=ft.Column(controls=[
                                            nome_fill,
                                            tel_fill,
                                            email_fill,
                                    ])),
                
                                    
                                    ft.Text('\n',expand=False),
                                    
                                    ft.Divider(height=1),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                        ft.TextButton("Cancelar",on_click=cancel_editar_config),
                                        ft.TextButton("Salvar",on_click=salvar_dados),
                                    ])
                                    ])))
        page.overlay.append(editar_config)
        editar_config.open = True
        page.update()
    #configuração da cor do fundo da página

    def color_config(_):
        
        #função da mudança das cores
        def cordefundo (_,cor_pagina):  # Apenas o nome da cor, sem "ft.Colors."
            page.bgcolor = getattr(ft.Colors,cor_pagina, ft.Colors.BLACK)
            with open(os.path.join(pasta_global, "page_bgcolor.txt"), "w") as file:
                file.write(cor_pagina)  # Salva só o nome da cor
            popup_color.open = False
            page.open(ft.SnackBar(ft.Text(f"A cor de fundo foi alterada para {cor_pagina} com sucesso!"), open=True,bgcolor=ft.Colors.GREEN))
            page.update()

        #cancelar configuração
        def cancel_color_config(_):
            popup_color.open = False
            page.update()
        #pop up de configuração
        popup_color = ft.AlertDialog(bgcolor=ft.Colors.TRANSPARENT,barrier_color=ft.Colors.TRANSPARENT,
                content=
                    ft.Container(
                            blur=(15,15),
                            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE70),
                            margin=ft.margin.only(top=4,left=4,right=4,bottom=4),
                            border_radius=ft.border_radius.all(20),
                            expand=True,
                            height=540,
                            width=400,
                            padding=ft.padding.all(6),
                            content=ft.Column(scroll=ft.ScrollMode.ALWAYS,
                                alignment=ft.MainAxisAlignment.START,
                                controls=[
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,controls=[
                                        ft.Icon(name=ft.Icons.FORMAT_COLOR_FILL_ROUNDED),
                                        ft.Text("Alterar cor de fundo",size=15,weight=ft.FontWeight.BOLD),
                                        ft.IconButton(tooltip='Personaize seu aplicativo de acompanhamento do diabetes!!',icon=ft.Icons.INFO),
                                    ]),
                                    ft.Divider(height=1),
                                    
                                    ft.Column(scroll=ft.ScrollMode.ALWAYS, spacing=3, controls=[
                                        ft.ElevatedButton(text='Azul claro (padrão)',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.LIGHT_BLUE,on_click=lambda _:cordefundo(_,'LIGHT_BLUE'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Rosa',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PINK_400,on_click=lambda _:cordefundo(_,'PINK_400'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Rosa claro',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PINK_200,on_click=lambda _:cordefundo(_,'PINK_200'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Roxo',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PURPLE_200,on_click=lambda _:cordefundo(_,'PURPLE_200'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Indigo',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.INDIGO_800,on_click=lambda _:cordefundo(_,'INDIGO_800'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Laranja',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.ORANGE,on_click=lambda _:cordefundo(_,'ORANGE'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Vinho',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.PINK_ACCENT_700,on_click=lambda _:cordefundo(_,'PINK_ACCENT_700'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Verde',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.LIGHT_GREEN_ACCENT_400,on_click=lambda _:cordefundo(_,'LIGHT_GREEN_ACCENT_400'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Vermelho',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.RED,on_click=lambda _:cordefundo(_,'RED'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        ft.ElevatedButton(text='Vermelho claro',icon=ft.Icons.CIRCLE,icon_color=ft.Colors.RED_200,on_click=lambda _:cordefundo(_,'RED_200'),bgcolor=ft.Colors.with_opacity(0.3,ft.Colors.GREY)),
                                        
                                    ]),
                                    
                                    ft.Text('\n',expand=True),
                                    
                                    ft.Divider(height=1),
                                    
                                    ft.Row(alignment=ft.MainAxisAlignment.END,controls=[
                                        ft.TextButton("Cancelar",on_click=cancel_color_config),
                                    ])
                                    ])))
        page.overlay.append(popup_color)
        popup_color.open = True
        page.update()

    #página
    header = ft.Container(
        margin=ft.margin.only(top=30),
        content=ft.Container( padding=ft.padding.only(left=10, right=10, bottom=10),
            border_radius=ft.border_radius.all(20),
            content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    ft.IconButton(icon_color=ft.Colors.WHITE,icon=ft.Icons.ARROW_BACK_IOS_ROUNDED,on_click=lambda _: pages.home.inicial(page)),
                    ft.Text(value="Configurações",color=ft.Colors.WHITE,size=20,weight=ft.FontWeight.BOLD,text_align=ft.TextAlign.CENTER),
                    ft.Icon(name=ft.Icons.SETTINGS,size=30,color=ft.Colors.WHITE)],
            ),
            height=50,
        ),
    )
    page.add(header,ft.Text('\n',size=5))
    
    def definir_tema(e):
        selected_index = e.control.selected_index
        if selected_index == 0:
            page.theme_mode = ft.ThemeMode.SYSTEM
        elif selected_index == 1:
            page.theme_mode = ft.ThemeMode.DARK
            page.brightness = ft.Brightness.DARK
        elif selected_index == 2:
            page.theme_mode = ft.ThemeMode.LIGHT
            page.brightness = ft.Brightness.LIGHT
        with open(os.path.join(pasta_global, "bright_mode.txt"), "w") as file:
            file.write(str(selected_index))
        page.update()

    bright_options = ft.CupertinoSlidingSegmentedButton(
        width=page.width,
        selected_index=0,
        on_change=definir_tema,thumb_color=ft.Colors.BLUE_700,
        padding=ft.padding.symmetric(7, 7),
        controls=[
            ft.Text("Auto"),
            ft.Text("Escuro"),
            ft.Text("Claro"),
        ],
    )
    with open(os.path.join(pasta_global, "bright_mode.txt"), "r") as file:
        bright_options.selected_index = int(file.read())
        
    per = tools.permission_handler.PermissionHandler()
    page.overlay.append(per)
    
    def request_permission(e):
        o = per.request_permission(tools.permission_handler.PermissionType.MANAGE_EXTERNAL_STORAGE)
        page.add(ft.SnackBar(ft.Text(f"Requested {tools.permission_handler.PermissionType.MANAGE_EXTERNAL_STORAGE}: {o}"),open=True,bgcolor=ft.Colors.GREEN))
        
    def request_permission2(e):
        o = per.request_permission(tools.permission_handler.PermissionType.STORAGE)
        page.add(ft.SnackBar(ft.Text(f"Requested {tools.permission_handler.PermissionType.STORAGE}: {o}"),open=True,bgcolor=ft.Colors.GREEN))
        
    #construção da página
    page.add(ft.Column(spacing=10,controls=[
        ft.Divider(height=0.5),
        ft.ElevatedButton(text='Cor de fundo',icon=ft.Icons.COLOR_LENS_ROUNDED,width=page.width,on_click=color_config),
        ft.Divider(height=0.5),
        ft.ElevatedButton(text='Editar dados',icon=ft.Icons.INFO_ROUNDED,width=page.width,on_click=editar_dados),
        ft.Divider(height=0.5),
        ft.ElevatedButton(text='Abrir configurações',icon=ft.Icons.SETTINGS_ROUNDED,width=page.width,on_click=lambda _: per.open_app_settings()),
        ft.Divider(height=0.5),
        ft.ElevatedButton(text='MANAGE EXTERNAL STORAGE',icon=ft.Icons.STORAGE_ROUNDED,width=page.width,on_click=request_permission),
        ft.ElevatedButton(text='STORAGE',icon=ft.Icons.STORAGE_ROUNDED,width=page.width,on_click=request_permission2),
        ft.Divider(height=0.5),
        bright_options,
        ft.Divider(height=0.5),
    ]))
    page.update()
