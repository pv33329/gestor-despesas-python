# ==============================
# Gestor de Despesas
# ==============================

import time
import os

# Credenciais
UTILIZADOR_CORRETO = "utilizador123"

PALAVRA_PASSE_CORRETA = "12345678"

# Cores ANSI
VERMELHO = "\033[91m"
VERDE = "\033[92m"
RESET = "\033[0m"

# Dados globais
despesas = []
orcamento_mensal = 780.0
orcamentos_categoria = {}


# ------------------------------
# Utilitários
# ------------------------------
def limpar_ecra():
    os.system("cls" if os.name == "nt" else "clear")


def ler_float(mensagem):
    while True:
        try:
            valor = float(input(mensagem))
            if valor <= 0:
                raise ValueError
            return valor
        except ValueError:
            print("⚠ Introduz um valor válido maior que 0.")


# ------------------------------
# Login
# ------------------------------
def login():
    while True:
        print("\n" + "Gestor de Despesas".center(40))
        print()

        utilizador = input("Utilizador: ")
        palavra_passe = input("Palavra-passe: ")

        if utilizador == UTILIZADOR_CORRETO and palavra_passe == PALAVRA_PASSE_CORRETA:
            print(VERDE + "\nLogin efetuado com sucesso!" + RESET)
            time.sleep(2)
            limpar_ecra()
            return
        else:
            print(VERMELHO + "\nUtilizador e/ou Palavra-Passe Incorretos." + RESET)


# ------------------------------
# Montante Disponível
# ------------------------------
def consultar_montante_disponivel():
    total = sum(d["valor"] for d in despesas)
    disponivel = orcamento_mensal - total

    print("Montante Disponível".center(40))
    print()
    print(f"Orçamento mensal: {orcamento_mensal:.2f} €")
    print(f"Total de despesas: {total:.2f} €")
    print(f"Montante disponível: {disponivel:.2f} €")

    if disponivel < 0:
        print(VERMELHO + "\n⚠ Saldo negativo!" + RESET)

    input("\nCancelar (1)")
    limpar_ecra()


# ------------------------------
# Painel Principal
# ------------------------------
def painel_principal():
    while True:
        print("Painel do Utilizador".center(40))
        print()
        print("- Consultar montante disponível (1)")
        print("- Registar despesas (2)")
        print("- Visualizar despesas (3)")
        print("- Orçamentos (4)")
        print("- Relatório mensal (5)")
        print("- Sair (6)")
        print()

        opcao = input("Inserir a opção: ")

        if opcao == "1":
            limpar_ecra()
            consultar_montante_disponivel()
        elif opcao == "2":
            limpar_ecra()
            painel_registo_despesas()
        elif opcao == "3":
            limpar_ecra()
            visualizar_despesas()
        elif opcao == "4":
            limpar_ecra()
            painel_orcamentos()
        elif opcao == "5":
            limpar_ecra()
            relatorio_mensal()
        elif opcao == "6":
            print("\nA sair do programa...")
            break
        else:
            limpar_ecra()


# ------------------------------
# Registo de Despesas
# ------------------------------
def painel_registo_despesas():
    while True:
        print("Registo de Despesas".center(40))
        print()
        print("- Adicionar despesas (1)")
        print("- Editar despesas (2)")
        print("- Apagar despesas (3)")
        print("- Voltar (4)")
        print()

        opcao = input("Inserir a opção: ")

        if opcao == "1":
            limpar_ecra()
            adicionar_despesa()
        elif opcao == "2":
            limpar_ecra()
            editar_despesa()
        elif opcao == "3":
            limpar_ecra()
            apagar_despesa()
        elif opcao == "4":
            limpar_ecra()
            return
        else:
            limpar_ecra()


def adicionar_despesa():
    categoria = input("Categoria: ")
    valor = ler_float("Valor (€): ")
    descricao = input("Descrição: ")
    data = input("Data (YYYY-MM-DD): ")

    despesas.append({
        "categoria": categoria,
        "valor": valor,
        "descricao": descricao,
        "data": data
    })

    if categoria in orcamentos_categoria:
        total_cat = sum(d["valor"] for d in despesas if d["categoria"] == categoria)
        if total_cat > orcamentos_categoria[categoria]:
            print(VERMELHO + f"\n⚠ A categoria '{categoria}' ultrapassou o orçamento!" + RESET)

    print(VERDE + "\nDespesa adicionada com sucesso!" + RESET)
    time.sleep(2)
    limpar_ecra()


