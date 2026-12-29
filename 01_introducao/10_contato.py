# ATIVIDADE PRÁTICA 10 — Protótipo do cadastro de contatos

# Objetivo: integrar os conhecimentos desenvolvidos durante a aula.
# Conceitos: variáveis, tipos de dados, constantes, comentários, f-strings e cabeçalhos.

                                    # Etapa 1 — Configurações do sistema
TITULO = "GERENCIAMENTO DE CONTATOS"  # O título representa uma informação fixa. A variável linha será utilizada para organizar a interface
linha = "=" * 40
                                    # Etapa 2 — Dados do contato
codigo = 2                            # O código utiliza o tipo int. 
nome = "Ana Souza"                    # Os dados textuais utilizam str. 
telefone = "(85)99999-0000"           # O telefone deve ser representado como texto, pois poderá conter zeros iniciais, parênteses, espaços e outros caracteres de formatação.
email = "maria@exemplo.com"
cidade = "Maracanaú"
categoria = "Cliente"
ativo = False                          # A situação do contato utiliza bool.
empresa = "Livraria Cultura"                                    # Etapa 3 — Cabeçalho
   
cabecalho = f"{linha}\n{TITULO}\n{linha}"
print(cabecalho)
                                    # Etapa 4 — Apresentação das informações
print(f"Código: {codigo}")
print(f"Nome: {nome}")
print(f"Telefone: {telefone}")
print(F"Email: {email}")
print(f"Cidade: {cidade}")
print(f"Categoria: {categoria}")
print(f"Ativo: {ativo}")
print(f"Empresa: {empresa}")

print(linha)



