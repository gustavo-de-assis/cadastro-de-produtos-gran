from classes.AbstractCrud import AbstractCrud

class Categoria(AbstractCrud):
    arquivo = 'categorias.json'
    def __init__(self, nome):
        self.nome = nome
