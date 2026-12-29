# DESAFIO 4 — Total de uma compra

# Objetivo: representar produtos e calcular o valor total.

# Situação-problema: 
# uma loja de informática precisa apresentar o valor de dois 
# produtos vendidos.

# Requisitos funcionais: 
# exibir dois produtos, seus preços e o total da compra.

# Requisitos técnicos: variáveis, adição e formatação decimal.

produto1 = "Mouse"
preco1 = 80.00
produto2 = "Teclado"
preco2 = 120.00

total = preco1 + preco2

print("RESUMO DA COMPRA")
print(f"Mouse: R$ {preco1:.2f}")
print(f"Teclado: R$ {preco2:.2F}")
print(f"Total da compra: R$ {total:.2f}")