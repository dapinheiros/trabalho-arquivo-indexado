from utilitario.estruturas import *
from utilitario.utilitario import *
from utilitario.carregar_dados import carregar_dados
from datetime import datetime, timedelta
import pandas as pd


def adicionar_cidade():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_cidade = int(input("Codigo da Cidade: "))
    if cod_cidade not in df_cidades['Cod_Cidade'].values:
        descricao = input("Nome da Cidade: ")
        uf = input("UF da Cidade: ")

        cidade = Cidade(cod_cidade, descricao, uf)
        df_cidades = cidade.adicionar_no_arquivo(df_cidades)
        indices['cidades'].inserir(cod_cidade)
    else:
        print('Cod Cadastrado')

def adicionar_curso():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_curso = int(input("Codigo do Curso: "))
    if cod_curso not in df_cursos['Cod_Curso'].values:
        descricao = input("Nome: ")

        curso = Curso(cod_curso, descricao)
        df_cursos = curso.adicionar_no_arquivo(df_cursos)
        indices['curso'].inserir(cod_curso)
    else:
        print('Cod Cadastrado')
    
def adicionar_alunos():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_aluno = int(input("Codigo do Aluno: "))
    if cod_aluno not in df_alunos['Cod_Aluno'].values:
        nome = input("Nome: ")
        cod_curso = int(input("Codigo do Curso: "))
        cod_cidade = int(input("Codigo da Cidade: "))

        aluno = Aluno(cod_aluno, nome, cod_curso, cod_cidade)
        try:    
            df_alunos = aluno.adicionar_no_arquivo(df_alunos)
            indices['alunos'].inserir(cod_aluno)
        except:
            pass
    else:
        print('Cod Cadastrado')

def adicionar_autores():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_autor = int(input("Codigo do autor: "))
    if cod_autor not in df_autores['Cod_Autor'].values:
        nome = input("Nome: ")
        cod_cidade = int(input("Codigo da Cidade: "))

        autor = Autores(cod_autor, nome, cod_cidade)
        try:
            df_autores = autor.adicionar_no_arquivo(df_autores)
            indices['autores'].inserir(cod_autor)
        except:
            pass
    else:
        print('Cod Cadastrado')
    
def adicionar_categoria():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_categoria = int(input("Codigo da Categoria: "))
    if cod_categoria not in df_categorias['Cod_Categorias'].values:
        descricao = input("Nome: ")

        categoria = Categorias(cod_categoria, descricao)
        df_categorias = categoria.adicionar_no_arquivo(df_categorias)
        indices['categorias'].inserir(cod_categoria)
    else:
        print('Cod Cadastrado')
    
def adicionar_livro():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    cod_livro = int(input("Codigo do livro: "))
    if cod_livro not in df_livros['Cod_Livro'].values:
        titulo = input("Titulo: ")
        cod_autor = int(input("Codigo autor: "))
        cod_categoria = int(input("Codigo categoria: "))
        ano_publicacao = input("Ano Publicacao: ")
        disponibilidade = input("Disponibilidade: ")

        livro = Livros(cod_livro, titulo, cod_autor, cod_categoria, ano_publicacao, disponibilidade)
        try:
            df_livros = livro.adicionar_no_arquivo(df_livros)
            indices['livros'].inserir(cod_livro)
        except:
            pass
    else:
        print('Cod Cadastrado')

def adicionar_emprestimo():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_livro = int(input("Codigo do livro: "))
    try:
        emprestimos = df_emprestimos[df_emprestimos['Cod_Livro'] == cod_livro]
        if emprestimos.empty or not any(emprestimos['Devolvido'] == 'N'):
            cod_emprestimo = int(input("Código do Empréstimo: "))
            if cod_emprestimo not in df_emprestimos.values:
                cod_aluno = int(input("Código do aluno: "))
                data_emprestimo = datetime.now()
                data_devolucao = data_emprestimo + timedelta(days=7)
                data_emprestimo_str = data_emprestimo.strftime("%d/%m/%Y")
                data_devolucao_str = data_devolucao.strftime("%d/%m/%Y")
                emprestimo = Emprestimo(cod_emprestimo, cod_livro, cod_aluno, data_emprestimo_str, data_devolucao_str)
                df_emprestimos = emprestimo.adicionar_no_arquivo(df_emprestimos)
                indices['emprestimos'].inserir(cod_emprestimo)
                print("Emprestimo registrado com sucesso")
                print(df_emprestimos)
            else:
                print('Cod Cadastrado')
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