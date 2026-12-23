# Exercício 076 — Lista de Preços com Tupla

## 1. Sobre o exercício

Exercício desenvolvido durante o curso Python 3 — Mundo 3, ministrado pelo professor Gustavo Guanabara, do Curso em Vídeo.

Integra a Aula 16 — Tuplas e utiliza nomes e preços de referência da Cube Store SLZ para praticar a manipulação de dados heterogêneos e a formatação de saídas no terminal.

## 2. Enunciado

Desenvolver um programa que armazene nomes de produtos e seus respectivos preços em uma única tupla, organizados sequencialmente, e apresente uma listagem de preços em formato tabular.

## 3. Objetivos de aprendizagem

- Criar uma tupla com dados dos tipos `str` e `float`.
- Relacionar os índices pares aos nomes e os ímpares aos preços.
- Percorrer uma tupla utilizando estruturas de repetição.
- Aplicar alinhamento, preenchimento e formatação decimal com f-strings.
- Organizar informações comerciais de maneira legível.

## 4. Funcionalidades

| ID | Funcionalidade |
|---|---|
| RF-001 | Armazenar nomes e preços em uma única tupla |
| RF-002 | Percorrer os elementos da tupla |
| RF-003 | Exibir cada produto acompanhado de seu preço |
| RF-004 | Apresentar os preços com duas casas decimais |
| RF-005 | Organizar a saída com alinhamento e preenchimento |

Os dados de referência utilizados são:

| Produto | Preço de referência (R$) |
|---|---:|
| Moyu 3x3 iniciante | 28,00 |
| Moyu Meilong V2 Magnético | 60,00 |
| RS3M V5 Dual Ajust | 85,00 |
| Moyu 5x5 Magnético | 170,00 |

## 5. Conceitos aplicados

| Conceito | Aplicação |
|---|---|
| Tupla | Armazenamento sequencial de nomes e preços |
| Indexação | Acesso aos elementos da tupla |
| `len()` | Determinação da quantidade de elementos |
| `range()` | Geração dos índices da tupla |
| `for` | Percurso dos índices |
| Operador `%` | Identificação dos índices pares e ímpares |
| `if/else` | Distinção entre nomes e preços |
| F-strings | Formatação e alinhamento dos dados |
| `end=''` | Continuidade da impressão na mesma linha |

## 6. Estratégia de implementação

A tupla `produtos` armazena cada nome seguido de seu respectivo preço. A função `len()` fornece o tamanho da tupla e `range()` gera os índices percorridos pelo laço `for`.

A condição `pos % 2 == 0` identifica os índices pares, que contêm os nomes. Esses elementos são exibidos com a formatação `.<30`, alinhados à esquerda em um campo de largura mínima 30 e preenchidos com pontos. O argumento `end=''` mantém a impressão na mesma linha.

Os índices ímpares contêm os preços, formatados com `>7.2f`, símbolo monetário e duas casas decimais. O título é centralizado com `^40`.

## 7. Fluxo de execução

1. Criar a tupla com nomes e preços intercalados.
2. Exibir o cabeçalho e o título centralizado.
3. Percorrer os índices da tupla.
4. Exibir o nome quando o índice for par.
5. Exibir o preço correspondente quando o índice for ímpar.
6. Exibir o separador final.
7. Encerrar o programa.

## 8. Estrutura do exercício

```text
Exercicio_76_Lista_de_Precos_com_Tupla/
├── ex05.py
└── README.md
```

| Arquivo | Descrição |
|---|---|
| `ex05.py` | Código-fonte comentado da versão definitiva |
| `README.md` | Documentação técnica do exercício |

## 9. Como executar

Pré-requisito: Python 3 instalado. Não são necessárias bibliotecas externas.

Acesse a pasta do exercício pelo terminal e execute:

```bash
python ex05.py
```

Em ambientes Linux que utilizam o comando `python3`:

```bash
python3 ex05.py
```

## 10. Exemplo de execução

```text
----------------------------------------
    LISTA DE PREÇOS - CUBE STORE SLZ
----------------------------------------
Moyu 3x3 iniciante............R$   28.00
Moyu Meilong V2 Magnético.....R$   60.00
RS3M V5 Dual Ajust............R$   85.00
Moyu 5x5 Magnético............R$  170.00
----------------------------------------
```

## 11. Testes funcionais

Três testes funcionais foram executados pelo autor e avaliados durante a mentoria DevJourney em 23/12/2026. Os dados alternativos foram utilizados temporariamente para testes e os preços de referência foram mantidos na versão definitiva.

