from flet import Page, Text, SnackBar, Colors, ThemeMode,Icons,Column,Row,TextField,ElevatedButton,KeyboardType,FontWeight,MainAxisAlignment,Icon
import os
import datetime as dt
from pages import ferramentas
def hipoe(page):
    pasta_global = ferramentas.pasta_global()
    page.clean()
    arquivo_historico = os.path.join(pasta_global, "historico_hipoe.txt")
    def excluir_historico_hipoe(_):
        def confirmar_exclusao_hipoe(_):
            if os.path.exists(arquivo_historico):
                os.remove(arquivo_historico)
            page.open(SnackBar(content=Text("Histórico excluído com sucesso!"),bgcolor=Colors.GREEN))
            hipoe_texto.value = ''
            dialogo.open = False
            page.update()
        dialogo = ferramentas.dialog(
            page=page,
            titulo='Excluir histórico',
            icone_d=Icons.DELETE,
            icone_e=Icons.INFO,
            funcao_btn=confirmar_exclusao_hipoe,
            texto_btn='Excluir',
            conteudo=[
                Row(alignment=MainAxisAlignment.CENTER,controls=[
                                        Icon(name=Icons.DELETE_FOREVER_ROUNDED,color=Colors.RED,size=130),
                                    ]),
                                    Text("Tem certeza que deseja excluir o histórico?",size=15,weight=FontWeight.BOLD),
            ]
        )
        if os.path.exists(os.path.join(pasta_global,'historico_hipoe.txt')):page.open(dialogo)
        else: page.open(SnackBar(content=Text("Hostórico não encontrado ou excluído!"),bgcolor=Colors.RED))
        page.update()


    def registro_hipoe(_):
        data = dt.datetime.now().strftime("Dia %d/%m, às %H:%M:\n")
        taxa = taxa_hipoe.value.strip()
        observacao = obs.value.strip()
        if taxa or observacao:  # Apenas salva se houver dados
            registro = f"{data}Taxa: {taxa}, Observação: {observacao}\n \n"
            with open(arquivo_historico, "a", encoding="utf-8") as file:
                file.write(registro)
            hipoe_texto.value += registro
            taxa_hipoe.value = ""
            obs.value = ""
            page.update()

    def carregar_historico():
        if os.path.exists(arquivo_historico):
            with open(arquivo_historico, "r", encoding="utf-8") as file:
                hipoe_texto.value = file.read()
        else:
            hipoe_texto.value = " "
    #header da pagina
    page.add(ferramentas.header(titulo='Extremos de glicemia',icone=Icons.LOCAL_FIRE_DEPARTMENT,page=page))

    #campos de entrada
    taxa_hipoe = TextField(label="Taxa", keyboard_type=KeyboardType.NUMBER)
    obs = TextField(label="Observação")

    linehipoe1 = Column(controls=[taxa_hipoe, obs])

    #linha de botões 1
    hipoebutton1 = (
        Row(
            controls=[ElevatedButton(icon=Icons.SAVE, text="Salvar", on_click=registro_hipoe)]
        )
    )

    #campo de histórico
    hipoe_texto = TextField(label="Histórico de Extremos",value="",height=340,width=365,read_only=True,multiline=True,expand=True,border_color=Colors.with_opacity(0.0,Colors.BLACK))
    carregar_historico()

    #linha de botões 2
    hipoebutton2 = (Row(controls=[
        ElevatedButton("Excluir histórico",icon=Icons.DELETE, on_click=excluir_historico_hipoe),
    ]))
    
    page.add(ferramentas.container(page=page,controles=[
            linehipoe1,
            hipoebutton1,
            hipoe_texto,
            hipoebutton2
    ]))
    

    page.update()
