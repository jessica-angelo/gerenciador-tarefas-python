import json

arquivo = "tarefas.json"

def carregar_tarefas():
    try:
        with open(arquivo, "r") as f:
            return json.load(f)
    except:
        return []

def salvar_tarefas(tarefas):
    with open(arquivo, "w") as f:
        json.dump(tarefas, f)

def listar_tarefas(tarefas):
    print("\nTarefas:")
    for i, t in enumerate(tarefas):
        status = "✔️" if t["concluida"] else "❌"
        print(f"{i+1}. {t['titulo']} - {status}")

def adicionar_tarefa(tarefas):
    titulo = input("Título da tarefa: ")
    tarefas.append({"titulo": titulo, "concluida": False})
    salvar_tarefas(tarefas)

def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    i = int(input("Número da tarefa concluída: ")) - 1
    if 0 <= i < len(tarefas):
        tarefas[i]["concluida"] = True
        salvar_tarefas(tarefas)

tarefas = carregar_tarefas()

while True:
    print("\n1 - Listar tarefas\n2 - Adicionar tarefa\n3 - Concluir tarefa\n4 - Sair")
    opcao = input("Escolha: ")
    if opcao == "1":
        listar_tarefas(tarefas)
    elif opcao == "2":
        adicionar_tarefa(tarefas)
    elif opcao == "3":
        concluir_tarefa(tarefas)
    elif opcao == "4":
        break
    else:
        print("Opção inválida!")