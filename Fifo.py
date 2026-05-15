from collections import deque

class Tarefa:
    def __init__(self, nome):
        self.nome = nome

# criamos a classe do nosso Escalonador FIFO
class Fifo:
    def __init__(self):
        # Aqui inicializamos a nossa fila vazia quando a classe for criada
        self.fila = deque() 
        self.primeiro_da_fila = None

    def adicionar_processo(self, processo):
        self.fila.append(processo)

    def processando(self):
        if self.fila: # Verifica se a fila não está vazia
            self.primeiro_da_fila = self.fila[0]
            print(f"Executando processo: {self.primeiro_da_fila}")
        else:
            print("A fila está vazia, CPU ociosa.")

    def finalizar_tarefa(self):
        self.fila.popleft()

    


