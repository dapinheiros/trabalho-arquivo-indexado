from utilitario.utilitario import *
import pandas as pd
from utilitario.carregar_dados import carregar_dados
import datetime

arvore = ArvoreBinariaBusca()


def menu_devolver():
    
    df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

    print(df_emprestimos.loc[df_emprestimos['Devolvido'] == 'N'])
    cod_emprestimo = int(input('Informe o código do empréstimo que deseja devolver: '))

    if cod_emprestimo in df_emprestimos['Cod_Emprestimo'].values:
        data_livro_emprestadp = df_emprestimos.loc[df_emprestimos['Cod_Emprestimo'] == cod_emprestimo, 'Data_Devolucao'][0]
        verificacao_devolvido = df_emprestimos.loc[df_emprestimos['Cod_Emprestimo'] == cod_emprestimo, 'Devolvido'][0]
        hoje = datetime.datetime.now().strftime('%d/%m/%Y')
        print(hoje)
        print(data_livro_emprestadp)
        print(df_emprestimos.loc[df_emprestimos['Cod_Emprestimo'] == cod_emprestimo])
        if verificacao_devolvido.upper == 'N':
            if data_livro_emprestadp == hoje:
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
                print('Limite de data ultrapassado')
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
            print(f'Emprestimo ja foi devolvido')
    else:
        print(f"O código '{cod_emprestimo}' não está cadastrado.")
        
    df_emprestimos.to_csv('emprestimos.txt', sep=';')

if __name__ == '__main__':
    menu_devolver()
