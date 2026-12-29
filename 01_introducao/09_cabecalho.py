# ATIVIDADE PRÁTICA 9 — Criando um cabeçalho reutilizável

# Objetivo: criar uma apresentação organizada para programas executados no terminal.

# Conceitos: repetição de strings, concatenação e quebra de linha.

# Etapa 1: crie uma linha separadora.
linha = "=" * 40

# Etapa 2: associe um título a uma variável.
titulo = "SISTEMA ADMINISTRATIVO"

# Etapa 3: monte o cabeçalho utilizando uma f-string.

cabecalho = (linha + "\nSISTEMA ADMINISTRATIVO\n" + linha)
print(cabecalho)
