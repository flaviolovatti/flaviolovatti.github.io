# Trilha dos cadernos

Página de entrada dos catorze cadernos de estudo, treze em Java e um em outras linguagens, publicada em https://flaviolovatti.github.io/.

| Caderno | O que trata | Exemplos |
|---|---|---|
| [design-pattern-learning](https://github.com/flaviolovatti/design-pattern-learning) | Padrões dentro de um processo: GoF, padrões de aplicação do Fowler, princípios, idiomas, concorrência local, cliente de API e UI | 57 |
| [api-design-learning](https://github.com/flaviolovatti/api-design-learning) | O contrato de uma API visto de fora: recursos, formatos, semântica HTTP, gRPC e GraphQL, erros, evolução e tempo real | 6 |
| [software-architecture-learning](https://github.com/flaviolovatti/software-architecture-learning) | Decisões e estrutura de um sistema e dos times: estilos, DDD, migração, testes, registros de decisão e conectividade bancária | 31 |
| [system-design-learning](https://github.com/flaviolovatti/system-design-learning) | O que acontece entre várias máquinas e em escala: dados, consistência, tráfego, observabilidade e 23 estudos de caso | 100 |
| [security-learning](https://github.com/flaviolovatti/security-learning) | O que pode dar errado de propósito: identidade e tokens, identidade de workload, chaves e segredos, ameaças e cadeia de suprimentos | 7 |
| [modern-java-learning](https://github.com/flaviolovatti/modern-java-learning) | O que a JVM faz por baixo do código: threads, medição, coleta de lixo, startup e acesso nativo, no JDK 25 | 6 |
| [polyglot-learning](https://github.com/flaviolovatti/polyglot-learning) | O que muda quando o runtime ou o sistema de tipos é outro, em Go, Rust, Kotlin, TypeScript e Python, sempre em contraste com a JVM | 5 |
| [ai-engineering-learning](https://github.com/flaviolovatti/ai-engineering-learning) | O que muda quando uma peça do sistema é um modelo de linguagem: saída que varia, custo por token, texto que vira instrução, ferramentas e avaliação | 8 |
| [postmortem-learning](https://github.com/flaviolovatti/postmortem-learning) | Incidentes públicos lidos como post-mortem: linha do tempo, fatores contribuintes, o que a recuperação precisou e qual ação corretiva encurta cada fase | 8 |

### Cadernos por tema

Os cadernos grandes estão sendo divididos em cadernos menores, um por tema, com os exemplos em níveis na ordem de estudo, metas por nível ("ao terminar você sabe") e uma marca de estudado guardada no navegador. As páginas vêm dos cadernos acima, por isso o total do cabeçalho do `index.html` não as conta de novo.

| Caderno | O que trata | Exemplos |
|---|---|---|
| [arquitetura-de-aplicacao](https://github.com/flaviolovatti/arquitetura-de-aplicacao) | Como organizar o código de uma aplicação em quatro níveis: fronteiras da aplicação, persistência sem vazar, dependências para dentro e a forma do projeto inteiro | 10 |
| [apis](https://github.com/flaviolovatti/apis) | O contrato de uma API visto de fora em três níveis: estilos de contrato (REST, gRPC, GraphQL e tempo real), evoluir sem quebrar e o gateway na frente de muitas APIs | 8 |
| [processamento-de-dados](https://github.com/flaviolovatti/processamento-de-dados) | O que acontece com os dados depois que a aplicação grava, em três níveis: processamento em lote, dados para análise e dados em movimento | 6 |
| [modelagem-de-dominio](https://github.com/flaviolovatti/modelagem-de-dominio) | Como o código passa a falar a língua do negócio, em três níveis: dentro do agregado, em volta do agregado e entre contextos | 9 |
| [evolucao-arquitetural](https://github.com/flaviolovatti/evolucao-arquitetural) | Como uma arquitetura muda sem se perder, em três níveis: decidir e documentar, proteger a arquitetura e trocar sem parar | 9 |

O `index.html` é curado à mão: a trilha em cinco altitudes, as sete trilhas paralelas (testes, conectividade bancária, segurança, JVM, fora da JVM, com um modelo e num incidente) e os temas que têm página em mais de um caderno. A lista completa de cada caderno fica no índice dele, e cada lista de atalhos que não traz tudo termina num link "… no índice".

Nos atalhos, o rótulo é um nome curto. Na tabela de pontes, é "NN · título do Launcher" (no polyglot-learning, o título do `examples.tsv`). Quando a mesma página aparece em mais de uma linha, o aspecto que justifica a linha vai embaixo, em `<span class="facet">`.

## Conferindo os links

```bash
python3 scripts/check_links.py           # pede cada endereço pela rede, como o CI
python3 scripts/check_links.py --local   # procura cada página nos cadernos clonados ao lado
```

Nos dois modos, o número de cada atalho e de cada ponte tem de ser o do arquivo de destino (`NN-nome.html`). O `--local` também lê o `Launcher` de cada caderno (ou o `examples.tsv`, no polyglot-learning) e confere o título de cada ponte, a contagem de cada cartão e o total do cabeçalho.

O CI roda o modo pela rede a cada push e toda segunda-feira, porque um caderno pode renomear uma página sem mexer aqui. Os títulos e as contagens só são conferidos no `--local`, que precisa dos cadernos clonados ao lado.

## Scripts compartilhados

Os treze cadernos em Java usam o mesmo `scripts/check_docs.py` (a configuração de cada caderno fica dentro dele, escolhida pelo pacote do `Launcher`) e o mesmo `scripts/run_all.sh`. A fonte é `shared/`, aqui. Cada caderno guarda a própria cópia, para que clonar e rodar continue funcionando sem rede e sem este repositório.

```bash
python3 scripts/sync_shared.py            # compara shared/ com os cadernos clonados ao lado
python3 scripts/sync_shared.py --write    # copia shared/ por cima das cópias que divergem
python3 scripts/sync_shared.py --remote   # compara com o main de cada caderno no GitHub, como o CI
```

Para mudar um desses scripts, edite em `shared/`, rode `--write` e faça o commit em cada caderno. O CI daqui roda o `--remote` junto com os links, então uma cópia editada direto num caderno aparece na segunda-feira seguinte. O polyglot-learning tem o próprio gerador e fica de fora.

A classe `Checks`, que as demos usam para conferir o que afirmam, não entra aqui: tem o pacote de cada caderno e duas formas. Em `api-design-learning`, `security-learning`, `system-design-learning`, `design-pattern-learning` e `software-architecture-learning`, `that` e `equal` falham em silêncio, sem mudar o que a demo imprime. Em `modern-java-learning`, `claim` e `finish` imprimem um veredicto por afirmação, porque ali os números dependem da máquina. Um caderno novo copia a forma que serve e ajusta o pacote.

## Versão do JDK

| JDK | Cadernos | Por quê |
|---|---|---|
| 25 ou mais recente | design-pattern, software-architecture, system-design, api-design, security, ai-engineering, postmortem | Versão LTS de referência da trilha. Os cinco primeiros nasceram no 21 e subiram para o 25 em dez/2026, para alinhar a trilha. |
| exatamente 25 | modern-java | Usa recursos em preview (`--enable-preview`); uma classe compilada assim só roda na mesma versão. |
| — | polyglot | O lado Kotlin compila para a JVM 25; as outras linguagens têm a própria toolchain. |

A trilha sobe de versão junto, de LTS em LTS, e a mudança vale para o caderno inteiro (`pom.xml`, CI, README e as páginas que falam do que é final ou preview). O modern-java é a exceção: acompanha a versão que tem o recurso que cada página mostra.
