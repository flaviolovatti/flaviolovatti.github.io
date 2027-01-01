# Trilha dos cadernos

Página de entrada dos vinte e um cadernos de estudo, vinte em Java e um em outras linguagens, publicada em https://flaviolovatti.github.io/. Cada caderno em Java trata um tema, com os exemplos em níveis na ordem de estudo, metas por nível ("ao terminar você sabe") e uma marca de estudado guardada no navegador.

| Caderno | O que trata | Exemplos |
|---|---|---|
| [arquitetura-de-aplicacao](https://github.com/flaviolovatti/arquitetura-de-aplicacao) | Como organizar o código de uma aplicação em quatro níveis: fronteiras da aplicação, persistência sem vazar, dependências para dentro e a forma do projeto inteiro | 10 |
| [apis](https://github.com/flaviolovatti/apis) | O contrato de uma API visto de fora em três níveis: estilos de contrato (REST, gRPC, GraphQL e tempo real), evoluir sem quebrar e o gateway na frente de muitas APIs | 8 |
| [processamento-de-dados](https://github.com/flaviolovatti/processamento-de-dados) | O que acontece com os dados depois que a aplicação grava, em três níveis: processamento em lote, dados para análise e dados em movimento | 6 |
| [modelagem-de-dominio](https://github.com/flaviolovatti/modelagem-de-dominio) | Como o código passa a falar a língua do negócio, em três níveis: dentro do agregado, em volta do agregado e entre contextos | 9 |
| [evolucao-arquitetural](https://github.com/flaviolovatti/evolucao-arquitetural) | Como uma arquitetura muda sem se perder, em três níveis: decidir e documentar, proteger a arquitetura e trocar sem parar | 9 |
| [armazenamento](https://github.com/flaviolovatti/armazenamento) | Como o dado fica guardado, em quatro níveis: o motor de armazenamento, transações e consultas, estruturas probabilísticas e guardar em escala sem perder nada | 12 |
| [replicacao-e-particionamento](https://github.com/flaviolovatti/replicacao-e-particionamento) | O mesmo dado em muitas máquinas, em três níveis: dividir as chaves, copiar cada pedaço e manter as cópias iguais | 10 |
| [consenso-e-coordenacao](https://github.com/flaviolovatti/consenso-e-coordenacao) | Máquinas que concordam apesar de falhas, em três níveis: tempo e consistência, consenso e coordenação na prática | 9 |
| [trafego-e-cache](https://github.com/flaviolovatti/trafego-e-cache) | O caminho da requisição até o dado, em três níveis: encaminhar, cachear e cache em escala | 8 |
| [padroes-gof](https://github.com/flaviolovatti/padroes-gof) | Os 23 padrões do GoF e dois da interface, em cinco níveis: criar, compor, decidir, conversar e percorrer, e a tela | 25 |
| [principios-e-idiomas](https://github.com/flaviolovatti/principios-e-idiomas) | O que vem antes dos padrões, em dois níveis: os princípios SOLID e os idiomas do Java moderno | 10 |
| [mensageria-e-integracao](https://github.com/flaviolovatti/mensageria-e-integracao) | Serviços que conversam por mensagens, em quatro níveis: filas e logs, entregar sem perder nem repetir, integração por mensagens e processos entre serviços | 16 |
| [resiliencia](https://github.com/flaviolovatti/resiliencia) | Um serviço que aguenta o dia ruim, em três níveis: limitar a entrada, falhar bem e viver sob carga | 11 |
| [testes](https://github.com/flaviolovatti/testes) | O que um teste prova e o que deixa passar, em três níveis: a unidade, código legado e entradas inesperadas, e entre sistemas e sob carga | 10 |
| [pagamentos-e-bancos](https://github.com/flaviolovatti/pagamentos-e-bancos) | Dinheiro entre sistemas que não combinam entre si, em três níveis: uma transação com o banco, fechar as contas e pagamentos em escala | 9 |
| [seguranca](https://github.com/flaviolovatti/seguranca) | Quem é, o que pode e de onde veio, em três níveis: identidade do usuário, identidade e permissão entre serviços, e proteger o sistema | 9 |
| [engenharia-de-ia](https://github.com/flaviolovatti/engenharia-de-ia) | O que muda quando uma peça do sistema é um modelo de linguagem, em três níveis: chamar e medir, agentes e ferramentas, e produção | 10 |
| [observabilidade-e-incidentes](https://github.com/flaviolovatti/observabilidade-e-incidentes) | Ver o sistema e aprender com o dia em que ele caiu, em três níveis: os sinais, incidentes de mudança e incidentes de ferramenta e automação | 12 |
| [estudos-de-caso](https://github.com/flaviolovatti/estudos-de-caso) | Sistemas inteiros, como numa entrevista de system design, em quatro níveis: clássicos, tempo real, dados em volume e infraestrutura | 20 |
| [concorrencia-e-desempenho](https://github.com/flaviolovatti/concorrencia-e-desempenho) | Fazer várias coisas ao mesmo tempo e medir antes de otimizar, em três níveis: fundamentos da concorrência, concorrência no Java moderno e desempenho | 10 |
| [polyglot-learning](https://github.com/flaviolovatti/polyglot-learning) | O que muda quando o runtime ou o sistema de tipos é outro, em Go, Rust, Kotlin, TypeScript e Python, sempre em contraste com a JVM | 5 |

### Na prática

Fora da numeração e das contagens dos cadernos, aplicações pequenas, mas completas, que juntam os padrões de um caderno sob falha real. Os checadores só conferem que os links para elas chegam a uma página que existe (`PRACTICE`, no `check_docs.py` e no `check_links.py`).

| Repositório | O que trata | Continua |
|---|---|---|
| [arquitetura-de-aplicacao-exemplos](https://github.com/flaviolovatti/arquitetura-de-aplicacao-exemplos) | Uma plataforma de pagamentos com três bancos simulados: conector e webhooks em Go, Risk Engine, API de pagamentos e saga em Java 25, ledger e reconciliação em Rust | arquitetura-de-aplicacao |

## Endereços antigos

Os oito cadernos originais foram divididos nos cadernos por tema em 1º de janeiro de 2027. Sem o repositório de um deles, o GitHub Pages passa a servir `flaviolovatti.github.io/<caderno>/...` a partir deste repositório. Os oito foram deletados, e por isso cada um tem aqui uma pasta com o próprio nome e uma página por endereço antigo, que leva à mesma página no caderno por tema. O `index.html` da pasta leva ao caderno que recebeu as páginas ou, quando elas se espalharam por vários temas, à trilha. O histórico git completo dos oito está na release [Histórico dos cadernos originais](https://github.com/flaviolovatti/flaviolovatti.github.io/releases/tag/historico-cadernos-originais).

## Conferindo os links

```bash
python3 scripts/check_links.py           # pede cada endereço pela rede, como o CI
python3 scripts/check_links.py --local   # procura cada página nos cadernos clonados ao lado
```

Nos dois modos, o número de cada atalho e de cada ponte tem de ser o do arquivo de destino (`NN-nome.html`). O `--local` também lê o `Launcher` de cada caderno (ou o `examples.tsv`, no polyglot-learning) e confere o título de cada ponte, a contagem de cada cartão e o total do cabeçalho.

O CI roda o modo pela rede a cada push e toda segunda-feira, porque um caderno pode renomear uma página sem mexer aqui. Os títulos e as contagens só são conferidos no `--local`, que precisa dos cadernos clonados ao lado.

## Scripts compartilhados

Os vinte cadernos em Java usam o mesmo `scripts/check_docs.py` (a configuração de cada caderno fica dentro dele, escolhida pelo pacote do `Launcher`) e o mesmo `scripts/run_all.sh`. A fonte é `shared/`, aqui. Cada caderno guarda a própria cópia, para que clonar e rodar continue funcionando sem rede e sem este repositório.

```bash
python3 scripts/sync_shared.py            # compara shared/ com os cadernos clonados ao lado
python3 scripts/sync_shared.py --write    # copia shared/ por cima das cópias que divergem
python3 scripts/sync_shared.py --remote   # compara com o main de cada caderno no GitHub, como o CI
```

Para mudar um desses scripts, edite em `shared/`, rode `--write` e faça o commit em cada caderno. O CI daqui roda o `--remote` junto com os links, então uma cópia editada direto num caderno aparece na segunda-feira seguinte. O polyglot-learning tem o próprio gerador e fica de fora.

A classe `Checks`, que as demos usam para conferir o que afirmam, não entra aqui: tem o pacote de cada caderno e duas formas. Na forma comum, `that` e `equal` falham em silêncio, sem mudar o que a demo imprime. Na forma que veio do `modern-java-learning`, `claim` e `finish` imprimem um veredicto por afirmação, porque ali os números dependem da máquina; os cadernos por tema que receberam páginas das duas origens têm os dois conjuntos de métodos. Um caderno novo copia a forma que serve e ajusta o pacote.

## Adicionando um exemplo a um caderno

Cada caderno em Java segue a mesma forma: um tema, exemplos em níveis, a numeração na ordem de estudo.

1. Escolha o nível. Prefira o fim de um nível ao meio: um número novo no meio empurra os seguintes, o que muda os rótulos "Título (caderno, NN)" nos outros cadernos e apaga a marca de estudado de quem já passou por ali (a marca fica no navegador, pelo número).
2. Crie o pacote `src/main/java/<pacote>/<exemplo>/` com as classes e uma `XxxDemo` com `main`. O que a demo afirma vai para `common/Checks`.
3. Registre a linha no `Launcher.java`: número, id, título e `nivel-N/NN-nome.html`.
4. Escreva `docs/nivel-N/NN-nome.html` a partir de uma página vizinha, com as mesmas seções, e acrescente o cartão no nível certo de `docs/index.html`, além da linha na tabela do README.
5. Rode `scripts/run_all.sh` e `python3 scripts/check_docs.py --run`; se algum rótulo de outro caderno mudou, rode `--siblings` em cada caderno que aponta para este.

## Versão do JDK

| JDK | Cadernos | Por quê |
|---|---|---|
| 25 ou mais recente | os cadernos por tema, menos concorrencia-e-desempenho | Versão LTS de referência da trilha. |
| exatamente 25 | concorrencia-e-desempenho | Usa recursos em preview (`--enable-preview`); uma classe compilada assim só roda na mesma versão. |
| — | polyglot | O lado Kotlin compila para a JVM 25; as outras linguagens têm a própria toolchain. |

A trilha sobe de versão junto, de LTS em LTS, e a mudança vale para o caderno inteiro (`pom.xml`, CI, README e as páginas que falam do que é final ou preview). O concorrencia-e-desempenho é a exceção: acompanha a versão que tem o recurso que cada página mostra.
