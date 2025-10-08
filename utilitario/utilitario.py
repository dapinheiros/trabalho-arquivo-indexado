import pandas as pd
from utilitario.carregar_dados import *
from datetime import datetime
df_cidades, df_cursos, df_alunos, df_autores, df_categorias, df_livros, df_emprestimos = carregar_dados()

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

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

    def remover(self, valor):
        self.raiz = self._remover_recursivo(self.raiz, valor)

    def _remover_recursivo(self, no, valor):
        if no is None:
            return no
        if valor < no.valor:
            no.esquerda = self._remover_recursivo(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._remover_recursivo(no.direita, valor)
        else:
            if no.esquerda is None:
                return no.direita
            elif no.direita is None:
                return no.esquerda
            menor_no = self._minimo(no.direita)
            no.valor = menor_no.valor
            no.direita = self._remover_recursivo(no.direita, menor_no.valor)
        return no

    def _minimo(self, no):
        atual = no
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual

    def em_ordem(self):
        valores = []
        self._em_ordem_recursivo(self.raiz, valores)
        return valores

    def _em_ordem_recursivo(self, no, valores):
        if no is not None:
            self._em_ordem_recursivo(no.esquerda, valores)
            valores.append(no.valor)
            self._em_ordem_recursivo(no.direita, valores)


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

def livros_emprestados(df_livros):
    if 'Disponibilidade' not in df_livros.columns:
        print("A tabela de livros nao possui a coluna 'Disponibilidade'")
        return
    emprestados = df_livros[df_livros['Disponibilidade'].str.lower() == 'emprestado']
    if emprestados.empty:
        print("\nNenhum livro emprestado no momento")
    else:
        print("\n--- Livros emprestados ---")
        print(emprestados[['Cod_Livro', 'Titulo', 'Cod_Autor', 'Cod_Categoria']])

def emprestimos_atrasados(df_emprestimos, df_livros):
    hoje = datetime.now().date()
    atrasados = []
    for _, row in df_emprestimos.iterrows():
        if str(row['Devolvido']).upper() == 'N':
            data_dev = datetime.strptime(str(row['Data_Devolucao']), '%Y-%m-%d').date()
            if data_dev < hoje:
                cod_livro = int(row['Cod_Livro'])
                livro = df_livros[df_livros['Cod_Livro'] == cod_livro]
                titulo = livro.iloc[0]['Titulo'] if not livro.empty else 'Desconhecido'
                atrasados.append({
                    'Cod_Emprestimo': row['Cod_Emprestimo'],
                    'Cod_Livro': cod_livro,
                    'Titulo': titulo,
                    'Data_Devolucao': row['Data_Devolucao']
                })
    if not atrasados:
        print("\nNenhum livro com devolução atrasada.")
    else:
        print("\n--- Livros com devolução atrasada ---")
        i = 0
        for a in atrasados:
            print(f"{a['Cod_Livro']} - {a['Titulo']} (Devolução: {a['Data_Devolucao']})")
            i +=1
        print(f'Quantidade de livros atrasados: {i}')
            

def quantidade_emprestimos_por_periodo(df_emprestimos):
    from datetime import datetime
    data_inicial = input("Digite a data inicial (AAAA-MM-DD): ")
    data_final = input("Digite a data final (AAAA-MM-DD): ")
    try:
        di = datetime.strptime(data_inicial, '%Y-%m-%d').date()
        df_ = datetime.strptime(data_final, '%Y-%m-%d').date()
    except ValueError:
        print("Formato de data inválido. Use AAAA-MM-DD.")
        return
    contagem = 0
    for _, row in df_emprestimos.iterrows():
        data_emp = datetime.strptime(str(row['Data_Emprestimo']), '%Y-%m-%d').date()
        if di <= data_emp <= df_:
            contagem += 1
    print(f"\nQuantidade de emprestimos entre {data_inicial} e {data_final}: {contagem}")


