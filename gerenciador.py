tarefas = []

def adicionar_tarefa(tarefa):
    tarefas.append({"nome": tarefa, "concluida": False})
    print(f"Tarefa '{tarefa}' adicionada!")

def listar_tarefas():
    for i, tarefa in enumerate(tarefas):
        status = "✓" if tarefa["concluida"] else " "
        print(f"[{status}] {i + 1} - {tarefa['nome']}")

def concluir_tarefa(indice):
    if 0 <= indice < len(tarefas):
        tarefas[indice]["concluida"] = True

        print("Tarefa concluída!")

# Exemplo de uso:
adicionar_tarefa("Estudar Python")
concluir_tarefa(0)
listar_tarefas()