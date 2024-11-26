# CRIAR LISTAS
estudantes = []
disciplinas = []
professores = []
turmas = []
matriculas = []


# MENU PRINCIPAL
def mostrar_menu():
    while True:
        try:
            print("\nBem-vindo ao Sistema de Gerenciamento Acadêmico da PUC")
            print("1. Estudante")
            print("2. Disciplina")
            print("3. Professor")
            print("4. Turma")
            print("5. Matrícula")
            print("6. Sair")
            opcao = input("Selecione uma opção para o cadastro: ").strip()

            if opcao == "1":
                menu_estudantes()
            elif opcao == "2":
                menu_disciplina()
            elif opcao == "3":
                menu_professor()
            elif opcao == "4":
                menu_turma()
            elif opcao == "5":
                menu_matricula()
            elif opcao == "6":
                print("Encerrando sistema...")
                break
            else:
                print("A opção selecionada é inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro: {e}")


# FUNÇÕES DE MENU ESPECÍFICO
def menu_estudantes():
    while True:
        print("\nMenu - Estudante")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar ao Menu Principal")
        opcao = input("Escolha a ação desejada: ").strip().lower()

        if opcao == "a":
            incluir_item(estudantes, "estudante")
        elif opcao == "b":
            listar_itens(estudantes, "Estudantes")
        elif opcao == "c":
            excluir_item(estudantes, "estudante")
        elif opcao == "d":
            alterar_item(estudantes, "estudante")
        elif opcao == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")


def menu_disciplina():
    while True:
        print("\nMenu - Disciplina")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar ao Menu Principal")
        opcao = input("Escolha a ação desejada: ").strip().lower()

        if opcao == "a":
            incluir_item(disciplinas, "disciplina")
        elif opcao == "b":
            listar_itens(disciplinas, "Disciplinas")
        elif opcao == "c":
            excluir_item(disciplinas, "disciplina")
        elif opcao == "d":
            alterar_item(disciplinas, "disciplina")
        elif opcao == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")


def menu_professor():
    while True:
        print("\nMenu - Professor")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar ao Menu Principal")
        opcao = input("Escolha a ação desejada: ").strip().lower()

        if opcao == "a":
            incluir_item(professores, "professor")
        elif opcao == "b":
            listar_itens(professores, "Professores")
        elif opcao == "c":
            excluir_item(professores, "professor")
        elif opcao == "d":
            alterar_item(professores, "professor")
        elif opcao == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")


def menu_turma():
    while True:
        print("\nMenu - Turma")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar ao Menu Principal")
        opcao = input("Escolha a ação desejada: ").strip().lower()

        if opcao == "a":
            incluir_item(turmas, "turma")
        elif opcao == "b":
            listar_itens(turmas, "Turmas")
        elif opcao == "c":
            excluir_item(turmas, "turma")
        elif opcao == "d":
            alterar_item(turmas, "turma")
        elif opcao == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")


def menu_matricula():
    while True:
        print("\nMenu - Matrícula")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar ao Menu Principal")
        opcao = input("Escolha a ação desejada: ").strip().lower()

        if opcao == "a":
            incluir_matricula()
        elif opcao == "b":
            listar_itens(matriculas, "Matrículas")
        elif opcao == "c":
            excluir_item(matriculas, "matrícula")
        elif opcao == "d":
            alterar_item(matriculas, "matrícula")
        elif opcao == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")


# FUNÇÕES AUXILIARES
def incluir_item(lista, nome):
    while True:
        item = input(f"Digite o nome do {nome}: ").strip()
        lista.append(item)
        print(f"{nome.capitalize()} '{item}' incluído com sucesso.")
        
        while True:  # Loop para validar a entrada
            continuar = input(f"Deseja incluir outro {nome}? (S/N): ").strip().upper()
            if continuar in ("S", "N"):
                break  # Sai do loop se a entrada for válida
            else:
                print("Opção inválida. Digite 'S' para sim ou 'N' para não.")

        if continuar == "N":
            break

def listar_itens(lista, nome_plural):
    if lista:
        print(f"\nLista de {nome_plural}:")
        for item in lista:
            print(f"- {item}")
    else:
        print(f"Não há {nome_plural.lower()} cadastrados.")


def excluir_item(lista, nome):
    if lista:
        listar_itens(lista, f"{nome}s")
        item = input(f"Digite o nome do {nome} a ser excluído: ").strip()
        if item in lista:
            lista.remove(item)
            print(f"{nome.capitalize()} '{item}' excluído com sucesso.")
        else:
            print(f"{nome.capitalize()} '{item}' não encontrado.")
    else:
        print(f"Não há {nome}s cadastrados para excluir.")


def alterar_item(lista, nome):
    if lista:
        listar_itens(lista, f"{nome}s")
        item_antigo = input(f"Digite o nome do {nome} a ser alterado: ").strip()
        if item_antigo in lista:
            item_novo = input(f"Digite o novo nome do {nome}: ").strip()
            lista[lista.index(item_antigo)] = item_novo
            print(f"{nome.capitalize()} '{item_antigo}' alterado para '{item_novo}'.")
        else:
            print(f"{nome.capitalize()} '{item_antigo}' não encontrado.")
    else:
        print(f"Não há {nome}s cadastrados para alterar.")


def incluir_matricula():
    while True:
        print("\nPara realizar a matrícula, escolha:")
        listar_itens(estudantes, "Estudantes")
        estudante = input("Digite o nome do estudante: ").strip()

        listar_itens(turmas, "Turmas")
        turma = input("Digite o nome da turma: ").strip()

        if estudante in estudantes and turma in turmas:
            matriculas.append({"Estudante": estudante, "Turma": turma})
            print(f"Matrícula realizada: {estudante} na turma {turma}.")
        else:
            print("Estudante ou turma não encontrados. Verifique os cadastros.")

        continuar = input("Deseja realizar outra matrícula? (S/N): ").strip().upper()
        if continuar == "N":
            break


# INICIALIZA O PROGRAMA
mostrar_menu()