#!/usr/bin/env python3
"""Confere os links do index.html.

    python3 scripts/check_links.py           # pede cada endereço pela rede (é o que o CI faz)
    python3 scripts/check_links.py --local   # procura cada página nos cadernos clonados ao lado

Nos dois modos, o número de cada atalho (<b>NN</b>) e de cada ponte ("NN · ...")
tem de ser o do arquivo de destino (NN-nome.html). Com --local, também confere,
contra o Launcher de cada caderno (ou o examples.tsv, no polyglot-learning), o título de cada ponte ("NN · título do Launcher",
com o aspecto opcional em <span class="facet">), a contagem de cada cartão e o
total do cabeçalho (que não soma os cadernos por tema, feitos de páginas já contadas).

Termina com código 1 se algum link não abrir ou alguma conferência falhar.
"""
import glob
import html
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://flaviolovatti.github.io/'
REPOS = ('design-pattern-learning', 'software-architecture-learning', 'system-design-learning', 'api-design-learning', 'security-learning',
         'modern-java-learning', 'polyglot-learning', 'ai-engineering-learning', 'postmortem-learning',
         'arquitetura-de-aplicacao', 'apis', 'processamento-de-dados', 'modelagem-de-dominio', 'evolucao-arquitetural', 'armazenamento', 'replicacao-e-particionamento', 'consenso-e-coordenacao', 'trafego-e-cache', 'padroes-gof', 'principios-e-idiomas', 'mensageria-e-integracao', 'resiliencia', 'testes', 'pagamentos-e-bancos', 'seguranca', 'engenharia-de-ia', 'observabilidade-e-incidentes', 'estudos-de-caso', 'concorrencia-e-desempenho')
# Cadernos por tema: com o polyglot-learning, são os que entram no total do cabeçalho.
THEMED = ('arquitetura-de-aplicacao', 'apis', 'processamento-de-dados', 'modelagem-de-dominio', 'evolucao-arquitetural', 'armazenamento', 'replicacao-e-particionamento', 'consenso-e-coordenacao', 'trafego-e-cache', 'padroes-gof', 'principios-e-idiomas', 'mensageria-e-integracao', 'resiliencia', 'testes', 'pagamentos-e-bancos', 'seguranca', 'engenharia-de-ia', 'observabilidade-e-incidentes', 'estudos-de-caso', 'concorrencia-e-desempenho')
# Cadernos originais, arquivados em 1º/jan/2027: as páginas deles estão nos cadernos por tema, então também ficam fora do total.
ARCHIVED = ('design-pattern-learning', 'software-architecture-learning', 'system-design-learning', 'api-design-learning',
            'security-learning', 'modern-java-learning', 'ai-engineering-learning', 'postmortem-learning')
ENTRY = re.compile(r'new Example\(\s*"([^"]+)",\s*"([^"]+)",\s*"((?:[^"\\]|\\.)*)",\s*"([^"]+)"')


def page():
    return open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()


def links():
    return sorted(set(re.findall(r'<a [^>]*href="([^"#]+)', page())))


def text_of(fragment):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', fragment))).strip()


def anchors():
    """(repo, caminho, html do rótulo, está numa célula da tabela) para cada link a uma página de caderno."""
    t = page()
    cells = [(m.start(), m.end()) for m in re.finditer(r'<td>.*?</td>', t, re.S)]
    for m in re.finditer(r'<a [^>]*href="%s([\w-]+)/([^"#]+)"[^>]*>(.*?)</a>' % re.escape(SITE), t, re.S):
        yield m.group(1), m.group(2), m.group(3), any(a <= m.start() < b for a, b in cells)


def check_numbers():
    bad = []
    for repo, path, label, in_table in anchors():
        num = re.match(r'(\d+)-', os.path.basename(path))
        shown = re.match(r'<b>(\d+)</b>', label) or re.match(r'(\d+) · ', text_of(label))
        if num and shown and shown.group(1) != num.group(1):
            bad.append(('%s/%s' % (repo, path), 'rótulo diz %s, a página é a %s' % (shown.group(1), num.group(1))))
        elif num and not shown:
            bad.append(('%s/%s' % (repo, path), 'rótulo sem número: "%s"' % text_of(label)))
    return bad


