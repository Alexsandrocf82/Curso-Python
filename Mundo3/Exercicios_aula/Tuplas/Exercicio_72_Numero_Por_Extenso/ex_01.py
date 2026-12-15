
# ============================================================
# EXERCÍCIO 01 - NÚMERO POR EXTENSO
# Referência: Exercício 072 - Curso em Vídeo
# Curso: Python 3 - Mundo 3
# Aula 16 - Tuplas
# Professor: Gustavo Guanabara
# Autor: Alexsandro Ferreira
# Versão: 1.0
# ============================================================
#
# Objetivo:
# Desenvolver um programa que solicite ao usuário um número
# inteiro entre 0 e 20 e apresente sua representação por extenso.
#
# Conceitos aplicados:
# - Criação e indexação de tuplas
# - Estrutura de repetição while True
# - Comparações encadeadas
# - Estrutura condicional if
# - Controle de fluxo com break
# - Validação de intervalo numérico
# - Formatação de strings com f-strings
# ============================================================

# Criação da tupla contendo os números por extenso de 0 a 20.
# Cada índice corresponde ao valor numérico de seu elemento.
numero_extenso = (
    'zero', 'um', 'dois', 'três', 'quatro',
    'cinco', 'seis', 'sete', 'oito', 'nove',
    'dez', 'onze', 'doze', 'treze', 'quatorze',
    'quinze', 'dezesseis', 'dezessete', 'dezoito',
    'dezenove', 'vinte'
)

# Estrutura de repetição responsável pela validação da entrada.
# O laço permanece ativo até que um número válido seja informado.
while True:

    # Solicitação e conversão da entrada para um número inteiro.
    numero = int(input('Digite um número entre 0 e 20: '))

    # Verificação do intervalo permitido por comparação encadeada.
    # Caso o número seja válido, o comando break encerra o laço.
    if 0 <= numero <= 20:
        break

    # Mensagem apresentada quando o número está fora do intervalo.
    # O parâmetro end evita uma quebra de linha antes da nova entrada.
    print('Tente novamente. ', end='')

# Utilização do número informado como índice da tupla.
# A indexação direta permite recuperar o elemento correspondente
# sem a necessidade de percorrer toda a estrutura de dados.
print(f'Você digitou o número {numero_extenso[numero]}')

# ============================================================
# FIM DO PROGRAMA
# ============================================================


    
