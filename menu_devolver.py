from utilitilitario.utilitario import *
import pandas as pd
from carregar_dados import *

arvore = ArvoreBinariaBusca()


def menu_devolver():
    
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    print(df_emprestimos.loc[df_emprestimos['Devolvido'] == 'N'])
    cod_emprestimo = int(input('Informe o código do empréstimo que deseja devolver: '))

    if cod_emprestimo in df_emprestimos['Cod_Emprestimo'].values:
        print(df_emprestimos.loc[df_emprestimos['Cod_Emprestimo'] == cod_emprestimo])
        ver = input('Tem certeza que deseja marcar como devolvido (S/N): ')
        if ver.upper() == 'S':
            df_emprestimos.loc[df_emprestimos['Cod_Emprestimo'] == cod_emprestimo, 'Devolvido'] = 'S'
            data_devolucao = input("Data devolucao (DD/MM/AAAA): ")
            df_emprestimos.loc[df_emprestimos['Cod_Emprestimo'] == cod_emprestimo, 'Data_Devolucao'] = data_devolucao
            print('Empréstimo marcado como devolvido.')
        else:
            print('Operação cancelada.')
    else:
        print(f"O código '{cod_emprestimo}' não está cadastrado.")
        
    df_emprestimos.to_csv('emprestimos.txt', sep=';')

if __name__ == '__main__':
    menu_devolver()