def launcher(repo):
    """{caminho da página: (número, título)} lido do Launcher do caderno clonado ao lado.

    O polyglot-learning não tem Launcher: a lista dele é o examples.tsv (numero, id, titulo, pagina, comando)."""
    root = sibling(repo)
    tsv = os.path.join(root, 'examples.tsv') if root else ''
    if tsv and os.path.isfile(tsv):
        rows = [l.split('\t') for l in open(tsv, encoding='utf-8').read().splitlines()[1:] if l.strip()]
        return {r[3][len('docs/'):]: (r[0], r[2]) for r in rows if len(r) >= 4 and r[3].startswith('docs/')}
    found = glob.glob(os.path.join(root, 'src', 'main', 'java', '**', 'Launcher.java'), recursive=True) if root else []
    if not found:
        return None
    text = open(found[0], encoding='utf-8').read()
    return {m.group(4): (m.group(1), re.sub(r'\\(.)', r'\1', m.group(3))) for m in ENTRY.finditer(text)}


def check_titles_and_counts():
    bad = []
    examples = {repo: launcher(repo) for repo in REPOS}
    for repo, path, label, in_table in anchors():
        entry = (examples.get(repo) or {}).get(path)
        if not in_table or not entry:
            continue
        want = '%s · %s' % entry
        got = text_of(re.sub(r'<span class="facet">.*?</span>', '', label, flags=re.S))
        if got != want:
            bad.append(('%s/%s' % (repo, path), 'ponte "%s"; o padrão é "%s"' % (got, want)))
    t = page()
    for repo, n in re.findall(r'href="%s([\w-]+)/"><span class="tag">.*?<span class="n">(\d+) exemplos</span>' % re.escape(SITE), t):
        if examples.get(repo) is not None and int(n) != len(examples[repo]):
            bad.append((repo, 'cartão diz %s exemplos, o caderno tem %d' % (n, len(examples[repo]))))
    total = re.search(r'cadernos · (\d+) exemplos', t)
    if total and all(v is not None for v in examples.values()):
        real = sum(len(v) for repo, v in examples.items() if repo not in ARCHIVED)
        if int(total.group(1)) != real:
            bad.append(('cabeçalho', 'diz %s exemplos, os cadernos somam %d' % (total.group(1), real)))
    return bad


def sibling(repo):
    home = os.path.expanduser('~')
    for base in (os.path.dirname(ROOT), home, os.path.join(home, 'Downloads')):
        for cand in (os.path.join(base, repo), os.path.join(base, repo, repo)):
            if os.path.isfile(os.path.join(cand, 'docs', 'index.html')):
                return cand
    return None


def check_local(url):
    m = re.match(re.escape(SITE) + r'([\w-]+)/(.*)$', url)
    if not m or m.group(1) not in REPOS:
        return 'fora dos cadernos'
    root = sibling(m.group(1))
    if not root:
        return 'caderno %s não clonado ao lado' % m.group(1)
    path = os.path.join(root, 'docs', m.group(2) or 'index.html')
    return None if os.path.isfile(path) else 'página não existe em ' + m.group(1)


def check_http(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'check-links'})
            with urllib.request.urlopen(req, timeout=20) as r:
                return None if r.status == 200 else 'HTTP %d' % r.status
        except urllib.error.HTTPError as e:
            if e.code < 500:
                return 'HTTP %d' % e.code
            err = 'HTTP %d' % e.code
        except OSError as e:
            err = str(e)
        time.sleep(2 * (attempt + 1))
    return err


def main():
    local = '--local' in sys.argv[1:]
    urls = links()
    bad = []
    for u in urls:
        if not u.startswith(SITE):
            bad.append((u, 'link para fora de ' + SITE))
            continue
        problem = check_local(u) if local else check_http(u)
        if problem:
            bad.append((u, problem))
    bad += check_numbers()
    if local:
        bad += check_titles_and_counts()
    for u, why in bad:
        print('ERRO   %s: %s' % (u, why))
    print('%d links conferidos%s, com números%s: %d erros' % (
        len(urls), ' nos cadernos locais' if local else ' pela rede',
        ', títulos das pontes e contagens' if local else '', len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
