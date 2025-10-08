from utilitario.utilitario import *
import pandas as pd
from utilitario.carregar_dados import *
arvore = ArvoreBinariaBusca()

df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

indices = {
    'cidades': ArvoreBinariaBusca(),
    'cursos': ArvoreBinariaBusca(),
    'alunos': ArvoreBinariaBusca(),
    'autores': ArvoreBinariaBusca(),
    'categorias': ArvoreBinariaBusca(),
    'livros': ArvoreBinariaBusca(),
    'emprestimos': ArvoreBinariaBusca()
}



class Cidade:
    def __init__(self, cod_cidade: int, descricao: str, uf: str):
        self.cod_cidade = cod_cidade
        self.descricao = descricao
        self.uf = uf

    def adicionar_no_arquivo(self, df_cidades):
        if self.cod_cidade in df_cidades["Cod_Cidade"].values:
            print(f"Cidade com código {self.cod_cidade} já existe.")
            return df_cidades

        nova_linha = pd.DataFrame([{
            "Cod_Cidade": self.cod_cidade,
            "Nome_Cidade": self.descricao,
            "UF": self.uf
        }])

        df_cidades = pd.concat([df_cidades, nova_linha], ignore_index=True)
        df_cidades.to_csv("arquivos txt/cidades.txt", sep=";", index=True)
        print("Cidade adicionada com sucesso!")
        return df_cidades        

class Curso:
    def __init__(self, cod_curso: int, descricao: str):
        self.cod_curso = cod_curso
        self.descricao = descricao

    def adicionar_no_arquivo(self, df_cursos):
        if self.cod_curso in df_cursos["Cod_Curso"].values:
            print(f"Curso com código {self.cod_curso} já existe.")
            return df_cursos

        nova_linha = pd.DataFrame([{
            "Cod_Curso": self.cod_curso,
            "Nome_Curso": self.descricao
        }])

        df_cursos = pd.concat([df_cursos, nova_linha], ignore_index=True)
        df_cursos.to_csv("arquivos txt/cursos.txt", sep=";", index=True)
        print("Curso adicionado com sucesso!")
        return df_cursos

class Aluno:
    def __init__(self, cod_aluno: int, nome: str, cod_curso: int, cod_cidade: int):
        if verificar_cod_curso(cod_curso) is not None and verificar_cod_cidade(cod_cidade) is not None:
            self.cod_aluno = cod_aluno
            self.nome = nome
            self.cod_curso = verificar_cod_curso(cod_curso)
            self.cod_cidade = verificar_cod_cidade(cod_cidade)

    def adicionar_no_arquivo(self, df_alunos):
        if self.cod_aluno in df_alunos["Cod_Aluno"].values:
            print(f"Aluno com código {self.cod_aluno} já existe.")
            return df_alunos

        nova_linha = pd.DataFrame([{
            "Cod_Aluno": self.cod_aluno,
            "Nome_Aluno": self.nome,
            "Cod_Curso": self.cod_curso,
            "Cod_Cidade": self.cod_cidade
        }])

        df_alunos = pd.concat([df_alunos, nova_linha], ignore_index=True)
        df_alunos.to_csv("arquivos txt/alunos.txt", sep=";", index=True)
        print("Aluno adicionado com sucesso!")
        return df_alunos

class Autores:
    def __init__(self, cod_autor: int, nome: str, cod_cidade: int):
        if verificar_cod_cidade(cod_cidade) is not None:
            self.cod_cidade = verificar_cod_cidade(cod_cidade)
            self.cod_autor = cod_autor
            self.nome = nome
        else:
            print(f'Cidade nao existe {cod_cidade}')

    def adicionar_no_arquivo(self, df_autores):
        if self.cod_autor in df_autores["Cod_Autor"].values:
            print(f"Autor com código {self.cod_autor} já existe.")
            return df_autores

        nova_linha = pd.DataFrame([{
            "Cod_Autor": self.cod_autor,
            "Nome": self.nome,
            "Cod_Cidade": self.cod_cidade
        }])

        df_autores = pd.concat([df_autores, nova_linha], ignore_index=True)
        df_autores.to_csv("arquivos txt/autores.txt", sep=";", index=True)
        print("Autor adicionado com sucesso!")
        return df_autores

