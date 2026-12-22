# Exercício 075 — Análise de Dados em uma Tupla

## 1. Sobre o exercício

Exercício desenvolvido durante o curso Python 3 — Mundo 3, ministrado pelo professor Gustavo Guanabara, do Curso em Vídeo.

Integra a Aula 16 — Tuplas e trabalha a análise de dados armazenados em uma estrutura imutável, combinando métodos de consulta, condicionais e laços de repetição.

## 2. Enunciado

Ler quatro valores inteiros pelo teclado, armazená-los em uma tupla e apresentar:

- A) Quantas vezes o número 9 apareceu.
- B) Em que posição foi digitado o primeiro número 3, caso exista.
- C) Quais foram os números pares digitados.

Como melhoria complementar, o programa informa quando nenhum número par foi digitado.

## 3. Objetivos de aprendizagem

- Criar uma tupla a partir de entradas do usuário.
- Contar ocorrências e localizar elementos em uma tupla.
- Diferenciar índices de posições ordinais.
- Percorrer uma tupla e selecionar elementos por meio de condições.
- Aplicar contadores e identificar a ausência de elementos que atendam a uma condição.

## 4. Funcionalidades

- Leitura e armazenamento de quatro números inteiros.
- Exibição dos valores digitados na ordem de entrada.
- Contagem das ocorrências do número 9.
- Identificação da primeira posição do número 3 ou informação de sua ausência.
- Exibição dos números pares na ordem em que foram digitados.
- Mensagem específica quando nenhum número par é encontrado.

## 5. Conceitos aplicados

| Conceito | Aplicação |
|---|---|
| Tupla | Armazenamento imutável dos quatro números |
| `input()` e `int()` | Leitura e conversão das entradas para inteiros |
| `count()` | Contagem das ocorrências do número 9 |
| `in` | Verificação da presença do número 3 |
| `index()` | Localização da primeira ocorrência do número 3 |
| `if/else` | Tratamento das condições e da ausência de elementos |
| `for` | Percurso dos elementos da tupla |
| Operador `%` | Identificação dos números pares |
| Contador | Controle da quantidade de números pares encontrados |
| F-strings | Formatação das mensagens de saída |

## 6. Estratégia de implementação

A tupla `numeros` armazena quatro valores inteiros fornecidos pelo usuário. O método `count(9)` contabiliza as ocorrências do número 9.

O operador `in` verifica se o número 3 existe na tupla antes da chamada ao método `index(3)`, evitando uma exceção por elemento ausente. A expressão `numeros.index(3) + 1` converte o índice em posição ordinal.

Um laço `for` percorre a tupla e identifica os números pares com a condição `n % 2 == 0`. Cada valor par é exibido e incrementa o contador `pares`.

Após o término do laço, a condição `pares == 0` verifica se nenhum valor par foi encontrado, garantindo que a mensagem de ausência seja exibida somente uma vez.

## 7. Fluxo de execução

1. Solicitar quatro números inteiros.
2. Armazenar os valores em uma tupla e exibi-la.
3. Contar as ocorrências do número 9.
4. Verificar se o número 3 está presente.
5. Exibir a primeira posição do número 3 ou informar sua ausência.
6. Inicializar o contador de números pares.
7. Percorrer a tupla, exibir os pares e atualizar o contador.
8. Informar a ausência de pares, caso o contador permaneça em zero.
9. Encerrar o programa.

## 8. Estrutura do exercício

```text
Exercicio_75_Analise_de_Dados_em_uma_Tupla/
├── ex04.py
└── README.md
```

| Arquivo | Descrição |
|---|---|
| `ex04.py` | Código-fonte comentado da versão definitiva |
| `README.md` | Documentação técnica do exercício |

## 9. Como executar

Pré-requisito: Python 3 instalado. O programa não utiliza bibliotecas externas.

Acesse a pasta do exercício pelo terminal e execute:

```bash
python ex04.py
```

Em ambientes Linux que utilizam o comando `python3`:

```bash
python3 ex04.py
```

## 10. Exemplo de execução

```text
Digite um número: 9
Digite outro número: 3
Digite mais um número: 9
Digite o último número: 4
Você digitou os valores (9, 3, 9, 4)
O valor 9 apareceu 2 vezes.
O valor 3 apareceu na 2ª posição.
Os valores pares digitados foram: 4
```

## 11. Testes funcionais

Os cinco testes funcionais foram executados pelo autor e avaliados durante a mentoria DevJourney em 22/12/2026.

