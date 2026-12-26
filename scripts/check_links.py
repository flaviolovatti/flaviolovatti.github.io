#!/usr/bin/env python3
"""Confere os links do index.html.

    python3 scripts/check_links.py           # pede cada endereço pela rede (é o que o CI faz)
    python3 scripts/check_links.py --local   # procura cada página nos cadernos clonados ao lado

Termina com código 1 se algum link não abrir.
"""
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://flaviolovatti.github.io/'
REPOS = ('design-pattern-learning', 'software-architecture-learning', 'system-design-learning', 'api-design-learning', 'security-learning')


def links():
    t = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    return sorted(set(re.findall(r'href="([^"#]+)', t)))


def sibling(repo):
    home = os.path.expanduser('~')
    for base in (os.path.dirname(ROOT), home):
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
    for u, why in bad:
        print('ERRO   %s: %s' % (u, why))
    print('%d links conferidos%s: %d erros' % (len(urls), ' nos cadernos locais' if local else ' pela rede', len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