# ------------------------------
# Visualizar Despesas
# ------------------------------
def visualizar_despesas():
    if not despesas:
        print("Sem despesas registadas.")
        input("\nCancelar (1)")
        limpar_ecra()
        return

    print("1 - Ordenar por data")
    print("2 - Ordenar por valor")
    escolha = input("Escolha: ")

    if escolha == "2":
        despesas_ordenadas = sorted(despesas, key=lambda x: x["valor"], reverse=True)
    else:
        despesas_ordenadas = sorted(despesas, key=lambda x: x["data"], reverse=True)

    for d in despesas_ordenadas:
        print(d["data"])
        print(f"Categoria: {d['categoria']}")
        print(f"Descrição: {d['descricao']}")
        print(f"Valor (€): {d['valor']}\n")

    input("Cancelar (1)")
    limpar_ecra()


# ------------------------------
# Editar Despesa
# ------------------------------
def editar_despesa():
    if not despesas:
        print("Não existem despesas para editar.")
        input("\nCancelar (1)")
        limpar_ecra()
        return

    for i, d in enumerate(despesas, start=1):
        print(f"{i}. {d['data']} | {d['categoria']} | {d['valor']} €")

    escolha = int(input("\nEscolha a despesa: ")) - 1
    despesa = despesas[escolha]

    categoria = input(f"Categoria [{despesa['categoria']}]: ")
    valor = input(f"Valor (€) [{despesa['valor']}]: ")
    descricao = input(f"Descrição [{despesa['descricao']}]: ")
    data = input(f"Data [{despesa['data']}]: ")

    if categoria:
        despesa["categoria"] = categoria
    if valor:
        despesa["valor"] = float(valor)
    if descricao:
        despesa["descricao"] = descricao
    if data:
        despesa["data"] = data

    print(VERDE + "\nDespesa editada com sucesso!" + RESET)
    time.sleep(2)
    limpar_ecra()


# ------------------------------
# Apagar Despesa
# ------------------------------
def apagar_despesa():
    if not despesas:
        print("Não existem despesas para apagar.")
        input("\nCancelar (1)")
        limpar_ecra()
        return

    for i, d in enumerate(despesas, start=1):
        print(f"{i}. {d['data']} | {d['categoria']} | {d['valor']} €")

    escolha = int(input("\nEscolha a despesa: ")) - 1
    confirmar = input("Tem a certeza que quer apagar? (s/n): ").lower()

    if confirmar != "s":
        print("Operação cancelada.")
        time.sleep(1)
        limpar_ecra()
        return

    despesas.pop(escolha)
    print(VERDE + "\nDespesa apagada com sucesso!" + RESET)
    time.sleep(2)
    limpar_ecra()


# ------------------------------
# Orçamentos
# ------------------------------
def painel_orcamentos():
    while True:
        print("Orçamentos".center(40))
        print()
        print("- Definir orçamento mensal (1)")
        print("- Definir orçamento por categoria (2)")
        print("- Voltar (3)")
        print()

        opcao = input("Inserir a opção: ")

        if opcao == "1":
            definir_orcamento_mensal()
        elif opcao == "2":
            definir_orcamento_categoria()
        elif opcao == "3":
            limpar_ecra()
            return
        else:
            limpar_ecra()


def definir_orcamento_mensal():
    global orcamento_mensal
    orcamento_mensal = ler_float("Definir orçamento mensal (€): ")
    print(VERDE + "\nOrçamento mensal definido!" + RESET)
    time.sleep(2)
    limpar_ecra()


def definir_orcamento_categoria():
    categoria = input("Categoria: ")
    valor = ler_float("Orçamento (€): ")
    orcamentos_categoria[categoria] = valor
    print(VERDE + "\nOrçamento por categoria definido!" + RESET)
    time.sleep(2)
    limpar_ecra()


# ------------------------------
# Relatório Mensal
# ------------------------------
def relatorio_mensal():
    if not despesas:
        print("Sem despesas registadas.")
        input("\nCancelar (1)")
        limpar_ecra()
        return

    total = sum(d["valor"] for d in despesas)
    categorias = {}

    for d in despesas:
        categorias[d["categoria"]] = categorias.get(d["categoria"], 0) + d["valor"]

    categoria_top = max(categorias, key=categorias.get)
    saldo = orcamento_mensal - total

    print("Relatório Mensal".center(40))
    print()
    print(f"Total gasto: {total:.2f} €")
    print(f"Categoria com mais gastos: {categoria_top}")
    print(f"Saldo final: {saldo:.2f} €")

    input("\nCancelar (1)")
    limpar_ecra()


# ------------------------------
# Programa Principal
# ------------------------------
def main():
    login()
    painel_principal()


main()
