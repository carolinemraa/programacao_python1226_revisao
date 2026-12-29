# programacao_python1226_revisao
Revisão do Curso de Formação em Programação em Python | Senac - CE


# Algoritmo
Uma sequência finita e organizada de instruções.

 # Imagine que uma loja precisa calcular o valor total da venda de um produto.

O algoritmo poderá ser representado da seguinte maneira:

 # 1. Identificar o produto.
 # 2. Obter o preço unitário.
 # 3. Obter a quantidade vendida.
 # 4. Multiplicar o preço pela quantidade.
 # 5. Apresentar o valor total.


 # Pseudocódigo
INÍCIO
    produto = Computador
    preco = 1500
    quantidade = 2
    total = preco * quantidade
    Exibir total
FIM

Descreve a lógica da solução, mas ainda não corresponde necessariamente a um programa executável


 # Os programas normalmente trabalham com três etapas fundamentais:

1. Entrada: obtenção dos dados necessários.
2. Processamento: realização das operações.
3. Saída: apresentação dos resultados.


ENTRADA
Preço: 1500
Quantidade: 2

PROCESSAMENTO
1500 * 2

SAÍDA
Total: 3000


=============================================
# Sintaxe:
é o conjunto de regras que determina como as instruções de uma linguagem devem ser escritas.

"Textos devem ser delimitados por aspas simples ou duplas."

 # Comentários documentam o código e ajudam outras pessoas a compreender suas instruções.

 # Um comentário também pode ser escrito após uma instrução:

print("Olá")  # Apresenta uma mensagem


===================================================


# O que é uma variável?
Uma variável é um nome associado a um valor. 

 # Podemos utilizar esse nome para acessar o valor durante a execução do programa.

Imagine uma ficha de cadastro que precisa representar o nome, a idade e a cidade de uma pessoa.

 # variável (nome) = "valor"

nome = "Maria Silva"
idade = "25"
cidade = "Maracanaú"

# O sinal = é chamado de operador de atribuição. 
Ele associa o nome localizado à esquerda ao valor localizado à direita.

# Quando escrevemos print(nome), Python utiliza o valor associado ao nome da variável.

# Exemplos corretos:

nome_aluno = "Ana"
valor_produto = 150.00
quantidade_estoque = 10

#  Alteração de valores

#estoque = 10
print(estoque)

estoque = 15
print(estoque)

copiar

O programa apresentará inicialmente 10 e depois 15. A segunda atribuição associa um novo valor ao nome estoque.

=================================================


# Tipos de dados
determina quais operações podem ser realizadas em determinado valor

 # str
representa textos

 # int
representa números

 # float
representa números de ponto flutuante, utilizados em cálculos com valores fracionários

 # bool
representa os valores lógicos True e False

 # NoneType
tipo de valor None, que pode representar ausência de valor

produto = "Notebook" #str
quantidade = 5 #int
preco = 2500.90 #float
disponivel = True #bool
observacao = None #nonetype

 # os números decimais escritos diretamente no código utilizam ponto como separador decimal.

nome = "Maria"
idade = 25

 # A função type() informa o tipo de um objeto.
print(type(nome))
print(type(idade))

 # Resultado
<class 'str'>
<class 'int'>

 # Tipagem dinâmica
Python permite associar um nome a valores de diferentes tipos durante a execução.

valor = 100
print(type(valor))

valor = "Cem"
print(type(valor))

Embora seja permitido, devemos manter a coerência dos dados para facilitar a compreensão e reduzir erros.

===================================================

# O que é uma constante?
Uma constante representa um valor que, por decisão do desenvolvedor, não deveria ser alterado durante a execução do programa.

Por convenção, utilizamos nomes em letras maiúsculas para indicar constantes.

EMPRESA = "Tech Informática"
PI = 3.14159
TAXA_DESCONTO = 0.10

Esses valores podem representar configurações, taxas e informações fixas de um sistema.

==================================================
# Formatação de informações

 # print() com vários argumentos
A função print() pode receber mais de um argumento. Por padrão, os argumentos são separados por espaços.

nome = "Pedro"
idade = 28

print("Nome:", nome)
print("Idade:", idade)

 # Concatenação de textos
Concatenação é a operação de unir strings utilizando o operador +.

nome = "Maria"
mensagem = "Bem-vinda, " + nome

print(mensagem)

Ao concatenar, os valores envolvidos precisam ser compatíveis. Não é possível concatenar diretamente uma string com um número inteiro.

 # F-strings
São strings formatadas que permitem inserir valores e expressões dentro de um texto.

nome = "Pedro"
idade = 28

print(f"Nome: {nome}")
print(f"Idade: {idade} anos")

