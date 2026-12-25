# Trilha dos cadernos

Página de entrada dos quatro cadernos de estudo em Java, publicada em https://flaviolovatti.github.io/.

| Caderno | O que trata | Exemplos |
|---|---|---|
| [design-pattern-learning](https://github.com/flaviolovatti/design-pattern-learning) | Dentro de um processo: GoF, SOLID, idiomas, patterns de arquitetura e de concorrência | 57 |
| [api-design-learning](https://github.com/flaviolovatti/api-design-learning) | O contrato visto de fora: REST, gRPC e Protobuf, GraphQL, erros e versionamento | 4 |
| [software-architecture-learning](https://github.com/flaviolovatti/software-architecture-learning) | As decisões e a estrutura de um sistema e dos times, testes e conectividade bancária | 31 |
| [system-design-learning](https://github.com/flaviolovatti/system-design-learning) | Entre máquinas e em escala, com 23 estudos de caso | 100 |

O `index.html` é curado à mão: a trilha em cinco altitudes, as duas trilhas paralelas (testes e conectividade bancária) e os temas que têm página em mais de um caderno. A lista completa de cada caderno fica no índice dele.

## Conferindo os links

```bash
python3 scripts/check_links.py           # pede cada endereço pela rede, como o CI
python3 scripts/check_links.py --local   # procura cada página nos cadernos clonados ao lado
```

O CI roda a cada push e toda segunda-feira, porque um caderno pode renomear uma página sem mexer aqui.
