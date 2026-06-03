from calculadora_orcamento import (
    Orcamento,
    adicionar_item_orcamento,
    exibir_resumo_orcamento,
    finalizar_orcamento,
)


def main():

    orcamento_da_sessao = Orcamento()

    while True:
        print("======= Calculadora de Orçamento ======")
        print("1. Adicionar item")
        print("2. Visualizar orçamento")
        print("3. Finalizar")
        print("=======================================")

        opcao = input("Escolha uma opção: ")
        print("")

        match opcao:
            case "1":
                adicionar_item_orcamento(orcamento_da_sessao)
            case "2":
                exibir_resumo_orcamento(orcamento_da_sessao)
            case "3":
                finalizar_orcamento(orcamento_da_sessao)
                break
            case _:
                print("Opção inválida. Por favor, escolha uma opção válida.")


if __name__ == "__main__":
    main()
