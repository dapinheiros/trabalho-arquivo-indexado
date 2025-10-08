import pandas as pd

def carregar_dados():
    try:
        df_alunos = pd.read_csv('arquivos txt/alunos.txt', sep=';', index_col=0)
        df_cursos = pd.read_csv('arquivos txt/cursos.txt', sep=';', index_col=0)
        df_cidades = pd.read_csv('arquivos txt/cidades.txt', sep=';', index_col=0)
        df_autores = pd.read_csv('arquivos txt/autores.txt', sep=';', index_col=0)
        df_livros = pd.read_csv('arquivos txt/livros.txt', sep=';', index_col=0)
        df_categorias = pd.read_csv('arquivos txt/categorias.txt', sep=';', index_col=0)
        df_emprestimos = pd.read_csv('arquivos txt/emprestimos.txt', sep=';', index_col=0)
    except FileNotFoundError as e:
        print(f"Erro: Arquivo não encontrado - {e.filename}")
        raise
    except pd.errors.ParserError as e:
        print("Erro ao ler arquivo: formato inválido.")
        raise

    return df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos