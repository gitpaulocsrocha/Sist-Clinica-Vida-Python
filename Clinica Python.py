pacientes = []

def cadastrar_paciente():
    nome = input("Nome do paciente: ")
    idade = int(input("Idade: "))
    telefone = input("Telefone: ")
    pacientes.append({"nome": nome, "idade": idade, "telefone": telefone})
    print("Paciente cadastrado com sucesso!")

def estatisticas():
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return
    total = len(pacientes)
    media = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda x: x["idade"])
    mais_velho = max(pacientes, key=lambda x: x["idade"])
    print(f"Total: {total}, Média: {media:.1f}, Mais novo: {mais_novo['nome']}, Mais velho: {mais_velho['nome']}")

def buscar_paciente():
    nome = input("Digite o nome do paciente: ")
    for p in pacientes:
        if p["nome"].lower() == nome.lower():
            print(p)
            return
    print("Paciente não encontrado.")

def listar():
    for p in pacientes:
        print(p)

while True:
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos")
    print("5. Sair")
    opc = input("Escolha uma opção: ")
    if opc == "1":
        cadastrar_paciente()
    elif opc == "2":
        estatisticas()
    elif opc == "3":
        buscar_paciente()
    elif opc == "4":
        listar()
    elif opc == "5":
        break
    else:
        print("Opção inválida.")
