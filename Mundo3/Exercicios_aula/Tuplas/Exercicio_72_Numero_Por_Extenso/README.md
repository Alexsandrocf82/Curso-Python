
# Exercício 072 — Número por Extenso

## 1. Sobre o exercício

Exercício desenvolvido durante o curso Python 3 — Mundo 3, ministrado pelo professor Gustavo Guanabara, do Curso em Vídeo.

Integra a Aula 16 — Tuplas e trabalha a utilização de estruturas de dados imutáveis, a validação de entradas inteiras e a indexação direta de elementos.

## 2. Enunciado

Desenvolver um programa que contenha uma tupla com os números por extenso de zero a vinte, solicite ao usuário um número inteiro nesse intervalo e apresente sua representação por extenso.

## 3. Objetivos de aprendizagem

- Criar e organizar uma tupla.
- Compreender a relação entre valores numéricos e índices.
- Validar entradas utilizando comparações encadeadas.
- Integrar estruturas condicionais e de repetição.
- Desenvolver e testar um algoritmo de maneira autônoma.

## 4. Funcionalidades

- Solicitação de um número inteiro entre 0 e 20.
- Rejeição de números inteiros fora do intervalo permitido.
- Repetição da solicitação até receber um valor válido.
- Exibição do número informado por extenso.
- Encerramento após apresentar o resultado.

## 5. Conceitos aplicados

| Conceito | Aplicação |
|---|---|
| Tupla | Armazenamento dos 21 números por extenso |
| Indexação direta | Recuperação da palavra pelo índice correspondente |
| `input()` e `int()` | Leitura e conversão da entrada |
| `while True` | Repetição das solicitações |
| `if` | Verificação do intervalo permitido |
| `0 <= numero <= 20` | Comparação encadeada |
| `break` | Encerramento do laço após uma entrada válida |
| `f-strings` | Formatação da mensagem de saída |
| `end` em `print()` | Controle da quebra de linha |

## 6. Estratégia de implementação

A tupla `numero_extenso` armazena os números por extenso em ordem crescente, de zero a vinte. Dessa forma, cada índice coincide com o valor numérico correspondente.

A estrutura `while True` mantém a solicitação ativa até que o número informado satisfaça a condição:

```python
if 0 <= numero <= 20:
    break
```

Após o encerramento do laço, a expressão `numero_extenso[numero]` recupera diretamente a palavra correspondente, sem necessidade de percorrer a tupla.

## 7. Fluxo de execução

1. Criar a tupla com os 21 números por extenso.
2. Solicitar um número inteiro ao usuário.
3. Verificar se o valor está entre 0 e 20.
4. Se estiver fora do intervalo, informar o erro e solicitar novamente.
5. Se estiver dentro do intervalo, encerrar a repetição.
6. Acessar o elemento correspondente da tupla e exibir o resultado.
7. Encerrar o programa.

## 8. Estrutura do exercício

```text
Exercicio_72_Numero_Por_Extenso/
├── ex01.py
└── README.md
```

| Arquivo | Descrição |
|---|---|
| `ex01.py` | Código-fonte comentado da versão definitiva |
| `README.md` | Documentação técnica do exercício |

## 9. Como executar

Pré-requisito: Python 3 instalado. Não são necessárias bibliotecas externas.

Acesse a pasta do exercício pelo terminal e execute:

```bash
python ex01.py
```

Em ambientes Linux que utilizam o comando `python3`, execute:

```bash
python3 ex01.py
```

## 10. Exemplo de execução

### Entrada válida

```text
Digite um número entre 0 e 20: 7
Você digitou o número sete
```

### Entradas fora do intervalo

```text
Digite um número entre 0 e 20: -1
Tente novamente. Digite um número entre 0 e 20: 21
Tente novamente. Digite um número entre 0 e 20: 30
Tente novamente. Digite um número entre 0 e 20: 8
Você digitou o número oito
```

## 11. Testes funcionais

Testes manuais realizados pelo autor e avaliados durante a mentoria DevJourney.

| ID | Entradas | Resultado observado | Situação |
|---|---|---|---|
| TF-001 | 7 | Exibiu sete | Aprovado |
| TF-002 | 0 | Exibiu zero | Aprovado |
| TF-003 | 20 | Exibiu vinte | Aprovado |
| TF-004 | -5, 3 | Rejeitou -5 e exibiu três | Aprovado |
| TF-005 | 25, 10 | Rejeitou 25 e exibiu dez | Aprovado |
| TF-006 | -1, 21, 30, 8 | Rejeitou três entradas e exibiu oito | Aprovado |
| TF-007 | 14 | Exibiu quatorze após a correção do BUG-001 | Aprovado |
| TF-008 | Todos os inteiros de 0 a 20 | 21 correspondências corretas | Aprovado |

- Resultado: 8 de 8 cenários aprovados (100%).
- Cobertura do domínio válido: 21 de 21 valores (100%).
- Defeitos identificados: 1.
- Defeitos corrigidos e confirmados: 1.

### Registro de defeito — BUG-001

Durante a revisão de código, foi identificado um erro ortográfico no elemento de índice 14 (`quatrorze`). A grafia foi corrigida para `quatorze`, e o reteste de confirmação foi aprovado. A verificação integral da tupla também foi aprovada.

## 12. Avaliação técnica

| Etapa | Nota |
|---|---:|
| Pseudocódigo inicial | 7,0/10 |
| Pseudocódigo revisado | 10,0/10 |
| Code Review inicial | 9,5/10 |
| Versão definitiva | 10,0/10 |

Situação: implementação aprovada no escopo definido, com base nos resultados dos testes manuais informados pelo autor.

## 13. Versionamento

### Versão 1.0 — Implementação definitiva

Arquivo: `ex01.py`.

A versão contempla os requisitos do exercício original. A correção pontual do conteúdo da tupla foi incorporada à versão definitiva antes da publicação. Não foram desenvolvidas versões adicionais, pois os objetivos de aprendizagem foram atingidos.

O número 072 identifica o exercício original do Curso em Vídeo. A numeração local 01 corresponde ao primeiro exercício do conteúdo de Tuplas neste repositório.

## 14. Limitações e possibilidades de evolução

O programa pressupõe entradas inteiras. Letras, valores decimais e entradas vazias podem provocar uma exceção `ValueError`, pois não há tratamento de exceções nesta versão.

Possíveis evoluções incluem tratamento de entradas não inteiras e realização de múltiplas consultas sem reiniciar o programa. Essas funcionalidades não fazem parte do escopo atual.

## 15. Aprendizados consolidados

O exercício permitiu aplicar a indexação direta de tuplas, consolidar comparações encadeadas e integrar validação de intervalo com estruturas de repetição.

O processo de desenvolvimento também envolveu levantamento de requisitos, pseudocódigo, implementação autônoma, revisão de código, correção de defeito, testes de valor-limite, testes negativos e verificação exaustiva do domínio válido.

## 16. Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Git e GitHub
- GitHub Desktop
- Markdown

## 17. Referências

- [Curso em Vídeo](https://www.cursoemvideo.com/)
- [Documentação oficial do Python — Estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html)
- [Documentação oficial do Python — Controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- [PEP 8 — Guia de estilo para código Python](https://peps.python.org/pep-0008/)

## 18. Autor

**Alexsandro Ferreira**

Estudante de Engenharia de Software e professor.

Exercício desenvolvido como parte do processo de formação em programação e desenvolvimento de software — DevJourney.

[Meu GitHub](https://github.com/Alexsandrocf82)
