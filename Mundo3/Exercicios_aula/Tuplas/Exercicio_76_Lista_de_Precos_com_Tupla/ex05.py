# ============================================================
# EXERCÍCIO 05 - LISTA DE PREÇOS COM TUPLA
# ============================================================
# Referência: Exercício 076
# Curso: Python 3 - Mundo 3
# Aula 16 - Tuplas
# Professor: Gustavo Guanabara
# Autor: Alexsandro Ferreira
# Versão: 1.0
#
# Objetivo:
# Armazenar nomes e preços de produtos em uma única tupla
# e exibir uma lista de preços organizada e alinhada.
#
# Conceitos aplicados:
# Tuplas, indexação, len(), range(), laço for,
# condicionais, operador de módulo (%) e f-strings.
# ============================================================

# Dados de referência da Cube Store SLZ:
# cada nome é seguido pelo respectivo preço.
produtos = ('Moyu 3x3 iniciante', 28.00,
            'Moyu Meilong V2 Magnético', 60.00,
            'RS3M V5 Dual Ajust', 85.00,
            'Moyu 5x5 Magnético', 170.00)

# Exibe o cabeçalho com o título centralizado.
print('-' * 40)
print(f'{"LISTA DE PREÇOS - CUBE STORE SLZ":^40}')
print('-' * 40)

# Percorre os índices da tupla.
for pos in range(len(produtos)):
    if pos % 2 == 0:
        # Índices pares: nomes alinhados à esquerda, com pontos.
        print(f'{produtos[pos]:.<30}', end='')
    else:
        # Índices ímpares: preços alinhados à direita, com duas casas.
        print(f'R$ {produtos[pos]:>7.2f}')

# Exibe o separador final.
print('-' * 40)

# ============================================================
# FIM DO PROGRAMA
# ============================================================