from estruturas import *
from utilitilitario.utilitario import *
from carregar_dados import carregar_dados
import pandas as pd


def adicionar_cidade():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_cidade = int(input("Codigo da Cidade: "))
    descricao = input("Nome da Cidade: ")
    uf = input("UF da Cidade: ")

    cidade = Cidade(cod_cidade, descricao, uf)
    df_cidades = cidade.adicionar_no_arquivo(df_cidades)

def adicionar_curso():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_curso = int(input("Codigo do Curso: "))
    descricao = input("Nome: ")

    curso = Curso(cod_curso, descricao)
    df_cursos = curso.adicionar_no_arquivo(df_cursos)

def adicionar_alunos():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_aluno = int(input("Codigo do Aluno: "))
    nome = input("Nome: ")
    cod_curso = int(input("Codigo do Curso: "))
    cod_cidade = int(input("Codigo da Cidade: "))

    aluno = Aluno(cod_aluno, nome, cod_curso, cod_cidade)
    try:    
        df_alunos = aluno.adicionar_no_arquivo(df_alunos)
    except:
        pass

def adicionar_autores():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_autor = int(input("Codigo do autor: "))
    nome = input("Nome: ")
    cod_cidade = int(input("Codigo da Cidade: "))

    autor = Autores(cod_autor, nome, cod_cidade)
    try:
        df_autores = autor.adicionar_no_arquivo(df_autores)
    except:
        pass
    
def adicionar_categoria():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_categoria = int(input("Codigo da Categoria: "))
    descricao = input("Nome: ")

    categoria = Categorias(cod_categoria, descricao)
    df_categorias = categoria.adicionar_no_arquivo(df_categorias)

def adicionar_livro():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_livro = int(input("Codigo do livro: "))
    titulo = input("Titulo: ")
    cod_autor = int(input("Codigo autor: "))
    cod_categoria = int(input("Codigo categoria: "))
    ano_publicacao = input("Ano Publicacao: ")
    disponibilidade = input("Disponibilidade: ")

    livro = Livros(cod_livro, titulo, cod_autor, cod_categoria, ano_publicacao, disponibilidade)
    try:
        df_livros = livro.adicionar_no_arquivo(df_livros)
    except:
        pass

def adicionar_emprestimo():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_livro = int(input("Codigo do livro: "))
    try:
        emprestimos = df_emprestimos[df_emprestimos['Cod_Livro'] == cod_livro]
        if emprestimos.empty or not any(emprestimos['Devolvido'] == 'N'):
            cod_emprestimo = int(input("Código do Empréstimo: "))
            cod_aluno = int(input("Código do aluno: "))
            data_emprestimo = input("Data Empréstimo (DD/MM/AAAA): ")

            emprestimo = Emprestimo(cod_emprestimo, cod_livro, cod_aluno, data_emprestimo)
            df_emprestimos = emprestimo.adicionar_no_arquivo(df_emprestimos)
            print("Empréstimo registrado com sucesso!")
            print(df_emprestimos)
        else:
            print("Livro está emprestado.")
    except Exception as e:
        print("Não foi possível realizar o cadastro.")
        print(f"Erro: {e}")

    
def menu_adicionar():
    op = -1
    while op != '0':
        print("\n--- Menu adicionar ---")
        print("1-Cidade")
        print("2-Curso")
        print("3-Aluno")
        print("4-Autor")
        print("5-Categoria")
        print("6-Livro")
        print("7-Emprestimo")
        print("0-Sair")
        op = input("Selecione uma opcao: ")

        if op == '1':
            adicionar_cidade()
        elif op == '2':
            adicionar_curso()
        elif op == '3':
            adicionar_alunos()
        elif op == '4':
            adicionar_autores()
        elif op == '5':
            adicionar_categoria()
        elif op == '6':
            adicionar_livro()
        elif op == '7':
            adicionar_emprestimo()
        elif op == '0':
            print("Saindo do Menu Adicionar...")
        else:
            print(f"'{op}' não é uma opçao valida")

if __name__ == "__main__":
    menu_adicionar()