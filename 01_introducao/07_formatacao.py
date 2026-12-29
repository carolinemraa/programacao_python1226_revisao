# ATIVIDADE PRÁTICA 7 — Ficha de funcionário

# Objetivo: apresentar informações utilizando f-strings.
# Conceitos: variáveis, strings e formatação decimal.

# Etapa 1: declare os dados do funcionário.

nome = "Pedro Almeida"
cargo = "Assistente Administrativo"
idade = 28
salario = 3000

# Etapa 2: utilize f-strings para apresentar textos e números.
print("FICHA DO FUNCIONÁRIO")
print(f"Nome: {nome}")
print(f"Cargo: {cargo}")
print(f"Idade: {idade} anos")

#Etapa 3: formate o salário com duas casas decimais.
print(f"Salario: R${salario:.2f}")
