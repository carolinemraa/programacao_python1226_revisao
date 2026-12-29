# Qual é o resultado de print(17 % 5)?

# % calcula o resto da divisão.


print(17 % 5)

print("=" * 5)
# = 2

# Uma mercadoria custa R$ 120.00 e possui 4 unidades em estoque. 
# Qual é o valor total?

preco = 120
quantidade = 4

total = preco * quantidade

print(f"Preço: {preco}")
print(f"Quantidade: {quantidade}")
print(f"Valor total: {total}")

print("=" * 5)

# Considerando preco = 200 e taxa = 0.10, 
# qual é o resultado de preco - preco * taxa?

preco = 200
taxa = 0.10

resultado = preco - preco * taxa
print(f"Resultado: {resultado}")

# NameError
# Ocorre quando uma identificação utilizada não foi definida ou não está disponível naquele contexto.

# nome = "Maria"
# print(Nome)

# Como Python diferencia maiúsculas de minúsculas, 
# a identificação Nome não corresponde à variável nome.

# Correção:

# nome = "Maria"
#print(nome)