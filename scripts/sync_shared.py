#!/usr/bin/env python3
"""Mantém iguais, nos vinte e oito cadernos em Java, os scripts que todos usam.

    python3 scripts/sync_shared.py            # compara shared/ com os cadernos clonados ao lado
    python3 scripts/sync_shared.py --write    # copia shared/ por cima das cópias que divergem
    python3 scripts/sync_shared.py --remote   # compara com o main de cada caderno no GitHub (é o que o CI faz)

A fonte é shared/ neste repositório. Cada caderno guarda a própria cópia em scripts/, para que clonar e rodar
continue funcionando sem rede e sem este repositório. Para mudar um desses scripts: edite aqui, rode --write,
confira cada caderno e faça o commit em cada um. O polyglot-learning tem o próprio gerador e fica de fora.

Termina com código 1 se alguma cópia divergir (ou não puder ser lida, no --remote).
"""
import os
import shutil
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED = os.path.join(ROOT, 'shared')
FILES = ('check_docs.py', 'run_all.sh')
REPOS = ('design-pattern-learning', 'software-architecture-learning', 'system-design-learning', 'api-design-learning',
         'security-learning', 'modern-java-learning', 'ai-engineering-learning', 'postmortem-learning',
         'arquitetura-de-aplicacao', 'apis', 'processamento-de-dados', 'modelagem-de-dominio', 'evolucao-arquitetural', 'armazenamento', 'replicacao-e-particionamento', 'consenso-e-coordenacao', 'trafego-e-cache', 'padroes-gof', 'principios-e-idiomas', 'mensageria-e-integracao', 'resiliencia', 'testes', 'pagamentos-e-bancos', 'seguranca', 'engenharia-de-ia', 'observabilidade-e-incidentes', 'estudos-de-caso', 'concorrencia-e-desempenho')
RAW = 'https://raw.githubusercontent.com/flaviolovatti/%s/main/scripts/%s'


def sibling(repo):
    home = os.path.expanduser('~')
    for base in (os.path.dirname(ROOT), home, os.path.join(home, 'Downloads')):
        for cand in (os.path.join(base, repo), os.path.join(base, repo, repo)):
            if os.path.isfile(os.path.join(cand, 'docs', 'index.html')):
                return cand
    return None


def canonical(name):
    with open(os.path.join(SHARED, name), 'rb') as f:
        return f.read()


def fetch(repo, name):
    req = urllib.request.Request(RAW % (repo, name), headers={'User-Agent': 'sync-shared'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def main():
    write = '--write' in sys.argv[1:]
    remote = '--remote' in sys.argv[1:]
    bad = 0
    for repo in REPOS:
        root = None if remote else sibling(repo)
        if not remote and not root:
            print('  -      %-32s não está clonado ao lado' % repo)
            continue
        for name in FILES:
            want = canonical(name)
            try:
                if remote:
                    have = fetch(repo, name)
                else:
                    with open(os.path.join(root, 'scripts', name), 'rb') as f:
                        have = f.read()
            except (OSError, urllib.error.URLError) as e:
                print('  ERRO   %-32s %-14s %s' % (repo, name, e))
                bad += 1
                continue
            if have == want:
                print('  igual  %-32s %s' % (repo, name))
            elif write:
                dest = os.path.join(root, 'scripts', name)
                shutil.copyfile(os.path.join(SHARED, name), dest)
                os.chmod(dest, 0o755)
                print('  copiado %-31s %s' % (repo, name))
            else:
                print('  DIFERE %-32s %s' % (repo, name))
                bad += 1
    if bad:
        print('%d cópia(s) diferente(s) de shared/%s' % (bad, '' if remote else '; rode com --write para copiar'))
    else:
        print('todas as cópias conferidas estão iguais a shared/')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
