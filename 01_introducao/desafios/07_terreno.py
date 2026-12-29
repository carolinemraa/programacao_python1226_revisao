# DESAFIO 7 — Orçamento de um terreno

# Objetivo: aplicar cálculos sucessivos.

# Situação-problema: 
# uma imobiliária precisa calcular a área de um terreno retangular 
# e seu valor de venda.

# Requisitos funcionais: 
# apresentar largura, comprimento, área, preço por metro quadrado e valor total.

# Requisitos técnicos: float, int, multiplicação e formatação decimal.

largura = 5
comprimento = 10
preco_m2 = 180.00

area = largura * comprimento
total = area * preco_m2 

print("ORÇAMENTO")

print(f"Largura: {largura}m")
print(f"Comprimento: {comprimento}m")
print(f"Área: {area}m")
print(f"Preço por m2: R$ {preco_m2:.2f}")
print(f"Valor total: R$ {total:.2f}")