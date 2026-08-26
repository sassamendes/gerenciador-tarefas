lista = []


def adicionar_tarefa():
    tarefa = input("Digite uma tarefa: ")
    lista.append(tarefa)
    print("Tarefa adicionada!")


def listar_tarefas():
    if not lista:
        print("Sua lista está vazia.")
    else:
        print("\n--- Suas tarefas ---")

        for indice, tarefa in enumerate(lista, start=1):
            print(f"{indice}. {tarefa}")


def remover_tarefa():
    if not lista:
        print("Sua lista está vazia.")
        return

    listar_tarefas()

    try:
        numero = int(input("Qual tarefa deseja remover? "))

        if 1 <= numero <= len(lista):
            tarefa_removida = lista.pop(numero - 1)
            print(f'Tarefa "{tarefa_removida}" removida!')
        else:
            print("Número de tarefa inválido.")

    except ValueError:
        print("Digite apenas números.")


def menu():
    while True:
        escolha = input(
            "\nDigite: add, listar, remover ou sair: "
        ).lower()

        if escolha in ["add", "adicionar"]:
            adicionar_tarefa()

        elif escolha in ["listar", "lista"]:
            listar_tarefas()

        elif escolha in ["remover", "remove"]:
            remover_tarefa()

        elif escolha in ["sair", "tchau"]:
            print("Até mais!")
            break

        else:
            print("Comando inválido.")


menu()