# DESAFIO 10 — Mini-projeto de controle de estoque

# Objetivo: desenvolver um programa que reúna os principais 
# conhecimentos da aula.

# Situação-problema: 
# uma loja de informática precisa apresentar uma ficha gerencial 
# de um produto, incluindo valores de compra, venda e lucro potencial.

# Requisitos funcionais:

# Representar código, nome e categoria do produto.
# Representar preço de compra e preço de venda.
# Representar a quantidade disponível.

# Calcular o custo total do estoque.
# Calcular a receita potencial.
# Calcular o lucro bruto potencial.

# Apresentar uma ficha gerencial organizada.
# Requisitos técnicos: comentários, constantes, variáveis, tipos numéricos, 
# multiplicação, subtração, f-strings e cabeçalho.

# Dados comerciais
EMPRESA = "Tech Informática"

codigo = 101
produto = "Notebook"
categoria = "Informática"
preco_compra = 1800.00
preco_venda = 2500.00
quantidade = 4

# Processamento
custo_total = preco_compra * quantidade
receita_potencial = preco_venda * quantidade
lucro_potencial = receita_potencial - custo_total

# Apresentação gerencial
linha = "=" * 40
titulo = "TECH INFORMÁTICA - CONTROLE DE ESTOQUE"
cabecalho = f"{linha}\n{titulo}\n{linha}"
print(cabecalho)

print(f"Código: {codigo}")
print(f"Produto: {produto}")
print(f"Categoria: {categoria}")
print(f"Preço de compra: R$ {preco_compra:.2f}")
print(f"Preço de venda: R$ {preco_venda:.2f}")
print(f"Quantidade: {quantidade}")

print("-" * 40)

print(f"Custo total: R$ {custo_total:.2f}")
print(f"Receita potencial: R$ {receita_potencial:.2f}")
print(f"Lucro bruto potencial: R$ {lucro_potencial:.2f}")

print("=" * 40)

