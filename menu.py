from estruturas import *
from utilitilitario.utilitario import *
from menu_excluir import menu_excluir
from menu_adicionar import menu_adicionar
from menu_exibir import menu_exibir
from menu_devolver import menu_devolver
import pandas as pd

def menu():
    op = -1
    while op != 0:
        print('\n --- Menu ---')
        print('1- Adiconar')
        print('2- Excluir')
        print('3- Exibir')
        print('4- Devolver')
        op = int(input("Selecione um opcao: "))
        if op == 1:
            menu_adicionar()
        elif op == 2:
            menu_excluir()
        elif op == 3:
            menu_exibir()
        elif op == 4:
            menu_devolver()






if __name__ == "__main__":
    menu()