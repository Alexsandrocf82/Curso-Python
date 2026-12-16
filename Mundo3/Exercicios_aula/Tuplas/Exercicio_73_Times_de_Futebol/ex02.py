
# ============================================================
# EXERCÍCIO 02 - TUPLAS COM TIMES DE FUTEBOL
# Referência: Exercício 073 - Curso em Vídeo
# Curso: Python 3 - Mundo 3
# Aula 16 - Tuplas
# Professor: Gustavo Guanabara
# Autor: Alexsandro Ferreira
# Versão: 1.0
# ============================================================
#
# Objetivo:
# Apresentar os cinco primeiros e os quatro últimos colocados,
# os clubes em ordem alfabética e a posição da Chapecoense.
#
# Conceitos aplicados:
# - Criação e indexação de tuplas
# - Índices positivos e negativos
# - Estrutura de repetição for e função range()
# - Funções len() e sorted()
# - Método index() e formatação com f-strings
# ============================================================

# Classificação final do Campeonato Brasileiro Série A de 2026.
# Dados referentes à 38ª rodada. Fonte: CBF.
# https://www.cbf.com.br/futebol-brasileiro/tabelas/campeonato-brasileiro/serie-a
# Consulta: 15/12/2026. Nomes abreviados para fins didáticos.
# A ordem dos elementos representa a classificação dos clubes.
classificacao = (
    'Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Bahia',
    'Athletico-PR', 'Santos', 'RB Bragantino', 'Vasco da Gama',
    'Atlético-MG', 'São Paulo', 'Corinthians', 'Coritiba', 'Vitória',
    'Mirassol', 'Grêmio', 'Botafogo', 'Internacional', 'Remo',
    'Chapecoense'
)

# Exibição dos cinco primeiros colocados (índices de 0 a 4).
# Soma-se 1 ao índice para obter a posição na classificação.
print('=' * 20)
print('Os cinco primeiros colocados são:')
for i in range(5):
    print(f'{i + 1}º - {classificacao[i]}')

# Exibição dos quatro últimos colocados (índices de -4 a -1).
# len() permite converter o índice negativo na posição real.
print('=' * 20)
print('Os quatro últimos colocados são:')
for i in range(-4, 0):
    print(f'{len(classificacao) + i + 1}º - {classificacao[i]}')

# sorted() retorna uma nova lista ordenada, sem alterar a tupla.
print('=' * 20)
print('Todos os times em ordem alfabética:')
for time in sorted(classificacao):
    print(time)

# index() localiza o índice da Chapecoense na tupla original.
# Soma-se 1 para converter o índice em posição classificatória.
print('=' * 20)
print(
    f'A Chapecoense está na {classificacao.index("Chapecoense") + 1}ª posição.'
)
print('=' * 20)

# ============================================================
# FIM DO PROGRAMA
# ============================================================
