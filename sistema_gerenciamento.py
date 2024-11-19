# CRIAR AS LISTAS
estudantes = []
disciplinas = []
professores = []
turmas = []
matriculas = []

# CRIAR MENU
def mostrar_menu():
    while True:  # LOOP DO MENU
        try:
            print("Bem vindo ao Sistema de Gerenciamento Acadêmico da PUC") #IMPRIME MENSAGEM MENU E OPÇÕES
            print("\nMenu:")
            print("1. Estudante")
            print("2. Disciplina")
            print("3. Professor")
            print("4. Turma")
            print("5. Matrícular")
            print("6. Sair")
            opcao = input("Selecione uma opção para o cadastro: ") #CRIA VARIAVEL ATRAVÉS DO INSERIDO

            if opcao == "1": #condicionais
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
                print("Encerrando sistema")
                break
            else:
                print("A opção selecionada é inválida. Tente novamente.")

def menu_estudantes():
    while True:
        print("Sistema de Gerenciamento Acadêmico da PUC")
        print("\nVocê selecionou a opção: Estudante.")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar para o Menu Principal")

        opcao2 = input("Escolha a ação desejada: ")

        if opcao2 == "a":
            incluir_estudante()
        elif opcao2 == "b":
            listar_estudantes()
        elif opcao2 == "c":
            incluir_estudante()
        elif opcao2 == "d":
            incluir_estudante()
        elif opcao2 == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")

def menu_disciplina():
    while True:
        print("Sistema de Gerenciamento Acadêmico da PUC")
        print("\nVocê selecionou: Disciplina.")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar para o Menu Principal")

        opcao3 = input("Escolha a ação desejada: ")

        if opcao3 == "a":
            incluir_estudante()
        elif opcao3 == "b":
            listar_estudantes()
        elif opcao3 == "c":
            incluir_estudante()
        elif opcao3 == "d":
            incluir_estudante()
        elif opcao3 == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")

def menu_professor():
    while True:
        print("Sistema de Gerenciamento Acadêmico da PUC")
        print("\nVocê selecionou: Professor.")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar para o Menu Principal")

        opcao4 = input("Escolha a ação desejada: ")

        if opcao4 == "a":
            incluir_estudante()
        elif opcao4 == "b":
            listar_estudantes()
        elif opcao4 == "c":
            excluir_estudante()
        elif opcao4 == "d":
            alterar_estudante()
        elif opcao4 == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")

def menu_turma():
    while True:
        print("Sistema de Gerenciamento Acadêmico da PUC")
        print("\nVocê selecionou: Turma.")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar para o Menu Principal")

        opcao5 = input("Escolha a ação desejada: ")

        if opcao5 == "a":
            incluir_turmas()
        elif opcao5 == "b":
            listar_turmas()
        elif opcao5 == "c":
            excluir_turmas()
        elif opcao5 == "d":
            alterar_turmas()
        elif opcao5 == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")

def menu_matricula():
    while True:
        print("Sistema de Gerenciamento Acadêmico da PUC")
        print("\nVocê selecionou: Matrícula.")
        print("a. Incluir")
        print("b. Listar")
        print("c. Excluir")
        print("d. Alterar")
        print("e. Retornar para o Menu Principal")

        opcao7 = input("Escolha a ação desejada: ")

        if opcao7 == "a":
            incluir_matricula()
        elif opcao7 == "b":
            listar_matriculas()
        elif opcao7 == "c":
            excluir_matricula()
        elif opcao7 == "d":
            alterar_matricula()
        elif opcao7 == "e":
            break
        else:
            print("Opção inválida. Tente novamente.")

#PARA CADA UMA DAS OPÇÕES IMPRIME AS FUNCIONALIDADES

