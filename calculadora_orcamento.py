from formatadores import formatar_para_monetario, formatar_para_porcentagem
from validacoes import (
    validar_entrada_desconto_percentual_item,
    validar_entrada_nome_item,
    validar_entrada_preco_unitario_item,
    validar_entrada_quantidade_item,
)


class Item:
    def __init__(
        self,
        nome: str,
        preco_unitario: float,
        quantidade: int,
        desconto_percentual: float = 0,
        subtotal_sem_desconto: float = 0,
        valor_desconto: float = 0,
        subtotal_com_desconto: float = 0,
    ):
        self.nome = nome
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario
        self.desconto_percentual = desconto_percentual
        self.subtotal_sem_desconto = subtotal_sem_desconto
        self.valor_desconto = valor_desconto
        self.subtotal_com_desconto = subtotal_com_desconto

    def exibir_detalhes_item(self):
        print(f"Nome: {self.nome}")
        print(f"    Quantidade: {self.quantidade}")
        print(f"    Preço unitário: {formatar_para_monetario(self.preco_unitario)}")
        print(
            f"    Desconto percentual: {formatar_para_porcentagem(self.desconto_percentual)}"
        )
        print(
            f"    Subtotal sem desconto: {formatar_para_monetario(self.subtotal_sem_desconto)}"
        )
        print(f"    Valor do desconto: {formatar_para_monetario(self.valor_desconto)}")
        print(
            f"    Subtotal com desconto: {formatar_para_monetario(self.subtotal_com_desconto)}"
        )

    def calcular_valores_item(self):
        self.subtotal_sem_desconto = round(self.preco_unitario * self.quantidade, 2)
        self.valor_desconto = round(
            self.subtotal_sem_desconto * (self.desconto_percentual / 100), 2
        )
        self.subtotal_com_desconto = round(
            self.subtotal_sem_desconto - self.valor_desconto, 2
        )


class Orcamento:
    def __init__(
        self,
        itens: list[Item] | None = None,
        total_bruto: float = 0,
        total_descontos: float = 0,
        total_final: float = 0,
        quantidade_total_itens_diferentes: int = 0,
        quantidade_total_unidades: int = 0,
    ):
        self.itens = itens if itens is not None else []
        self.total_bruto = total_bruto
        self.total_descontos = total_descontos
        self.total_final = total_final
        self.quantidade_total_itens_diferentes = quantidade_total_itens_diferentes
        self.quantidade_total_unidades = quantidade_total_unidades

    def exibir_resumo_orcamento(self):
        print("================ Itens ================")

        if not self.itens:
            print("Nenhum item adicionado ao orçamento")

        for index, item in enumerate(self.itens):
            print(f"{index + 1}.  ", end="")
            item.exibir_detalhes_item()
            if index < len(self.itens) - 1:
                print("---------------------------------------")

        print("=======================================")

        print("========= Resumo do Orçamento =========")
        print(f"Total bruto: {formatar_para_monetario(self.total_bruto)}")
        print(f"Total de descontos: {formatar_para_monetario(self.total_descontos)}")
        print(f"Total final: {formatar_para_monetario(self.total_final)}")
        print(
            f"Quantidade total de itens diferentes: {self.quantidade_total_itens_diferentes}"
        )
        print(f"Quantidade total de unidades: {self.quantidade_total_unidades}")
        print("=======================================")
        print("")

    def calcular_totais_orcamento(self):
        self.total_bruto = round(
            sum(item.subtotal_sem_desconto for item in self.itens), 2
        )
        self.total_descontos = round(sum(item.valor_desconto for item in self.itens), 2)
        self.total_final = round(
            sum(item.subtotal_com_desconto for item in self.itens), 2
        )
        self.quantidade_total_itens_diferentes = len(self.itens)
        self.quantidade_total_unidades = sum(item.quantidade for item in self.itens)

    def adicionar_item_orcamento(self):
        item_nome = validar_entrada_nome_item(input("Nome do item: "))
        item_quantidade = validar_entrada_quantidade_item(input("Quantidade: "))
        preco_unitario = validar_entrada_preco_unitario_item(input("Preço unitário: "))
        desconto_percentual = validar_entrada_desconto_percentual_item(
            input("Desconto percentual (opcional): ")
        )

        item = Item(
            nome=item_nome,
            quantidade=item_quantidade,
            preco_unitario=preco_unitario,
            desconto_percentual=desconto_percentual,
        )

        item.calcular_valores_item()
        self.itens.append(item)
        self.calcular_totais_orcamento()

        print("")


def exibir_resumo_orcamento(orcamento: Orcamento):
    orcamento.exibir_resumo_orcamento()


def adicionar_item_orcamento(orcamento: Orcamento):
    orcamento.adicionar_item_orcamento()


def finalizar_orcamento(orcamento: Orcamento):
    print("====== Resumo final do orçamento ======")
    print("")
    orcamento.exibir_resumo_orcamento()
    print("=== Programa finalizado. Até logo! ====")
