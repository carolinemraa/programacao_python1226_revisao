# DESAFIO 9 — Extrato financeiro simplificado

# Objetivo: integrar variáveis, cálculos, cabeçalhos e formatação.

# Situação-problema: 
# um pequeno sistema financeiro precisa apresentar o saldo de um cliente após um depósito e um saque.

# Requisitos funcionais: 
# apresentar titular, saldo inicial, depósito, saque e saldo final.

# Requisitos técnicos: 
# variáveis, adição, subtração, repetição de strings e f-strings.

titular = "Ana Costa"
saldo_inicial = 1000.00
deposito = 500.00
saque = 200.00

# Processamento
saldo_final = saldo_inicial + deposito - saque

# Cabeçalho e apresentação
linha = "=" * 40
titulo = "EXTRATO FINANCEIRO"
cabecalho = f"{linha}\n{titulo}\n{linha}"
print(cabecalho)

print(f"Titular: {titular}")
print(f"Saldo inicial: R$ {saldo_inicial:.2f}")
print(f"Depósito: R$ {deposito:.2f}")
print(f"Saque: R$ {saque:.2f}")
print(f"Saldo final: R$ {saldo_final:.2f}")

print(linha)
