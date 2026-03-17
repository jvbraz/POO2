from livro import Livro

class Biblioteca:
    def __init__(self):
        self.__livros = []

    def incluirLivro(self, livro: Livro):
        if livro not in self.livros and isinstance(livro, Livro):
            self.__livros.append(livro)
        else:
            print("Falha ao inserir livro na biblioteca.")

    def excluirLivro(self, livro: Livro):
        if livro in self.livros:
            self.__livros.remove(livro)
        else:
            print("Falha ao excluir o livro da biblioteca.")

    @property
    def livros(self):
        return self.__livros