| ID | Cenário | Resultado observado | Situação |
|---|---|---|---|
| TF-001 | Quatro produtos com preços originais | Todos os produtos e preços exibidos corretamente | Aprovado |
| TF-002 | Preços 28.90, 60.50, 85.99 e 170.05 | Centavos e alinhamento preservados | Aprovado |
| TF-003 | Três produtos com preços 0.00, 9.99 e 9999.99 | Quantidade variável, zero e limite do campo de sete caracteres validados | Aprovado |

- Testes realizados pelo autor: 3 de 3 aprovados (100%).
- Revalidação do código comentado: 3 de 3 cenários aprovados no Python 3.12.16.
- Todos os cinco requisitos funcionais atendidos.
- Nenhuma exceção durante as execuções testadas.

### Registro de defeitos e ajustes

Nenhum defeito funcional foi identificado. Durante a preparação da versão definitiva, foram realizados ajustes de estilo e apresentação.

| ID | Ocorrência | Ajuste | Situação |
|---|---|---|---|
| STYLE-001 | Separador com 40 caracteres e linhas dos produtos com 39 | Espaço após o símbolo R$, uniformizando as linhas dos cenários testados | Ajustado |
| STYLE-002 | Argumento inicial redundante em `range()` e espaçamento inconsistente | Simplificação do `range()` e padronização do espaçamento | Ajustado |

## 12. Avaliação técnica

| Etapa | Nota |
|---|---:|
| Desafio de aquecimento | 10,0/10 |
| Implementação autônoma inicial | 10,0/10 |
| Avaliação técnica definitiva | 10,0/10 |

| Critério | Nota obtida | Nota máxima |
|---|---:|---:|
| Atendimento aos requisitos | 3,0 | 3,0 |
| Lógica de programação | 2,0 | 2,0 |
| Aplicação dos conceitos de tuplas | 2,0 | 2,0 |
| Organização e legibilidade | 2,0 | 2,0 |
| Formatação e apresentação | 1,0 | 1,0 |
| **Total** | **10,0** | **10,0** |

A implementação autônoma foi aprovada na primeira revisão. Não houve necessidade de recuperação. Os comentários e ajustes de estilo foram preparados com auxílio do mentor, preservando a estratégia algorítmica do autor.

## 13. Versionamento

### Versão 1.0 — Implementação definitiva

Arquivo: `ex05.py`.

A versão contém a solução original, os comentários técnicos e ajustes de apresentação. Não foram necessárias versões funcionais adicionais.

O número 076 identifica o exercício original do Curso em Vídeo. A numeração local 05 corresponde ao quinto exercício do conteúdo de Tuplas neste repositório.

## 14. Limitações e possibilidades de evolução

Os dados são estáticos e os pares de nome e preço devem estar organizados corretamente na tupla. Não há cadastro interativo, persistência de dados ou atualização automática dos preços.

As larguras de formatação são mínimas. Nomes com mais de 30 caracteres ou preços formatados com mais de sete caracteres podem ultrapassar os campos previstos. A saída utiliza ponto como separador decimal, conforme a formatação didática do Python.

Possíveis evoluções incluem cadastro de produtos, validação dos dados, alinhamento baseado no conteúdo e utilização de `Decimal` em operações monetárias reais. Essas funcionalidades não integram o escopo atual.

## 15. Aprendizados consolidados

O exercício consolidou a manipulação de tuplas heterogêneas, a relação entre índices e tipos de dados e o uso de f-strings para apresentação organizada de informações.

Também permitiu aplicar conceitos de repetição e condicionais do Mundo 2 e desenvolver uma base para futuras funcionalidades de catálogo e consulta de produtos do Projeto Autoral 09 — Cube Store SLZ.

## 16. Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Git e GitHub
- GitHub Desktop
- Markdown

## 17. Referências

- [Curso em Vídeo](https://www.cursoemvideo.com/) — Python 3, Mundo 3, Aula 16, Exercício 076.
- [Documentação oficial do Python — Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html).
- [Documentação oficial do Python — Controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html).
- [Documentação oficial do Python — Entrada e saída](https://docs.python.org/pt-br/3/tutorial/inputoutput.html).
- [PEP 8 — Guia de estilo para código Python](https://peps.python.org/pep-0008/).

## 18. Autor

**Alexsandro Ferreira**

Estudante de Engenharia de Software e professor.

Exercício desenvolvido como parte do processo de formação em programação e desenvolvimento de software — DevJourney.

[Meu GitHub](https://github.com/Alexsandrocf82)