A letra f identifica uma string formatada. As chaves delimitam a expressão cujo resultado será inserido no texto.

# Formatação de números decimais

salario = 2500.5

print(f"Salário: R$ {salario:.2f}")

O formato .2f apresenta o número com duas casas decimais. Ele não transforma o separador decimal em vírgula e não modifica o valor original.

Salário: R$ 2500.50

==============================================

# Expressões e operadores aritméticos

 # Operadores
Operadores são símbolos utilizados para realizar operações sobre valores. Os operadores aritméticos permitem executar cálculos matemáticos.

+ realiza adição.                   
- realiza subtração.
* realiza multiplicação.
/ realiza divisão.
// realiza divisão pelo piso.
% calcula o resto da divisão.
** realiza potenciação.

print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 / 2)
print(10 // 3)
print(10 % 3)
print(2 ** 3)

 # Expressões matemáticas
Uma expressão combina valores e operadores para produzir um resultado.

nota1 = 8
nota2 = 10

media = (nota1 + nota2) / 2

print(media)


Os parênteses determinam que a soma seja realizada antes da divisão.

 # Calculando porcentagens
Para calcular 10% de um valor, podemos multiplicá-lo por 0.10.

preco = 1000.00
TAXA_DESCONTO = 0.10

desconto = preco * TAXA_DESCONTO
valor_final = preco - desconto

print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")

====================================================

# Interfaces no terminal

 # Repetição de strings
Python permite repetir uma string utilizando o operador de multiplicação.

linha = "=" * 40

print(linha)

copiar
O programa apresentará uma sequência de 40 caracteres iguais.

 # Quebras de linha
A sequência de escape \n representa uma quebra de linha dentro de uma string.

print("Primeira linha\nSegunda linha")

copiar
Resultado:

Primeira linha
Segunda linha


# Construção de cabeçalhos
linha = "=" * 40

cabecalho = (linha + "\nCONTROLE DE ESTOQUE\n" + linha)

print(cabecalho)

Os parênteses permitem organizar a expressão em várias linhas. O operador + une os textos.

==============================================

# Depuração e resolução de problemas
 
 # O que é depuração?
Depuração é o processo de investigar, identificar e corrigir problemas existentes em um programa.

O Python apresenta mensagens de erro que ajudam a localizar possíveis problemas. Essas mensagens podem informar o nome do arquivo, o número da linha e o tipo de erro.

# SyntaxError
Indica um problema na sintaxe do programa.

# NameError
Ocorre quando uma identificação utilizada não foi definida ou não está disponível naquele contexto.

# TypeError
Pode ocorrer quando uma operação é aplicada a valores incompatíveis.

# ZeroDivisionError
Ocorre quando tentamos realizar uma divisão numérica por zero.

# Arquivo não encontrado
Quando o interpretador informa que não conseguiu abrir um arquivo, uma possível causa é a execução do comando em um diretório incorreto.

Utilize os comandos Get-Location e dir no PowerShell para conferir a pasta e o nome do arquivo.


# Boas práticas de programação
 # Organização e legibilidade

→ Utilize nomes de variáveis que representem sua finalidade.
Prefira letras minúsculas e sublinhados nos nomes.
Utilize letras maiúsculas para indicar constantes.
Separe grupos de instruções com linhas em branco.
Utilize comentários para explicar decisões importantes.
Não utilize nomes de funções existentes, como print e type, para identificar variáveis.
Salve os arquivos antes da execução.
Teste os programas após realizar alterações.
Utilize dados fictícios nos exemplos.
Não compartilhe senhas, documentos ou dados pessoais em códigos publicados.
PEP 8 é um guia de estilo que apresenta convenções para melhorar a legibilidade dos programas Python.

Consulte a documentação em https://peps.python.org/pep-0008/.

=================================================
# Introdução ao gerenciamento de branches
 
 # Branch
Uma branch, também conhecida como ramificação, permite manter uma linha de desenvolvimento independente dentro de um repositório Git.

Podemos desenvolver uuma nova funcionalidade em outra branch, sem modificar diretamente a branch principal.

# A branch principal
A branch main é um nome convencional utilizado para representar a principal linha de desenvolvimento do projeto.


# Branch	        Finalidade
  
main:	            Linha principal do projeto

develop:	        Integração de funcionalidades

feature/login:	    Desenvolvimento do login

feature/clientes:	Cadastro de clientes

fix/menu:	        Correção do menu

backup:	            Preservação de uma referência a commits

# Alterações ainda não registradas podem acompanhar a troca de branch quando isso for possível. Por esse motivo, utilize git status antes de realizar a troca.