from pages import home
import flet as ft, os, platform
import json
# padding geral da ui

_Pasta_Global = None

def pasta_global():
    return _Pasta_Global


def set_pasta_global(pasta):
    global _Pasta_Global
    _Pasta_Global = pasta
    if pasta:
        os.makedirs(pasta, exist_ok=True)


def caminho_arquivo(nome: str):
    return os.path.join(_Pasta_Global, nome) if _Pasta_Global else None


def padding():
    return 17
# cor para janela
def brightness(page):
    if page.theme_mode == ft.ThemeMode.LIGHT:
        container_color = ft.Colors.WHITE
    else:
        container_color = ft.Colors.BLACK_87
    page.update()
    return container_color

#cor para texto
def brightness_text(page):
    if page.theme_mode == ft.ThemeMode.LIGHT:
        text_color = ft.Colors.BLACK_87
    else:
        text_color = ft.Colors.WHITE
    page.update()
    return text_color

#Operações com arquivos

def criar_arquivo(nome:str,conteudo:str,metodo='w'):
    if _Pasta_Global: #local
        with open(os.path.join(_Pasta_Global,nome), metodo, encoding="utf-8") as f:
            f.write(conteudo)

        
def ler_arquivo(nome: str, default=None):
    if _Pasta_Global:
        caminho = os.path.join(_Pasta_Global, nome)
        if os.path.exists(caminho):
            with open(caminho, "r", encoding="utf-8") as f:
                return f.read()
        else:
            return default

def ler_json(nome:str):
    return json.loads(ler_arquivo(nome))


def deletar_arquivo(nome:str):
    if _Pasta_Global:
        if os.path.exists(os.path.join(_Pasta_Global,nome)):
            os.remove(os.path.join(_Pasta_Global,nome))
        
def arquivo_existe(nome: str):
    if _Pasta_Global:
        return os.path.exists(os.path.join(_Pasta_Global, nome))
    return False



#ferramentas de interface (header e container)
 
def header(
    titulo,
    icone,
    page,
    destino="/",                       # <- agora é string de rota, não função
    icone_btn=ft.Icons.ARROW_BACK_IOS_ROUNDED,
):
    return ft.Column(controls=[ft.Container(height=90,margin=-10,
        content=ft.Container(alignment=ft.Alignment.BOTTOM_CENTER,
            padding=ft.Padding.only(left=padding(), right=padding(), bottom=10),
            blur=(10, 10),
            content=ft.Row(
                controls=[
                    ft.IconButton(
                        icon_color=ft.Colors.WHITE,
                        icon=icone_btn,
                        on_click=lambda _: page.navigate(destino),   # <- única mudança real
                        icon_size=25,
                    ),
                    ft.Text(value=titulo, color=ft.Colors.WHITE, size=20, weight=ft.FontWeight.BOLD),
                    ft.Icon(icon=icone, color=ft.Colors.WHITE, size=30),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            height=50,
        ),
    ),
    ft.Text(f'\n', size=1)
                               ])


def container(page,
              controles=[],
              scroll='none'
              ):
    return ft.Container(
            expand=True,
            margin=ft.Margin.all(-10),
            padding=ft.Padding.all(17),
            border_radius=ft.BorderRadius.only(top_left=42, top_right=42),
            bgcolor=brightness(page),
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                scroll=scroll,
                alignment=ft.MainAxisAlignment.START,
                controls=controles
            )
        )
def dialog(page,
    titulo,
    icone_d,
    icone_e,
    funcao_btn='',
    texto_btn='',
    conteudo=[]
):
    if funcao_btn and texto_btn: btn2 = ft.TextButton(texto_btn, on_click=funcao_btn)
    else: btn2=ft.Text('')
    
   
    dlg = ft.AlertDialog(
        bgcolor=ft.Colors.with_opacity(0.0, ft.Colors.WHITE),
        barrier_color=ft.Colors.with_opacity(0.5, ft.Colors.BLACK),
        content=ft.Container(
            blur=(10, 10),
            bgcolor=ft.Colors.WHITE.with_opacity(0.2, ft.Colors.WHITE_70),
            margin=ft.Margin.only(top=6,left=4,right=4,bottom=4),
            border_radius=ft.BorderRadius.all(20),
            expand=True,
            height=450,
            width=400,
            padding=ft.Padding.all(6),
            content=ft.Column(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    # título
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Icon(icon=icone_d),
                            ft.Text(titulo, size=17, weight=ft.FontWeight.BOLD),
                            ft.Icon(icon=icone_e),
                        ]
                    ), 
                    ft.Divider(height=1),
                    ft.Column(width=400,
                        scroll=ft.ScrollMode.AUTO,
                        alignment=ft.MainAxisAlignment.START,
                        expand=True,
                        controls=[       
                            ft.Text('\n', size=3),
                            # conteúdo do dialog
                            ft.Column(controls=conteudo, alignment=ft.MainAxisAlignment.START),
                            ft.Text('\n', size=3),
                        ]
                    ),
                    ft.Divider(height=1),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ft.TextButton("Cancelar", on_click=lambda e: fechar_dialog(page, dlg)),
                            btn2
                        ]
                    )
                ]
            )
        )
    )


    return dlg

def fechar_dialog(page, dlg):
    dlg.open = False
    page.update()

def SnackBar(page,controls=[]):
    return ft.SnackBar(
                elevation=0,
                bgcolor=ft.Colors.TRANSPARENT,
                padding=0,
                content=ft.Container(
                    bgcolor=ft.Colors.with_opacity(0.5, brightness(page)),
                    padding=15,
                    blur=ft.Blur(15, 15, ft.BlurTileMode.MIRROR),
                    border_radius=ft.BorderRadius(top_left=32, top_right=32,bottom_left=0,bottom_right=0),
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.START,
                        controls=controls
                    )
                )
            )
def bgcolor():
    cor = ler_arquivo("page_bgcolor.txt", "LIGHT_BLUE")
    if not cor:
        cor = "LIGHT_BLUE"
    return getattr(ft.Colors, cor.strip(), ft.Colors.BLACK)
            