from Fifo import Fifo
from Lifo import Lifo
from RoundRobin import RoundRobin

class Tarefa:
    def __init__(self, nome, tempo):
        self.nome = nome
        self.tempo = tempo

def main():

    print("\nEscolha o algoritmo de escalonamento que deseja usar:")
    print("1 - FIFO (Primeiro a entrar, primeiro a sair)")
    print("2 - LIFO (Último a entrar, primeiro a sair)")
    print("3 - Round Robin (Fatia de tempo / Quantum = 3)")
    opcao = input("Opção: ")

    if opcao not in ['1', '2', '3']:
        print("Opção inválida! Encerrando o simulador.")
        return

    print("\n--- CADASTRO DE PROCESSOS ---")
    try:
        quantidade = int(input("Quantos processos você deseja inserir para o teste? "))
    except ValueError:
        print("Quantidade inválida. Encerrando.")
        return

    tarefas_iniciais = []
    
    for i in range(quantidade):
        print(f"\n[ Processo {i+1} ]")
        nome = input("Nome do processo : ")
        try:
            tempo = int(input(f"Tempo total de execução de {nome}: "))
        except ValueError:
            print("Tempo inválido. Definindo como 1 por padrão.")
            tempo = 1
            
        tarefas_iniciais.append(Tarefa(nome, tempo))

    if not tarefas_iniciais:
        print("Nenhum processo foi inserido. Encerrando.")
        return

    print("\n--- INICIANDO PROCESSAMENTO DA CPU ---\n")

    if opcao == '1':
        fifo = Fifo()
        for t in tarefas_iniciais:
            fifo.adicionar_processo(t)
        print("-" * 20)
        while fifo.fila:
            fifo.processando()
            fifo.finalizar_tarefa()

    elif opcao == '2':
        lifo = Lifo()
        for t in tarefas_iniciais:
            lifo.adicionar_processo(t)
        print("-" * 20)
        while lifo.pilha:
            lifo.processando()
            lifo.finalizar_tarefa()

    elif opcao == '3':
        rr = RoundRobin()
        for t in tarefas_iniciais:
            rr.adicionar_processo(t)
        print("-" * 20)
        while rr.escalonador:
            rr.executar_processo()

    print("\n--- TODOS OS PROCESSOS FORAM FINALIZADOS ---")

if __name__ == "__main__":
    main()