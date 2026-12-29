#  ATIVIDADE PRÁTICA 8 — Calculando o valor de um estoque

# Objetivo: realizar o processamento de dados utilizando operadores aritméticos.
# Conceitos: multiplicação, variáveis e f-strings.

# Uma loja precisa calcular o valor total das unidades disponíveis de um produto.

# Etapa 1: declare as informações.
produto = "Monitor de LED"
preco = 750.00
quantidade = 5

# Etapa 2: calcule o valor total.
valor_total = preco * quantidade

# Etapa 3: apresente as informações calculadas.
print("CONTROLE DE ESTOQUE")
print(f"Produto: {produto}")
print(f"Preço: {preco}")
print(f"Quantidade: {quantidade}")
print(f"Total: R$ {valor_total:.2f}")
