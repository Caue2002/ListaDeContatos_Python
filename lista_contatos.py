lista_contatos = []
id_global = 5537123


def cadastrar_contato(id_contato):
    print("----------------------------------------------------")
    print("                Menu cadastrar contato              ")
    print("----------------------------------------------------")
    print(f"Id do contato: {id_contato}")

    nome = input("Informe o nome: ")
    atividade = input("Informe a atividade: ")
    telefone = input("Informe o telefone: ")

    contato = {
        "id": id_contato,
        "nome": nome,
        "atividade": atividade,
        "telefone": telefone
    }

    lista_contatos.append(contato)
    print("Contato cadastrado com sucesso!\n")


def consultar_contatos():
    print("----------------------------------------------------")
    print("               Menu consultar contato               ")
    print("----------------------------------------------------")
    print("1 - Consultar todos os contatos")
    print("2 - Consultar contato por ID")
    print("3 - Consultar contato por atividade")
    print("4 - Voltar")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção inválida.\n")
        return

    if opcao == 1:
        if not lista_contatos:
            print("Nenhum contato cadastrado.\n")
            return
        for item in lista_contatos:
            exibir_contato(item)

    elif opcao == 2:
        id_consulta = int(input("Informe o ID do contato: "))
        for item in lista_contatos:
            if item["id"] == id_consulta:
                exibir_contato(item)
                return
        print("Contato não encontrado.\n")

    elif opcao == 3:
        atividade = input("Informe a atividade: ")
        encontrados = False
        for item in lista_contatos:
            if item["atividade"].lower() == atividade.lower():
                exibir_contato(item)
                encontrados = True
        if not encontrados:
            print("Nenhum contato encontrado.\n")

    elif opcao == 4:
        return

    else:
        print("Opção inválida.\n")


def remover_contato():
    print("----------------------------------------------------")
    print("                Menu remover contato                ")
    print("----------------------------------------------------")

    if not lista_contatos:
        print("Nenhum contato cadastrado.\n")
        return

    try:
        id_contato = int(input("Informe o ID do contato a ser removido: "))
    except ValueError:
        print("ID inválido.\n")
        return

    for item in lista_contatos:
        if item["id"] == id_contato:
            lista_contatos.remove(item)
            print("Contato removido com sucesso!\n")
            return

    print("Contato não encontrado.\n")


def exibir_contato(contato):
    print("----------------------------------------------------")
    print(f"ID: {contato['id']}")
    print(f"Nome: {contato['nome']}")
    print(f"Atividade: {contato['atividade']}")
    print(f"Telefone: {contato['telefone']}")


def main():
    global id_global
    opcao = 0

    print("----------------------------------------------------")
    print("Bem-vindo à lista de contatos de Cauê Ribeiro Ferreira")

    while opcao != 4:
        print("----------------------------------------------------")
        print("                  Menu principal                    ")
        print("----------------------------------------------------")
        print("1 - Cadastrar contato")
        print("2 - Consultar contato(s)")
        print("3 - Remover contato")
        print("4 - Sair")

        try:
            opcao = int(input("Escolha a opção desejada: "))
        except ValueError:
            print("Opção inválida.\n")
            continue

        if opcao == 1:
            cadastrar_contato(id_global)
            id_global += 1
        elif opcao == 2:
            consultar_contatos()
        elif opcao == 3:
            remover_contato()
        elif opcao == 4:
            print("Encerrando o programa...")
        else:
            print("Opção inválida.\n")


if __name__ == "__main__":
    main()
