import json

ARQUIVO = "data/dados.json"

# Inicializa o arquivo caso não exista
def inicializar():
    try:
        with open(ARQUIVO, "r") as f:
            json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        with open(ARQUIVO, "w") as f:
            json.dump({"receitas": [], "despesas": []}, f)

def carregar():
    with open(ARQUIVO, "r") as f:
        return json.load(f)

def salvar(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

def adicionar_receita(valor, descricao):
    dados = carregar()
    dados["receitas"].append({"valor": valor, "descricao": descricao})
    salvar(dados)

def adicionar_despesa(valor, descricao, categoria):
    dados = carregar()
    dados["despesas"].append({"valor": valor, "descricao": descricao, "categoria": categoria})
    salvar(dados)

def resumo():
    dados = carregar()
    total_receitas = sum(r["valor"] for r in dados["receitas"])
    total_despesas = sum(d["valor"] for d in dados["despesas"])
    saldo = total_receitas - total_despesas
    print(f"\nResumo Financeiro:")
    print(f"Receitas: R$ {total_receitas:.2f}")
    print(f"Despesas: R$ {total_despesas:.2f}")
    print(f"Saldo: R$ {saldo:.2f}")

# Menu simples
def menu():
    inicializar()
    while True:
        print("\n--- Calculadora de Orçamento Pessoal ---")
        print("1 - Adicionar Receita")
        print("2 - Adicionar Despesa")
        print("3 - Mostrar Resumo")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            valor = float(input("Valor da receita: "))
            desc = input("Descrição: ")
            adicionar_receita(valor, desc)
        elif opcao == "2":
            valor = float(input("Valor da despesa: "))
            desc = input("Descrição: ")
            cat = input("Categoria: ")
            adicionar_despesa(valor, desc, cat)
        elif opcao == "3":
            resumo()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()
