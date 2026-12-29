# DESAFIO 8 — Consumo de combustíve

# Objetivo: calcular um indicador de consumo.

# Situação-problema: 
# uma empresa de transporte deseja acompanhar o rendimento de 
# seus veículos.

# Requisitos funcionais: 
# apresentar veículo, distância percorrida, combustível consumido 
# e rendimento em km/L.

# Requisitos técnicos: variáveis numéricas, divisão e f-strings.


veiculo = "Fiat Mobi"
distancia = 200
litros = 20

# identifique a relação entre distância e combustível, 
#desenvolva o cálculo e formate o resultado

consumo = distancia / litros

print("CONTROLE DE CONSUMO")
print(f"Veículo: {veiculo}")
print(f"Distância: {distancia} km")
print(f"Combustível: {litros} L")
print(f"Consumo: {consumo:.2f} km/L")