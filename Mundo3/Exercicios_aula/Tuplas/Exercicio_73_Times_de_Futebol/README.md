
# Exercício 073 — Tuplas com Times de Futebol

## 1. Sobre o exercício

Exercício desenvolvido durante o curso Python 3 — Mundo 3, ministrado pelo professor Gustavo Guanabara, do Curso em Vídeo.

Integra a Aula 16 — Tuplas e utiliza a classificação final do Campeonato Brasileiro Série A de 2026, após 38 rodadas, conforme a CBF. Os nomes dos clubes foram abreviados para fins didáticos. As 20 posições foram conferidas em 16/12/2026.

## 2. Enunciado

Criar uma tupla com os 20 times do Campeonato Brasileiro, em ordem de classificação, e apresentar:

- A) Os cinco primeiros colocados.
- B) Os quatro últimos colocados.
- C) Todos os times em ordem alfabética.
- D) A posição da Chapecoense na classificação.

## 3. Objetivos de aprendizagem

- Criar e organizar uma tupla de strings.
- Aplicar índices positivos e negativos.
- Integrar laços de repetição e funções nativas do Python.
- Ordenar elementos sem modificar a tupla original.
- Localizar elementos e converter índices em posições classificatórias.

## 4. Funcionalidades

- Armazenamento dos 20 clubes na ordem da classificação final de 2026.
- Exibição dos cinco primeiros colocados e suas posições.
- Exibição dos quatro últimos colocados e suas posições.
- Listagem dos 20 clubes em ordem alfabética.
- Identificação da posição da Chapecoense.
- Apresentação dos resultados em blocos separados.

## 5. Conceitos aplicados

| Conceito | Aplicação |
|---|---|
| Tupla | Armazenamento imutável da classificação |
| Indexação positiva | Acesso aos cinco primeiros clubes |
| Indexação negativa | Acesso aos quatro últimos clubes |
| `for` | Percurso dos elementos |
| `range()` | Geração dos índices utilizados nos laços |
| `len()` | Cálculo das posições a partir dos índices negativos |
| `sorted()` | Criação de uma lista ordenada sem alterar a tupla |
| `index()` | Localização da Chapecoense |
| F-strings | Formatação das posições e mensagens |

## 6. Estratégia de implementação

A tupla `classificacao` armazena os clubes na ordem oficial do campeonato. Os cinco primeiros são acessados por índices de 0 a 4, com `range(5)`. A posição real é obtida por `i + 1`.

Os quatro últimos são acessados por `range(-4, 0)`. A expressão `len(classificacao) + i + 1` converte o índice negativo em posição classificatória.

A função `sorted()` gera uma nova lista ordenada. Por fim, `classificacao.index("Chapecoense") + 1` determina a posição da Chapecoense na tupla original.

## 7. Fluxo de execução

1. Criar a tupla com os 20 clubes.
2. Exibir os cinco primeiros colocados.
3. Exibir os quatro últimos colocados.
4. Exibir todos os clubes em ordem alfabética.
5. Localizar a Chapecoense e exibir sua posição.
6. Encerrar o programa.

## 8. Estrutura do exercício

```text
Exercicio_73_Times_de_Futebol/
├── ex02.py
└── README.md
```

| Arquivo | Descrição |
|---|---|
| `ex02.py` | Código-fonte comentado da versão definitiva |
| `README.md` | Documentação técnica do exercício |

## 9. Como executar

Pré-requisito: Python 3 instalado. Não são necessárias bibliotecas externas nem conexão com a internet para executar o programa.

Acesse a pasta do exercício pelo terminal e execute:

```bash
python ex02.py
```

Em ambientes Linux que utilizam o comando `python3`:

```bash
python3 ex02.py
```

## 10. Exemplo de execução

```text
====================
Os cinco primeiros colocados são:
1º - Flamengo
2º - Palmeiras
3º - Cruzeiro
4º - Fluminense
5º - Bahia
====================
Os quatro últimos colocados são:
17º - Botafogo
18º - Internacional
19º - Remo
20º - Chapecoense
====================
Todos os times em ordem alfabética:
Athletico-PR
Atlético-MG
Bahia
Botafogo
Chapecoense
Corinthians
Coritiba
Cruzeiro
Flamengo
Fluminense
Grêmio
Internacional
Mirassol
Palmeiras
RB Bragantino
Remo
Santos
São Paulo
Vasco da Gama
Vitória
====================
A Chapecoense está na 20ª posição.
====================
```

