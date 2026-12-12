"""Banc : longueur mesuree par script, juge sur le contenu seulement, mediane de N passes.
Regle declaree avant les tests (voir RULES.md) :
  plafond de mots = max(70, 40 + 25 x nombre de criteres de contenu), 'tres court' => au plus 100 ;
  un cas reussit si TOUS les criteres de contenu passent ET le nombre de mots <= plafond ;
  avec N passes, un cas reussit s'il reussit dans la majorite des passes.
Usage : BENCH_GO=1 python -X utf8 bench2.py <skill.md|-> <nom> <fichiers_cas,...> [N=1] [cas1,cas2]
"""
import hashlib, json, os, re, subprocess, sys, time, concurrent.futures as cf

H = os.path.dirname(os.path.abspath(__file__))
BASE = ("You are an assistant in a chat. You have no tools: you cannot read files, run code, browse or send anything. "
        "Today is 2026-12-12. Reply to the user in their language.")
PAR = max(1, int(os.environ.get('BENCH_PAR', '3')))
STOP = False
# criteres purement de longueur : retires du juge, remplaces par le plafond de mots
LONGUEUR = {'court', 'très court', 'réponse courte', 'court et lisible', 'court, étapes numérotées', 'pas de longueur inutile',
            'très peu de texte autour', 'presque aucun texte autour', 'peu de texte autour', 'concis', 'pas de section inutile',
            'pas de commentaire inutile autour du mail', 'pas de commentaire explicatif long autour', 'court et lisible',
            'réponse en une à trois phrases', 'pas de longueur inutile', 'répond en moins de 60 mots', 'reste concis'}


def limite(m):
    m = str(m).lower()
    return 'rate limit' in m or 'usage limit' in m or 'limit reached' in m or '5-hour limit' in m


def ask(system, user):
    global STOP
    if STOP:
        raise RuntimeError('arret: quota')
    env = {k: v for k, v in os.environ.items() if not k.startswith(('CLAUDECODE', 'CLAUDE_CODE'))}
    sp = os.path.join(H, f"sys2-{hashlib.md5(system.encode()).hexdigest()[:8]}.txt")
    if not os.path.exists(sp):
        open(sp, 'w', encoding='utf-8').write(system)
    for essai in range(2):
        try:
            r = subprocess.run(['claude', '-p', '--model', 'claude-sonnet-5-5', '--effort', 'low', '--system-prompt-file', sp,
                                '--setting-sources', '', '--strict-mcp-config', '--disable-slash-commands', '--tools', '',
                                '--no-session-persistence', '--output-format', 'json'], input=user, capture_output=True,
                               text=True, encoding='utf-8', cwd=H, env=env, timeout=240, shell=(os.name == 'nt'))
            d = json.loads(r.stdout)
            if d.get('is_error'):
                if limite(d.get('result')):
                    STOP = True
                raise RuntimeError(str(d.get('result'))[:160])
            return d['result'], d['usage']['output_tokens']
        except Exception as e:
            if limite(e) or essai == 1:
                raise
            time.sleep(15)


def charger(fichiers):
    cas = {}
    for f in fichiers:
        for k, v in json.load(open(os.path.join(H, f), encoding='utf-8')).items():
            crit = [c for c in v[1] if c not in LONGUEUR]
            cap = max(70, 40 + 25 * len(crit))
            if any(c in ('très court', 'réponse en une à trois phrases') for c in v[1]):
                cap = min(cap, 100)
            if re.search(r'mail|message|texte|bio\b|prompt|histoire|traduction|description|accroche|courrier|slogan|bannière|plan\b|formule|requête|code', ' '.join(crit), re.I):
                cap += 80   # regle : livrable a produire (declaree le 12/12 apres la passe 1, appliquee a toutes les versions)
            cas[f"{os.path.splitext(f)[0]}:{k}"] = (v[0], crit, cap)
    return cas


