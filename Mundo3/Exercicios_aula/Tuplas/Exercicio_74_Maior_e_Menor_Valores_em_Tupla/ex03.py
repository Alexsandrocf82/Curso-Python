# ============================================================
# EXERCÍCIO 03 - MAIOR E MENOR VALORES EM TUPLA
# Referência: Exercício 074 - Curso em Vídeo
# Curso: Python 3 - Mundo 3
# Aula 16 - Tuplas
# Professor: Gustavo Guanabara
# Autor: Alexsandro Ferreira
# Versão: 1.0
# ============================================================
#
# Objetivo:
# Gerar cinco números inteiros aleatórios, armazená-los em uma
# tupla e apresentar os valores sorteados, o maior e o menor.
#
# Conceitos aplicados:
# - Importação da função randint() do módulo random
# - Criação e percorrimento de tuplas
# - Estrutura de repetição for
# - Funções max() e min()
# - Formatação com f-strings e parâmetro end do print()
# ============================================================

# Importação da função de geração de números inteiros aleatórios.
from random import randint

# Criação de uma tupla com cinco números aleatórios de 1 a 10.
# Os limites são inclusivos e os valores podem se repetir.
numeros = (
    randint(1, 10), randint(1, 10), randint(1, 10),
    randint(1, 10), randint(1, 10)
)

# Exibição dos valores sorteados na mesma linha.
# end='' evita a quebra de linha após cada chamada de print().
print('Os valores sorteados foram:', end='')

# Percorre a tupla e exibe cada número precedido por um espaço.
for n in numeros:
    print(f' {n}', end='')

# max() retorna o maior valor e min() retorna o menor valor.
# \n inicia uma nova linha após a apresentação dos números.
print(f'\nO maior valor sorteado foi {max(numeros)}')
print(f'O menor valor sorteado foi {min(numeros)}')

# ============================================================
# FIM DO PROGRAMA
# ============================================================