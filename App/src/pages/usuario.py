import json as js
from pages import ferramentas

class Usuario:
    def __init__(self,
                 nome: str | None = None,
                 email: str | None = None,
                 nascimento: str | None = None,
                 telefone: str | None = None,
                 meta: int | None = None,
                 fsi: int | None = None,
                 ric: int | None = None,
                 ):
        self.meta = meta
        self.fsi = fsi
        self.ric = ric
        self.nome = nome
        self.email = email
        self.nascimento = nascimento
        self.telefone = telefone
        
    def CarregarUsuario(self):
        if ferramentas.arquivo_existe('usuario.json'):

            usr=js.loads(ferramentas.ler_arquivo('usuario.json'))

            #Definir objeto
            self.nome = usr['nome']
            self.email = usr['email']
            self.nascimento = usr['nascimento']
            self.telefone = usr['telefone']

usuario = Usuario()