preco = 1000.00
TAXA_DESCONTO = 0.10

desconto = preco * TAXA_DESCONTO
valor_final = preco - desconto

print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")