| ID | Entradas | Resultado observado | Situação |
|---|---|---|---|
| TF-001 | (9, 3, 9, 4) | Dois números 9; primeiro 3 na 2ª posição; par: 4 | Aprovado |
| TF-002 | (8, 3, 3, 6) | Nenhum 9; primeiro 3 na 2ª posição; pares: 8 e 6 | Aprovado |
| TF-003 | (2, 4, 6, 8) | Ausência de 9 e 3; todos os valores pares | Aprovado |
| TF-004 | (9, 9, 9, 9) | Quatro números 9; ausência de 3 e de pares; mensagem única | Aprovado |
| TF-005 | (-2, 0, -9, 3) | Nenhum 9; 3 na 4ª posição; pares: -2 e 0 | Aprovado |

- Resultado dos testes do autor: 5 de 5 aprovados (100%).
- Revalidação do código comentado no interpretador Python: os mesmos cinco testes e dois cenários complementares, totalizando 7 de 7 aprovados.
- Cenários complementares: (1, 3, 5, 7) e (9, 2, 4, 3).
- Exceções na revalidação: nenhuma.
- Resultado da revalidação do BUG-001: aprovado.

### Registro de defeitos e correções

| ID | Ocorrência | Correção | Situação |
|---|---|---|---|
| BUG-001 | Ausência de mensagem quando nenhum número par era digitado; na primeira tentativa de correção, a mensagem era exibida a cada valor ímpar | Contador de pares e verificação após o término do laço | Encerrado |
| STYLE-001 | Duplicação da mensagem de apresentação dos números pares durante a revisão | Remoção da instrução redundante | Corrigido |

## 12. Avaliação técnica

| Etapa | Nota |
|---|---:|
| Implementação autônoma inicial | 9,5/10 |
| Primeira tentativa de correção | 9,0/10 |
| Segunda tentativa de correção | 9,8/10 |
| Implementação definitiva | 10,0/10 |

### Critérios da avaliação definitiva

| Critério | Nota obtida | Nota máxima |
|---|---:|---:|
| Atendimento aos requisitos | 3,0 | 3,0 |
| Lógica de programação | 2,0 | 2,0 |
| Aplicação dos conceitos de tuplas | 2,0 | 2,0 |
| Organização e legibilidade | 2,0 | 2,0 |
| Tratamento dos cenários previstos | 1,0 | 1,0 |
| **Total** | **10,0** | **10,0** |

Situação: implementação aprovada nos requisitos estabelecidos. A solução lógica foi desenvolvida pelo autor, com orientação conceitual na etapa de recuperação. A padronização e os comentários do código definitivo foram realizados com auxílio do mentor.

## 13. Versionamento

### Versão 1.0 — Implementação definitiva

Arquivo: `ex04.py`.

A versão reúne as correções funcionais, os ajustes de formatação e os comentários técnicos, preservando a estratégia desenvolvida pelo autor. Não foram necessárias versões adicionais.

O número 075 identifica o exercício original do Curso em Vídeo. A numeração local 04 corresponde ao quarto exercício do conteúdo de Tuplas neste repositório.

## 14. Limitações e possibilidades de evolução

O programa recebe exatamente quatro valores e pressupõe que sejam inteiros válidos. Entradas não inteiras podem gerar uma exceção `ValueError`, pois o tratamento desse tipo de entrada está fora do escopo da versão atual.

Possíveis evoluções incluem validação de entradas, quantidade variável de dados e apresentação de estatísticas complementares. Essas funcionalidades não fazem parte dos requisitos desta versão.

## 15. Aprendizados consolidados

O exercício consolidou a criação de tuplas a partir de entradas, o uso dos métodos `count()` e `index()`, a busca segura com o operador `in` e a seleção de números pares com estruturas condicionais e de repetição.

A correção do BUG-001 reforçou a diferença entre verificar uma condição durante o percurso dos elementos e avaliar o resultado global após o encerramento do laço.

Também foram desenvolvidas competências de revisão de código, identificação e correção de defeitos, testes funcionais e de regressão, e documentação técnica.

## 16. Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Git e GitHub
- GitHub Desktop
- Markdown

## 17. Referências

- [Curso em Vídeo](https://www.cursoemvideo.com/) — Python 3, Mundo 3, Aula 16, Exercício 075.
- [Documentação oficial do Python — Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html).
- [Documentação oficial do Python — Controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html).
- [PEP 8 — Guia de estilo para código Python](https://peps.python.org/pep-0008/).

## 18. Autor

**Alexsandro Ferreira**

Estudante de Engenharia de Software e professor.

Exercício desenvolvido como parte do processo de formação em programação e desenvolvimento de software — DevJourney.

[Meu GitHub](https://github.com/Alexsandrocf82)