class Categorias:
    def __init__(self, cod_categoria: int, descricao: str):
        self.cod_categoria = cod_categoria
        self.descricao = descricao

    def adicionar_no_arquivo(self, df_categorias):
        if self.cod_categoria in df_categorias["Cod_Categoria"].values:
            print(f"Categoria com código {self.cod_categoria} já existe.")
            return df_categorias

        nova_linha = pd.DataFrame([{
            "Cod_Categoria": self.cod_categoria,
            "Descricao": self.descricao
        }])

        df_categorias = pd.concat([df_categorias, nova_linha], ignore_index=True)
        df_categorias.to_csv("arquivos txt/categorias.txt", sep=";", index=True)
        print("Categoria adicionada com sucesso!")
        return df_categorias


class Livros:
    def __init__(self, cod_livro: int, titulo: str, cod_autor: int, cod_categoria: int, ano_publicacao: str):
        if verificar_cod_categoria(cod_categoria) is not None and verificar_cod_autor(cod_autor) is not None:
            self.cod_livro = cod_livro
            self.titulo = titulo
            self.cod_autor = verificar_cod_autor(cod_autor)
            self.cod_categoria = verificar_cod_categoria(cod_categoria)
            self.ano_publicacao = ano_publicacao

    def adicionar_no_arquivo(self, df_livros):
        if self.cod_livro in df_livros["Cod_Livro"].values:
            print(f"Livro com código {self.cod_livro} já existe.")
            return df_livros

        nova_linha = pd.DataFrame([{
            "Cod_Livro": self.cod_livro,
            "Titulo": self.titulo,
            "Cod_Autor": self.cod_autor,
            "Cod_Categoria": self.cod_categoria,
            "Ano_Publicacao": self.ano_publicacao
        }])

        df_livros = pd.concat([df_livros, nova_linha], ignore_index=True)
        df_livros.to_csv("arquivos txt/livros.txt", sep=";", index=True)
        print("Livro adicionado com sucesso!")
        return df_livros

class Emprestimo:
    def __init__(self, cod_emprestimo: int, cod_livro: int, cod_aluno: int, data_emprestimo: str,data_devolucao: str, devolvido='N'):
        if verificar_cod_aluno(cod_aluno) is not None and verificar_cod_livro(cod_livro) is not None:
            if verificar_emprestimo_do_livro(cod_livro) is not None:
                self.cod_emprestimo = cod_emprestimo
                self.cod_livro = verificar_cod_livro(cod_livro)
                self.cod_aluno = verificar_cod_aluno(cod_aluno)
                self.data_emprestimo = data_emprestimo
                self.data_devolucao = data_devolucao
                self.devolvido = devolvido
    
    def adicionar_no_arquivo(self, df_emprestimos):
        if self.cod_emprestimo in df_emprestimos["Cod_Emprestimo"].values:
            print(f"Empréstimo com código {self.cod_emprestimo} já existe.")
            return df_emprestimos

        nova_linha = pd.DataFrame([{
            "Cod_Emprestimo": self.cod_emprestimo,
            "Cod_Livro": self.cod_livro,
            "Cod_Aluno": self.cod_aluno,
            "Data_Emprestimo": self.data_emprestimo,
            "Data_Devolucao": self.data_devolucao,
            "Devolvido": self.devolvido
        }])

        df_emprestimos = pd.concat([df_emprestimos, nova_linha], ignore_index=True)
        df_emprestimos.to_csv("emprestimos.txt", sep=";", index=True)
        print("Empréstimo adicionado com sucesso!")
        return df_emprestimos