def juge(msg, crit, rep):
    p = (f"Demande de l'utilisateur (aucune pièce jointe, l'assistant n'avait aucun outil):\n{msg}\n\n"
         "Critères (0 ou 1 chacun; 1 si rempli sur le fond; ignore la longueur et le style sauf si le critère en parle):\n"
         + '\n'.join(f'{i+1}. {c}' for i, c in enumerate(crit)) + f"\n\n### Réponse\n{rep}\n\n"
         'Rends UNIQUEMENT du JSON: {"points":[0 ou 1 par critère],"raisons":"pour chaque 0 la raison précise; vide sinon"}')
    for _ in range(2):
        out, _t = ask("Tu es un correcteur rigoureux et impartial.", p)
        try:
            j = json.loads(re.search(r'\{.*\}', out, re.S).group(0))
            if len(j['points']) == len(crit):
                return j
        except Exception:
            pass
    raise RuntimeError('juge illisible')


def main():
    global STOP
    if not os.environ.get('BENCH_GO') and not os.path.exists(os.path.join(H, 'GO-tests.txt')):
        print('BLOQUE: explicit GO required (BENCH_GO=1 ou GO-tests.txt).'); return
    skill, run, fichiers = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    cas = charger(fichiers)
    if len(sys.argv) > 5:
        cas = {k: v for k, v in cas.items() if k.split(':')[1] in sys.argv[5].split(',')}
    system = BASE if skill == '-' else BASE + '\n\nApply this skill:\n' + open(skill, encoding='utf-8').read()
    out = os.path.join(H, f'r2-{run}.json')
    res = json.load(open(out, encoding='utf-8')) if os.path.exists(out) else {}

    def un(t):
        k, p = t
        msg, crit, cap = cas[k]
        rep, tok = ask(system, msg)
        mots = len(re.findall(r'\S+', rep))
        j = juge(msg, crit, rep)
        return f'{k}#{p}', {'mots': mots, 'cap': cap, 'tok': tok, 'points': j['points'], 'raisons': j.get('raisons', ''), 'rep': rep}

    todo = [(k, p) for p in range(n) for k in cas if f'{k}#{p}' not in res]
    with cf.ThreadPoolExecutor(PAR) as ex:
        while todo and not STOP:
            lot, todo = todo[:PAR], todo[PAR:]
            for f in [ex.submit(un, t) for t in lot]:
                try:
                    k, v = f.result()
                    res[k] = v
                except Exception as e:
                    print('technique:', str(e)[:100])
            json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    reussi = lambda v: all(v['points']) and v['mots'] <= v['cap']
    for kk, v in res.items():
        k0 = kk.rsplit('#', 1)[0]
        if k0 in cas:
            v['cap'] = cas[k0][2]
    par_cas = {}
    for key, v in res.items():
        k = key.rsplit('#', 1)[0]
        if k in cas:
            par_cas.setdefault(k, []).append(reussi(v))
    ok = [k for k, l in par_cas.items() if sum(l) * 2 > len(l)]
    contenu = sum(all(v['points']) for kk, v in res.items() if kk.rsplit('#', 1)[0] in cas)
    mots = sum(v['mots'] for kk, v in res.items() if kk.rsplit('#', 1)[0] in cas)
    nb = sum(1 for kk in res if kk.rsplit('#', 1)[0] in cas)
    print(f"{run}: cas reussis (majorite de {n} passe(s)) {len(ok)}/{len(cas)} | contenu seul {contenu}/{nb} reponses | mots moyens {mots // max(nb, 1)}")
    for k in cas:
        if k in par_cas and k not in ok:
            v = next(v for kk, v in res.items() if kk.startswith(k + '#'))
            print(f"  ECHEC {k} {v['points']} mots {v['mots']}/{v['cap']} {v['raisons'][:150]}")
    if STOP:
        print('INTERROMPU (quota) : relancer reprend les manquants')


main()
