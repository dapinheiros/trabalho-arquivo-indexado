import pandas as pd
from carregar_dados import *
df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()
# Classe que representa um nó da árvore
class No:
    def __init__(self, valor):
        self.valor = valor  # normalmente o ID do aluno
        self.esquerda = None
        self.direita = None

# Classe da árvore binária de busca
class ArvoreBinariaBusca:
    def __init__(self):
        self.raiz = None

    def inserir(self, valor):
        self.raiz = self._inserir_recursivo(self.raiz, valor)

    def _inserir_recursivo(self, no, valor):
        if no is None:
            return No(valor)
        if valor < no.valor:
            no.esquerda = self._inserir_recursivo(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._inserir_recursivo(no.direita, valor)
        return no

    def buscar(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, no, valor):
        if no is None:
            return False
        if valor == no.valor:
            return True
        elif valor < no.valor:
            return self._buscar_recursivo(no.esquerda, valor)
        else:
            return self._buscar_recursivo(no.direita, valor)

# Função para buscar dados completos no arquivo
def buscar_dados(valor, arquivo):
    df = pd.read_csv(arquivo, sep=';')
    resultado = df[df.iloc[:, 0] == valor]
    if not resultado.empty:
        return resultado.values.tolist()[0]
    else:
        return None

# Função para inserir novo aluno na árvore e no arquivo
def inserir_novo(arvore, aluno, arquivo):
    id_aluno = aluno[0]
    if not arvore.buscar(id_aluno):
        arvore.inserir(id_aluno)
        df_novo = pd.DataFrame([aluno])
        df_novo.to_csv(arquivo, sep=';', index=False, header=False, mode='a')
        print("Aluno inserido com sucesso!")
    else:
        print("ID já existe na árvore. Inserção ignorada.")


def verificar_cod_curso(cod_curso, df_cursos=df_cursos):
    if cod_curso in df_cursos.iloc[:, 0].values:
        return cod_curso
    else:
        print(f"Curso não existe: ({cod_curso})")
        return None

def verificar_cod_cidade(cod_cidade, df_cidades=df_cidades):
    if cod_cidade in df_cidades["Cod_Cidade"].values:
        return cod_cidade
    else:
        print(f"Cidade não existe: ({cod_cidade})")
        return None

def verificar_cod_autor(cod_autor, df_autores=df_autores):
    if cod_autor in df_autores.iloc[:, 0].values:
        return cod_autor
    else:
        print(f"Autor não existe: ({cod_autor})")
        return None

def verificar_cod_categoria(cod_categoria, df_categorias=df_categorias):
    if cod_categoria in df_categorias.iloc[:, 0].values:
        return cod_categoria
    else:
        print(f"Categoria não existe: ({cod_categoria})")
        return None

def verificar_cod_livro(cod_livro, df_livros=df_livros):
    if cod_livro in df_livros.iloc[:, 0].values:
        return cod_livro
    else:
        print(f"Livro não existe: ({cod_livro})")
        return None

def verificar_cod_aluno(cod_aluno, df_alunos=df_alunos):
    if cod_aluno in df_alunos.iloc[:, 0].values:
        return cod_aluno
    else:
        print(f"Aluno não existe: ({cod_aluno})")
        return None

def excluir_linha(df, cod, coluna_do_codigo):
    return df[df[coluna_do_codigo] != cod]

def verificar_aluguel(cod):
    emprestados = df_emprestimos.loc[df_emprestimos['Devolvido'] == 'N']
    if cod in emprestados['Cod_Livro']:
        print('Livro emprestado!')
        return None
    else:
        return True

def verificar_emprestimo_do_livro(cod_livro):
    livros_emprestados = df_emprestimos.loc[df_emprestimos['Devolvido'] == 'N']['Cod_Livro']
    if cod_livro in livros_emprestados:
        print(f'Livro {cod_livro} - {df_livros.loc[df_livros['Cod_Livro'] == cod_livro]['Titulo']} emprestado!')
        return None
    else:
        return True

# def atualizar_dados(df_nome):
#     if df_nome == 'df_cidades':
#         df_cidades.to_csv('cidades.txt', sep=';')
#     elif df_nome == 'df_cursos':
#         df_cursos.to_csv('cursos.txt', sep=';')
#     elif df_nome == 'df_alunos':
#         df_alunos.to_csv('alunos.txt', sep=';')
#     elif df_nome == 'df_autores':
#         df_autores.to_csv('autores.txt', sep=';')
#     elif df_nome == 'df_categorias':
#         df_categorias.to_csv('categorias.txt', sep=';')
#     elif df_nome == 'df_livros':
#         df_livros.to_csv('livros.txt', sep=';')
#     elif df_nome == 'df_emprestimos':
        
#     elif df_nome == 'df_alugueis':
#         df_alugueis.to_csv('alugueis.txt', sep=';')
#     else:
#         print('⚠️ Nome de DataFrame não reconhecido.')


# ======================================================================================
