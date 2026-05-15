from collections import deque

# criamos a classe do nosso Escalonador FIFO
class Lifo:
    def __init__(self):
        # Aqui inicializamos a nossa pilha vazia quando a classe for criada
        self.pilha = deque() 
        self.primeiro_da_pilha = None

    def adicionar_processo(self, processo):
        self.pilha.append(processo)

    def processando(self):
        if self.pilha: # Verifica se a pilha não está vazia
            self.primeiro_da_pilha = self.pilha[-1]
            print(f"Executando processo: {self.primeiro_da_pilha}")
        else:
            print("A pilha está vazia, CPU ociosa.")

    def finalizar_tarefa(self):
        self.pilha.pop()