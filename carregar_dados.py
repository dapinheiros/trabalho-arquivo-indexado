import pandas as pd

def carregar_dados():
    try:
        df_alunos = pd.read_csv('alunos.txt', sep=';', index_col=0)
        df_cursos = pd.read_csv('cursos.txt', sep=';', index_col=0)
        df_cidades = pd.read_csv('cidades.txt', sep=';', index_col=0)
        df_autores = pd.read_csv('autores.txt', sep=';', index_col=0)
        df_livros = pd.read_csv('livros.txt', sep=';', index_col=0)
        df_categorias = pd.read_csv('categorias.txt', sep=';', index_col=0)
        df_emprestimos = pd.read_csv('emprestimos.txt', sep=';', index_col=0)
    except FileNotFoundError as e:
        print(f"Erro: Arquivo não encontrado - {e.filename}")
        raise
    except pd.errors.ParserError as e:
        print("Erro ao ler arquivo: formato inválido.")
        raise

    return df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos