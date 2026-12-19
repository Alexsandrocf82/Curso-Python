# Exercício 074 — Maior e menor valores em Tupla

## 1. Sobre o exercício

Exercício desenvolvido durante o curso Python 3 — Mundo 3, 
ministrado pelo professor Gustavo Guanabara, do Curso em Vídeo.

Integra a Aula 16 — Tuplas e explora a geração de números 
aleatórios, o armazenamento em tupla e a identificação de seus 
valores extremos.

## 2. Enunciado

Desenvolver um programa que gere cinco números aleatórios, 
armazene-os em uma tupla e apresente:

- A) Os cinco números sorteados.
- B) O maior valor da tupla.
- C) O menor valor da tupla.

Nesta implementação, foi adotado o intervalo de 1 a 10, inclusive, 
como escolha didática. Os valores podem se repetir.

## 3. Objetivos de aprendizagem

- Gerar números inteiros aleatórios com a função `randint()`.
- Criar e percorrer tuplas.
- Integrar estruturas de repetição e funções nativas do Python.
- Identificar o maior e o menor elemento de uma sequência.
- Organizar a apresentação dos resultados no terminal.

## 4. Funcionalidades

- Geração automática de cinco números inteiros entre 1 e 10.
- Armazenamento dos valores em uma tupla.
- Exibição dos cinco números na ordem em que foram sorteados.
- Identificação e apresentação do maior e do menor valor.
- Execução sem necessidade de entrada de dados pelo usuário.

## 5. Conceitos aplicados

| Conceito | Aplicação |
|---|---|
| Módulo `random` | Geração de valores pseudoaleatórios |
| `randint(1, 10)` | Sorteio de inteiros, incluindo os dois limites |
| Tupla | Armazenamento imutável dos cinco números |
| `for` | Percorrimento dos elementos da tupla |
| `max()` | Identificação do maior valor |
| `min()` | Identificação do menor valor |
| F-strings | Formatação das mensagens e dos valores |
| `end` e `\n` | Controle de espaços e quebras de linha na saída |

## 6. Estratégia de implementação

A função `randint()` é importada do módulo `random` da biblioteca 
padrão do Python. A tupla `numeros` é criada com cinco chamadas a 
essa função, cada uma gerando um inteiro entre 1 e 10.

O laço `for` percorre a tupla, exibindo cada número precedido por 
um espaço. O parâmetro `end=''` evita a quebra de linha após 
cada impressão.

As funções `max(numeros)` e `min(numeros)` retornam, 
respectivamente, o maior e o menor valor, sem modificar a tupla.

## 7. Fluxo de execução

1. Importar a função `randint()`.
2. Sortear cinco números inteiros.
3. Armazenar os números em uma tupla.
4. Percorrer e exibir os cinco valores.
5. Identificar e apresentar o maior valor.
6. Identificar e apresentar o menor valor.
7. Encerrar o programa.

## 8. Estrutura do exercício

```text
Exercicio_74_Maior_e_Menor_Valores_em_Tupla/
├── ex03.py
└── README.md
```

| Arquivo | Descrição |
|---|---|
| `ex03.py` | Código-fonte comentado da versão definitiva |
| `README.md` | Documentação técnica do exercício |

## 9. Como executar

Pré-requisito: Python 3 instalado. O módulo `random` faz parte 
da biblioteca padrão, portanto não é necessário instalar 
dependências externas ou utilizar conexão com a internet.

Acesse a pasta do exercício pelo terminal e execute:

```bash
python ex03.py
```

Em ambientes Linux que utilizam o comando `python3`:

```bash
python3 ex03.py
```

## 10. Exemplo de execução

```text
Os valores sorteados foram: 5 8 1 4 9
O maior valor sorteado foi 9
O menor valor sorteado foi 1
```

Os números poderão variar a cada execução.

## 11. Testes funcionais

Os cinco testes foram realizados pelo aluno durante a mentoria 
DevJourney e avaliados com base nas saídas apresentadas no console.

