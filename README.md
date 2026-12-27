# Trilha dos cadernos

Página de entrada dos oito cadernos de estudo, sete em Java e um em outras linguagens, publicada em https://flaviolovatti.github.io/.

| Caderno | O que trata | Exemplos |
|---|---|---|
| [design-pattern-learning](https://github.com/flaviolovatti/design-pattern-learning) | Padrões dentro de um processo: GoF, padrões de aplicação do Fowler, princípios, idiomas, concorrência local, cliente de API e UI | 57 |
| [api-design-learning](https://github.com/flaviolovatti/api-design-learning) | O contrato de uma API visto de fora: recursos, formatos, semântica HTTP, gRPC e GraphQL, erros e evolução | 4 |
| [software-architecture-learning](https://github.com/flaviolovatti/software-architecture-learning) | Decisões e estrutura de um sistema e dos times: estilos, DDD, migração, testes, registros de decisão e conectividade bancária | 31 |
| [system-design-learning](https://github.com/flaviolovatti/system-design-learning) | O que acontece entre várias máquinas e em escala: dados, consistência, tráfego, observabilidade e 23 estudos de caso | 100 |
| [security-learning](https://github.com/flaviolovatti/security-learning) | O que pode dar errado de propósito: identidade e tokens, identidade de workload, chaves e segredos, ameaças e cadeia de suprimentos | 6 |
| [modern-java-learning](https://github.com/flaviolovatti/modern-java-learning) | O que a JVM faz por baixo do código: threads, medição, coleta de lixo, startup e acesso nativo, no JDK 25 | 6 |
| [polyglot-learning](https://github.com/flaviolovatti/polyglot-learning) | O que muda quando o runtime ou o sistema de tipos é outro, em Go, Rust, Kotlin, TypeScript e Python, sempre em contraste com a JVM | 5 |
| [ai-engineering-learning](https://github.com/flaviolovatti/ai-engineering-learning) | O que muda quando uma peça do sistema é um modelo de linguagem: saída que varia, custo por token, texto que vira instrução, ferramentas e avaliação | 8 |

O `index.html` é curado à mão: a trilha em cinco altitudes, as seis trilhas paralelas (testes, conectividade bancária, segurança, JVM, fora da JVM e com um modelo) e os temas que têm página em mais de um caderno. A lista completa de cada caderno fica no índice dele, e cada lista de atalhos que não traz tudo termina num link "… no índice".

Nos atalhos, o rótulo é um nome curto. Na tabela de pontes, é "NN · título do Launcher" (no polyglot-learning, o título do `examples.tsv`). Quando a mesma página aparece em mais de uma linha, o aspecto que justifica a linha vai embaixo, em `<span class="facet">`.

## Conferindo os links

```bash
python3 scripts/check_links.py           # pede cada endereço pela rede, como o CI
python3 scripts/check_links.py --local   # procura cada página nos cadernos clonados ao lado
```

Nos dois modos, o número de cada atalho e de cada ponte tem de ser o do arquivo de destino (`NN-nome.html`). O `--local` também lê o `Launcher` de cada caderno (ou o `examples.tsv`, no polyglot-learning) e confere o título de cada ponte, a contagem de cada cartão e o total do cabeçalho.

O CI roda o modo pela rede a cada push e toda segunda-feira, porque um caderno pode renomear uma página sem mexer aqui. Os títulos e as contagens só são conferidos no `--local`, que precisa dos cadernos clonados ao lado.
