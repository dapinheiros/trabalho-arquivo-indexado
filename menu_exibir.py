from utilitilitario.utilitario import *
import pandas as pd
from carregar_dados import *

arvore = ArvoreBinariaBusca()



def exibir_cidades():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    if df_cidades.empty:
        print('Nao existe Cidades cadastradas')
    else:
        print(df_cidades)

def exibir_cursos():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    if df_cursos.empty:
        print('Nao existe Cursos cadastrados')
    else:
        print(df_cursos)
    
def exibir_alunos():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    if df_alunos.empty:
        print('Nao existe Alunos cadastrados')
    else:
        df = pd.merge(df_alunos, df_cursos, on='Cod_Curso')
        df = pd.merge(df, df_cidades, on='Cod_Cidade')
        print(df)

def exibir_autores():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    if df_autores.empty:
        print('Nao existe Autores cadastrados')
    else:
        df = pd.merge(df_autores, df_cidades, on='Cod_Cidade')
        print(df)

def exibir_categorias():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    if df_categorias.empty:
        print('Nao existe Categorias cadastradas')
    else:
        print(df_categorias)

def exibir_livros():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    if df_livros.empty:
        print('Nao existe Livros cadastrados')
    else:
        df = pd.merge(df_livros, df_autores, on='Cod_Autor')
        df = pd.merge(df, df_categorias, on='Cod_Categoria')
        print(df)

def exibir_emprestimos():
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
    if df_emprestimos.empty:
        print('Nao existe emprestimos cadastrados')
    else:
        df = pd.merge(df_emprestimos, df_livros['Cod_Autor','Nome_Livro'], on='Cod_Autor')
        df = pd.merge(df, df_categorias['Cod_Categoria','Nome_Categoria'], on='Cod_Categoria')
        cidade_aluno = pd.merge(df_alunos['Nome_Aluno', 'Cod_Cidade'], df_cidades['Cod_Cidade', 'Nome_Cidade'], on='Cod_Cidade')
        df = pd.merge(df, cidade_aluno, on='Cod_Categoria')
        print(df)


def menu_exibir():
    op = -1
    while op != '0':
        print('\n --- Menu Exibir --- ')
        print('1- Cidades')
        print('2- Cursos')
        print('3- Alunos')
        print('4- Autores')
        print('5- Categorias')
        print('6- Livros')
        print('7- Emprestimos')
        op = input('Selecione uma opcao: ')
        
        if op == '1':
            exibir_cidades()
        elif op == '2':
            exibir_cursos()
        elif op == '3':
            exibir_alunos()
        elif op == '4':
            exibir_autores()
        elif op == '5':
            exibir_categorias()
        elif op == '6':
            exibir_livros()
        elif op == '7':
            exibir_emprestimos()
        elif op == '0':
            print('Saindo...')
        else:
            print(f"'{op}' entrada invalida")
        
if __name__ == '__main__':
    exibir_autores()