| ID | Cenário | Números | Maior | Menor | Situação |
|---|---|---|---:|---:|---|
| TF-001 | Execução normal | 5, 8, 1, 4, 9 | 9 | 1 | Aprovado |
| TF-002 | Novo sorteio | 6, 4, 8, 1, 2 | 8 | 1 | Aprovado |
| TF-003 | Valores repetidos | 5, 8, 7, 4, 7 | 8 | 4 | Aprovado |
| TF-004 | Valores-limite | 1, 10, 8, 1, 6 | 10 | 1 | Aprovado |
| TF-005 | Todos os valores iguais | 5, 5, 5, 5, 5 | 5 | 5 | Aprovado |

- Resultado: 5 de 5 testes aprovados (100%).
- O TF-005 utilizou uma tupla fixa temporária para verificar o 
  processamento de valores iguais. O código definitivo utiliza 
  `randint()`.
- Validação complementar do código definitivo: 20 execuções 
  automatizadas aprovadas, verificando quantidade de elementos, 
  intervalo e resultados de maior e menor valor.

### Registro de defeitos e correções

| ID | Ocorrência | Situação |
|---|---|---|
| BUG-001 | Ausência da vírgula entre os argumentos do primeiro `print()` | Corrigido pelo aluno |
| BUG-002 | Ausência dos dois-pontos na instrução `for` | Corrigido com auxílio do mentor |
| BUG-003 | Ausência da vírgula entre os argumentos do `print()` dentro do laço | Corrigido pelo aluno |
| BUG-004 | Ausência de espaços entre os números exibidos | Corrigido com auxílio do mentor |

## 12. Avaliação técnica

| Etapa | Nota |
|---|---:|
| Code Review inicial | 8,5/10 |
| Revisão parcial realizada pelo aluno | 9,0/10 |
| Código final corrigido e validado | 10,0/10 |

A estratégia algorítmica foi desenvolvida autonomamente pelo 
aluno. A nota 9,0/10 refere-se à revisão parcial, ainda com 
pendências. A nota 10,0/10 corresponde à qualidade técnica do 
código final após as correções assistidas e a aprovação dos 
testes, não a uma implementação integralmente autônoma sem erros.

## 13. Versionamento

### Versão 1.0 — Implementação definitiva

Arquivo: `ex03.py`.

A versão reúne as correções sintáticas, os ajustes de 
apresentação e os comentários técnicos, preservando a lógica 
original desenvolvida pelo autor. Não foram necessárias versões 
adicionais.

O número 074 identifica o exercício original do Curso em Vídeo. 
A numeração local 03 corresponde ao terceiro exercício do 
conteúdo de Tuplas neste repositório.

## 14. Limitações e possibilidades de evolução

O programa trabalha com uma quantidade fixa de cinco números 
e intervalo fixo de 1 a 10. Os sorteios são pseudoaleatórios e 
podem gerar valores ou sequências repetidas.

Possíveis evoluções incluem a seleção da quantidade de números 
e do intervalo pelo usuário, além de outros cálculos estatísticos. 
Esses recursos não fazem parte do escopo da versão atual.

## 15. Aprendizados consolidados

O exercício consolidou a criação e o percorrimento de tuplas, 
a utilização de funções nativas e a geração de números aleatórios.

Também reforçou a importância da sintaxe, da formatação de saída, 
da simplicidade do código e de testes com valores repetidos, 
valores-limite e dados controlados.

## 16. Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Git e GitHub
- GitHub Desktop
- Markdown

## 17. Referências

- [Curso em Vídeo](https://www.cursoemvideo.com/) — Python 3, Mundo 3, Aula 16, Exercício 074.
- [Documentação oficial do Python — Módulo random](https://docs.python.org/pt-br/3/library/random.html).
- [Documentação oficial do Python — Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html).
- [Documentação oficial do Python — Funções embutidas](https://docs.python.org/pt-br/3/library/functions.html).
- [PEP 8 — Guia de estilo para código Python](https://peps.python.org/pep-0008/).

## 18. Autor

**Alexsandro Ferreira**

Estudante de Engenharia de Software e professor.

Exercício desenvolvido como parte do processo de formação em 
programação e desenvolvimento de software — DevJourney.

[Meu GitHub](https://github.com/Alexsandrocf82)