## 11. Testes funcionais

Validação independente realizada durante a mentoria DevJourney em 16/12/2026, com execução do arquivo definitivo no Python 3.13.5 e verificações automatizadas dos resultados.

| ID | Teste | Resultado observado | Situação |
|---|---|---|---|
| TF-001 | Estrutura da tupla | 20 elementos distintos | Aprovado |
| TF-002 | Cinco primeiros colocados | Posições 1 a 5 corretas | Aprovado |
| TF-003 | Quatro últimos colocados | Posições 17 a 20 corretas | Aprovado |
| TF-004 | Ordenação dos clubes | 20 nomes ordenados por `sorted()` | Aprovado |
| TF-005 | Localização da Chapecoense | 20ª posição | Aprovado |
| TF-006 | Preservação da classificação | Tupla original inalterada | Aprovado |

- Resultado: 6 de 6 verificações aprovadas (100%).
- Código de saída do processo: 0.
- Exceções durante a execução: nenhuma.
- Conferência complementar da fonte: 20 de 20 posições compatíveis com a CBF, consideradas as abreviações dos nomes.

### Registro de defeitos e correções

| ID | Ocorrência | Situação |
|---|---|---|
| BUG-001 | Grafia de Corinthians, Coritiba e Vitória | Corrigido |
| BUG-002 | Palavra "quantro" na mensagem de saída | Corrigido |
| BUG-003 | Grafia incorreta de Chapecoense na revisão | Corrigido |
| BUG-004 | Instrução final incompleta no código enviado | Corrigido no reenvio |
| STYLE-001 | Linhas extensas e espaçamento inconsistente | Ajustado com auxílio do mentor |

## 12. Avaliação técnica

| Etapa | Nota |
|---|---:|
| Code Review inicial | 9,0/10 |
| Implementação corrigida pelo aluno | 9,5/10 |
| Código padronizado com auxílio do mentor | 10,0/10 |

Situação: implementação aprovada, com todos os requisitos funcionais atendidos. A nota individual do aluno permanece registrada em 9,5/10; a nota 10,0/10 refere-se ao código final após a padronização assistida.

## 13. Versionamento

### Versão 1.0 — Implementação definitiva

Arquivo: `ex02.py`.

A versão reúne as correções pontuais, os ajustes de formatação e os comentários técnicos, preservando a estratégia algorítmica desenvolvida autonomamente pelo autor. Não foram necessárias versões adicionais.

O número 073 identifica o exercício original do Curso em Vídeo. A numeração local 02 corresponde ao segundo exercício do conteúdo de Tuplas neste repositório.

## 14. Limitações e possibilidades de evolução

A classificação é estática e corresponde à temporada de 2026. O programa não consulta dados esportivos em tempo real. A ordenação utiliza a comparação padrão de strings do Python, sem regras específicas de localização linguística.

Possíveis evoluções incluem consultas interativas, seleção de outras temporadas e obtenção de dados por fontes externas. Essas funcionalidades não fazem parte do escopo atual.

## 15. Aprendizados consolidados

O exercício consolidou a criação e a indexação de tuplas, a utilização de índices negativos, a conversão de índices em posições e a ordenação sem modificação da estrutura original.

Também permitiu integrar conhecimentos de estruturas de repetição do Mundo 2 aos conteúdos do Mundo 3, além de desenvolver hábitos de revisão de código, qualidade dos dados, testes funcionais e documentação técnica.

## 16. Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Git e GitHub
- GitHub Desktop
- Markdown

## 17. Referências

- [Curso em Vídeo](https://www.cursoemvideo.com/) — Python 3, Mundo 3, Aula 16, Exercício 073.
- [Documentação oficial do Python — Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html).
- [Documentação oficial do Python — Controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html).
- [PEP 8 — Guia de estilo para código Python](https://peps.python.org/pep-0008/).
- [Confederação Brasileira de Futebol (CBF) — Campeonato Brasileiro Série A 2026](https://www.cbf.com.br/futebol-brasileiro/tabelas/campeonato-brasileiro/serie-a/2026?documento=Documentos+Gerais). Classificação final, após 38 rodadas. Conferência em 16/12/2026.

## 18. Autor

**Alexsandro Ferreira**

Estudante de Engenharia de Software e professor.

Exercício desenvolvido como parte do processo de formação em programação e desenvolvimento de software — DevJourney.

[Meu GitHub](https://github.com/Alexsandrocf82)
