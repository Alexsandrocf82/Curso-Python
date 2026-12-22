# ============================================================
# EXERCÍCIO 04 - ANÁLISE DE DADOS EM UMA TUPLA
# ============================================================
# Referência: Exercício 075
# Curso: Python 3 - Mundo 3
# Aula 16 - Tuplas
# Professor: Gustavo Guanabara
# Autor: Alexsandro Ferreira
# Versão: 1.0
#
# Objetivo:
# Ler quatro números inteiros, armazená-los em uma tupla,
# contar as ocorrências do número 9, identificar a primeira
# posição do número 3 e exibir os números pares digitados.
#
# Conceitos aplicados:
# Tuplas, count(), index(), in, condicionais, laço for,
# operador de módulo (%) e contador.
# ============================================================

# Entrada de dados: leitura dos quatro valores inteiros.
numeros = (int(input('Digite um número: ')),
           int(input('Digite outro número: ')),
           int(input('Digite mais um número: ')),
           int(input('Digite o último número: ')))

# Exibição da tupla e contagem das ocorrências do número 9.
print(f'Você digitou os valores {numeros}')
print(f'O valor 9 apareceu {numeros.count(9)} vezes.')

# Verifica se o número 3 existe antes de consultar seu índice.
# Soma 1 ao índice para apresentar a posição ao usuário.
if 3 in numeros:
    print(f'O valor 3 apareceu na {numeros.index(3) + 1}ª posição.')
else:
    print('O valor 3 não foi digitado em nenhuma posição.')

# Inicializa o contador de números pares.
pares = 0
print('Os valores pares digitados foram: ', end='')

# Percorre a tupla, exibe os valores pares e atualiza o contador.
for n in numeros:
    if n % 2 == 0:
        print(n, end=' ')
        pares += 1

# Após percorrer toda a tupla, informa se nenhum par foi encontrado.
if pares == 0:
    print('Nenhum valor par foi digitado')

# ============================================================
# FIM DO PROGRAMA
# ============================================================