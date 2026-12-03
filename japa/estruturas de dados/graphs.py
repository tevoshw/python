# estruturando um grafo que pesquisa por um nome de início Y

from collections import deque

grafo = dict() # variável global
grafo['Matheus'] = ['Makino', 'Ratão', 'João']
grafo['Makino'] = ['Thales', 'Kauã'] # lista de adjacência
grafo['João'] = ['Kauã']
grafo['Ratão'] = ['Tevo', 'Yago']
grafo['Thales'] = []
grafo['Kauã'] = []
grafo['Tevo'] = []
grafo['Yago'] = []

def inicio_nome(pessoa):
    return pessoa[0] == 'Y'

def pesquisa(nome):
    fila_de_pesquisa = deque() # cria uma fila, com otimização de tempo
    fila_de_pesquisa += grafo[nome] # adiciona todos os vizinhos de saída à fila de pesquisa
    verificadas = set()
    while fila_de_pesquisa: # enquanto a lista não estiver vazia
        pessoa = fila_de_pesquisa.popleft()
        if not pessoa in verificadas: # valida somente se ela ainda não tiver sido verificada
            if inicio_nome(pessoa):
                print(f'A pessoa {pessoa} tem um nome válido')
                return True
            else:
                fila_de_pesquisa += grafo[pessoa]
                verificadas.add(pessoa) # marca essa pessoa como verificada
    return False

print(pesquisa('Matheus'))