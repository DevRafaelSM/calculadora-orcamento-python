def formatar_para_monetario(entrada: float) -> str:
    return f"R$ {round(entrada, 2):.2f}".replace(".", ",")


def formatar_para_porcentagem(entrada: float) -> str:
    return f"{(entrada):g}%".replace(".", ",")