def incluir_estudante():
    while True:
        nome = input("Digite o nome do estudante: ")
        estudantes.append(nome)
        print(f"Estudante '{nome}' incluído com sucesso.")

        continuar = input("Deseja incluir outro estudante? (S/N): ")
        while continuar.upper() not in ("S", "N"):
            print("Opção inválida. Digite 'S' ou 'N'.")
            continuar = input("Deseja incluir outro estudante? (S/N): ")

        if continuar.upper() == "N":
            break

def listar_estudantes():
    if estudantes:
        print("\nLista de Estudantes:")
        for estudante in estudantes:
            print(f"- {estudante}")
    else:
        print("Não há estudantes cadastrados.")

def excluir_estudante():
    print("Opção indisponivel no momento")
def alterar_estudante():
    print("Opção indisponivel no momento")


def incluir_disciplina():
    while True:
        nome = input("Digite o nome do estudante: ")
        estudantes.append(nome)
        print(f"Estudante '{nome}' incluído com sucesso.")

        continuar = input("Deseja incluir outro estudante? (S/N): ")
        while continuar.upper() not in ("S", "N"):
            print("Opção inválida. Digite 'S' ou 'N'.")
            continuar = input("Deseja incluir outro estudante? (S/N): ")

        if continuar.upper() == "N":
            break

def listar_disciplina():
    if diciplina:
        print("\nLista de Disciplinas:")
        for Disciplina in disciplina:
            print(f"- {disciplina}")
    else:
        print("Não há disciplinas cadastradas.")

def excluir_disciplina():
    print("Opção indisponivel no momento")
def alterar_disciplina():
    print("Opção indisponivel no momento")

def incluir_professor():
    while True:
        nome = input("Digite o nome do professor: ")
        professores.append(nome)
        print(f"Professor '{nome}' incluído com sucesso.")

        continuar = input("Deseja incluir outro professor? (S/N): ")
        while continuar.upper() not in ("S", "N"):
            print("Opção inválida. Digite 'S' ou 'N'.")
            continuar = input("Deseja incluir outro professor? (S/N): ")

        if continuar.upper() == "N":
            break

def listar_professor():
    if professores:
        print("\nLista de Professorews:")
        for professores in professores:
            print(f"- {professores}")
    else:
        print("Não há professores cadastrados.")

def excluir_professor():
    print("Opção indisponivel no momento")
def alterar_professor():
    print("Opção indisponivel no momento")


def incluir_turmas():
    while True:
        nome = input("Digite o nome do estudante: ")
        estudantes.append(nome)
        print(f"Estudante '{nome}' incluído com sucesso.")

        continuar = input("Deseja incluir outro estudante? (S/N): ")
        while continuar.upper() not in ("S", "N"):
            print("Opção inválida. Digite 'S' ou 'N'.")
            continuar = input("Deseja incluir outro estudante? (S/N): ")

        if continuar.upper() == "N":
            break

def listar_turmas():
    if turmas:
        print("\nLista de Turmas:")
        for turmas in turmas:
            print(f"- {turmas}")
    else:
        print("Não há turmas cadastradas.")

def excluir_turmas():
    print("Opção indisponivel no momento")
def alterar_turmas():
    print("Opção indisponivel no momento")

def incluir_matricula():
    while True:
        nome = input("Digite o nome do estudante: ")
        estudantes.append(nome)
        print(f"Estudante '{nome}' incluído com sucesso.")

        continuar = input("Deseja incluir outro estudante? (S/N): ")
        while continuar.upper() not in ("S", "N"):
            print("Opção inválida. Digite 'S' ou 'N'.")
            continuar = input("Deseja incluir outro estudante? (S/N): ")

        if continuar.upper() == "N":
            break

def listar_matriculas():
    if matriculas:
        print("\nLista de matriculas:")
        for matriculas in matriculas:
            print(f"- {matriculas}")
    else:
        print("Não há matriculas cadastradas.")

def excluir_matricula():
    print("Opção indisponivel no momento")
def alterar_matricula():
    print("Opção indisponivel no momento")