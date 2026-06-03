def validar_entrada_nome_item(entrada: str) -> str:
    while True:
        if entrada.strip():
            return entrada
        else:
            entrada = input("Nome inválido. Por favor, insira um texto não vazio: ")


def validar_entrada_quantidade_item(entrada: str) -> int:
    while True:
        try:
            valor = int(entrada)
            if valor > 0:
                return valor
            else:
                entrada = input(
                    "Quantidade inválida. Por favor, digite um número superior a zero: "
                )

        except ValueError:
            entrada = input(
                "Quantidade inválida. Por favor, digite um número superior a zero: "
            )


def validar_entrada_preco_unitario_item(entrada: str) -> float:
    while True:
        try:
            entrada = entrada.replace(",", ".")
            valor = float(entrada)
            if valor > 0:
                return valor
            else:
                entrada = input(
                    "Preço unitário inválido. Por favor, digite um número positivo: "
                )

        except ValueError:
            entrada = input(
                "Preço unitário inválido. Por favor, digite um número positivo: "
            )


def validar_entrada_desconto_percentual_item(entrada: str) -> float:
    while True:
        try:
            if not entrada.strip():
                return 0
            entrada = entrada.replace(",", ".")
            valor = float(entrada)
            if valor >= 0 and valor <= 100:
                return valor
            else:
                entrada = input(
                    "Desconto percentual inválido. Por favor, digite um número entre 0 e 100: "
                )

        except ValueError:
            entrada = input(
                "Desconto percentual inválido. Por favor, digite um número entre 0 e 100: "
            )
