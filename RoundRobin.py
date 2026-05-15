
from collections import deque

# --- PASSO 1: Criando a Tarefa ---
class Tarefa:
    def __init__(self, nome, tempo):
        # Como guardamos os valores que chegam nos atributos da classe?
        self.nome = nome
        self.tempo = tempo

# --- PASSO 2: Preparando o Round Robin ---
class RoundRobin:
    def __init__(self):
        # Inicializamos a nossa fila (escalonador) e a nossa regra (quantum)
        self.escalonador = deque()
        self.quantum = 3
        self.primeiro_da_fila = None

    def adicionar_processo(self, tarefa):
        # Como adicionamos a 'tarefa' recebida no final do nosso escalonador?
        self.escalonador.append(tarefa)
        print(f"\n{tarefa.nome} adicionado no escalonador com tempo total de {tarefa.tempo}.")

    def executar_processo(self):
        
        if not self.escalonador:
            print("Escalonador vazio. CPU ociosa.")
            return
        
        self.primeiro_da_fila = self.escalonador[0]
        print(f"\n{self.primeiro_da_fila.nome} enviado para o processador.")

        if self.primeiro_da_fila.tempo > self.quantum:
            self.primeiro_da_fila.tempo = self.primeiro_da_fila.tempo - self.quantum

            self.escalonador.rotate(-1)
            print(f"{self.primeiro_da_fila.nome} não finalizado, processo precisa de: {self.primeiro_da_fila.tempo} de tempo.")

        else:
            
            # 1. Remova a tarefa do COMEÇO da fila definitivamente
            self.escalonador.popleft()
            
            print(f"{self.primeiro_da_fila.nome} finalizado.")

