# Calculadora de Orçamento

## Objetivo

Criar uma aplicação de linha de comando para calcular orçamentos, permitindo ao usuário adicionar itens, visualizar um resumo do orçamento e finalizar a sessão.

## Como executar

Abra o terminal, certifique-se de que está na raiz do projeto e rode o comando:
`py main.py`

## Funcionalidades

- Adicionar itens ao orçamento;
- Visualizar o orçamento;
- Finalizar o orçamento, exibindo um resumo final.

## Regras de validação

- **Nome:** deve ser um texto não vazio;
- **Quantidade:** deve ser um número inteiro positivo;
- **Preço unitário:** deve ser um número positivo;
- **Desconto percentual:** deve ser um número entre 0 e 100.

## Observações gerais

- O programa é executado em um loop, permitindo ao usuário adicionar itens e visualizar o orçamento até decidir finalizá-lo;
- O programa utiliza funções de formatação e validação para exibição de valores coerentes.
