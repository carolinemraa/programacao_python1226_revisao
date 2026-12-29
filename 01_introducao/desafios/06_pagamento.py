# DESAFIO 6 — Folha de pagamento simplificada

# Objetivo: calcular valores utilizando informações salariais.

# Situação-problema: 
# uma empresa precisa apresentar o salário-base e uma gratificação 
# de 10%.

# Requisitos funcionais: 
# apresentar funcionário, salário-base, gratificação e salário total.

#Requisitos técnicos: constantes, multiplicação, adição e f-strings.

funcionario = "Pedro"
salario_base = 2500.00
TAXA_GRATIFICACAO = 0.10

gratificacao = salario_base * TAXA_GRATIFICACAO
salario_total = salario_base + gratificacao

print("FOLHA DE PAGAMENTO")
print(f"Funcionário: {funcionario}")
print(f"Salário-base: R$ {salario_base:.2f}")
print(f"Gratificação: R$ {gratificacao}")
print(f"Salário Total: R$ {salario_total}")
