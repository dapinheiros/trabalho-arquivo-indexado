from utilitario.carregar_dados import carregar_dados
from utilitario.utilitario import *
import pandas as pd





def excluir_cidade():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_cidade = int(input("Codigo da cidade: "))

    nome_cidade = df_cidades.loc[df_cidades["Cod_Cidade"] == cod_cidade, "Descricao"]
    
    df = excluir_linha(df_cidades, cod_cidade, "Cod_Cidade")
    df.to_csv("arquivos txt/cidades.txt", sep=";")
    print(f'Cidade {nome_cidade} foi excluida!')

def excluir_curso():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_curso = int(input("Codigo do curso: "))

    df = excluir_linha(df_cursos, cod_curso, "Cod_Curso")
    df.to_csv("arquivos txt/cursos.txt", sep=";")
    
def excluir_aluno():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_aluno = int(input("Codigo do aluno: "))

    df = excluir_linha(df_alunos, cod_aluno, "Cod_Aluno")
    df.to_csv("arquivos txt/alunos.txt", sep=";")

def excluir_autor():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_autor = int(input("Codigo do autor: "))

    df = excluir_linha(df_autores, cod_autor, "Cod_Autor")
    df.to_csv("arquivos txt/autores.txt", sep=";")

def excluir_categoria():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_categoria = int(input("Codigo da categoria: "))

    df = excluir_linha(df_categorias, cod_categoria, "Cod_Categoria")
    df.to_csv("arquivos txt/categorias.txt", sep=";")

def excluir_livro():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_livro = int(input("Codigo da livro: "))

    df = excluir_linha(df_livros, cod_livro, "Cod_Livro")
    df.to_csv("arquivos txt/livros.txt", sep=";")

def excluir_emprestimo():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    cod_emprestimo = int(input("Codigo da emprestimo: "))

    df = excluir_linha(df_emprestimos, cod_emprestimo, "Cod_Emprestimo")
    df.to_csv("arquivos txt/emprestimos.txt", sep=";")

def menu_excluir():
    op = -1
    while op != '0':    
        print("\n--- Menu excluir ---")
        print("1 - Cidade")
        print("2 - Curso")
        print("3 - Aluno")
        print("4 - Autor")
        print("5 - Categoria")
        print("6 - Livro")
        print("7 - Emprestimo")
        print("0 - Sair")
        op = input("Selecione uma opcao: ")

        if op == '1':
            excluir_cidade()
        elif op == '2':
            excluir_curso()
        elif op == '3':
            excluir_aluno()
        elif op == '4':
            excluir_autor()
        elif op == '5':
            excluir_categoria()
        elif op == '6':
            excluir_livro()
        elif op == '7':
            excluir_emprestimo()
        elif op == '0':
            print('Saindo...')
        else:
            print(f"'{op}' não é uma opção valida")
            
if __name__ == "__main__":
    menu_excluir()