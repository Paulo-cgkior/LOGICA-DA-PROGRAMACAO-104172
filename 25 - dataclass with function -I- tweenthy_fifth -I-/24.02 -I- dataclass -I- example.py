from dataclasses import dataclass
import os
os.system("cls")

# ONDE OS DADOS SERÃO SALVOS.
ARQUIVO = "gestao_clientes.csv"

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str

lista_clientes = []

def salvar_cliente():
    print("\n== CADASTRAR CLIENTE ==")
    # Salvando um arquivo
    with open(ARQUIVO, "a") as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f"{cliente.nome}, {cliente.email}, {cliente.telefone}\n")
            print("Cliente salvo com sucesso! \n")

def mostrar_todos_clientes(Clientes):
    print("\n== TODOS OS CLIENTES ==")
        # Lendo um arquivo.
    arquivo = "gestao_clientes.csv"
    with open(ARQUIVO, "r") as arquivos_clientes:
            for linha in arquivos_clientes:
                nome, email, telefone = linha.strip().split(",")
                lista_clientes.append(Clientes(
                    nome=nome, email=email, telefone=telefone
                ))

    print("\nEXibindo dados dos clientes: ")
    for cliente in lista_clientes:
        print(f"Nome: {cliente.nome}")
        print(f"Email: {cliente.email}")
        print(f"Telefone: {cliente.telefone}")
        print("==========================")

while True:
    print("""
=== GESTÃO DE CLIENTES ===
1   -   CADASTRAR CLIENTE
2   -   EXIBIR TODOS OS CLIENTES
3   -   sair
""")
    opcao = int(input("Digite a opção desejada: "))
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print("\nopção inválida, tente novamente!")
    input("Pressione uma tecla para continuar...")
    os.system("cls")