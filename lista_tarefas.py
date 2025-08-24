listas_de_tarefas = []
id_tarefa = 1

MENU = '''
======== My List ========

1. Ver tarefas
2. Adicionar tarefa
3. Marcar como concluída
4. Excluir tarefa
5. Sair

========================='''

URGENCIAS = {
    1: "Baixa",
    2: "Média",
    3: "Alta"
}


def print_menu():
    print(MENU)


def receber_input():
    return int(input("Escolha uma opção: "))


def ver_tarefas(lista):
    if not lista:
        print("Nenhuma tarefa cadastrada.")
        return

    print(f"{'ID':<5} | {'Descrição':<25} | {'Status':<12} | {'Urgência':<10}")
    print("-" * 60)
    for tarefa in lista:
        print(f"{tarefa['ID']:<5} | {tarefa['Descrição']:<25} | {tarefa['Status']:<12} | {tarefa['Urgencia']:<10}")
    print()


def adicionar_tarefa(lista, id_tarefa):
    descricao = input("Digite a descrição da tarefa: ")

    try:
        urgencia_opcao = int(input('''
Escolha a urgência da tarefa: 
1. Baixa
2. Média
3. Alta
Opção: '''))

        if urgencia_opcao not in URGENCIAS:
            print("Opção de urgência inválida!")
            return

        tarefa = {
            "ID": id_tarefa,
            "Descrição": descricao,
            "Status": "Pendente",
            "Urgencia": URGENCIAS[urgencia_opcao]
        }

        lista.append(tarefa)
        print("Tarefa adicionada com sucesso!\n")

    except ValueError:
        print("Entrada inválida para urgência.\n")


def marcar_concluida(lista):
    try:
        id_concluir = int(input("Digite o ID da tarefa a ser marcada como concluída: "))

        for tarefa in lista:
            if tarefa["ID"] == id_concluir:
                if tarefa["Status"] == "Concluída":
                    print("Tarefa já está concluída.\n")
                    return
                tarefa["Status"] = "Concluída"
                print("Tarefa marcada como concluída.\n")
                return

        print("Tarefa não encontrada.\n")

    except ValueError:
        print(" Entrada inválida.\n")


def excluir_tarefa(lista):
    try:
        id_excluir = int(input("Digite o ID da tarefa a ser excluída: "))

        for tarefa in lista:
            if tarefa["ID"] == id_excluir:
                lista.remove(tarefa)
                print("Tarefa excluída com sucesso.\n")
                return

        print("Tarefa não encontrada.\n")

    except ValueError:
        print("Entrada inválida.\n")


def processar_entrada(opcao):
    global id_tarefa

    if opcao == 1:
        ver_tarefas(listas_de_tarefas)

    elif opcao == 2:
        adicionar_tarefa(listas_de_tarefas, id_tarefa)
        id_tarefa += 1

    elif opcao == 3:
        marcar_concluida(listas_de_tarefas)

    elif opcao == 4:
        excluir_tarefa(listas_de_tarefas)

    elif opcao == 5:
        print("Saindo...")
        exit()

    else:
        print("Opção inválida! Tente novamente.\n")


def main():
    while True:
        print_menu()
        try:
            opcao = receber_input()
            processar_entrada(opcao)
        except ValueError:
            print("Entrada inválida. Digite um número de 1 a 5.\n")


if __name__ == "__main__":
    main()
