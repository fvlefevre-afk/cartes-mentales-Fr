"""Cartes d'orthographe du CP (O1 à O5) et du CE1 (O6 à O10) (05/12/2026, demande de l'enseignante pour une collègue de CP-CE1) : même démarche que `v_cp_ce1.py` (trois cadres, texte gros,
réponses par choix, jamais une écriture fausse montrée, la fille et le garçon comme guides). Règles : dispositif `docs/dispositif-orthographe-cp-ce1.md` du dépôt `ressources` (O1 / O6 nasales, O2 / O7 lettre
muette, O3 / O8 s et c, O4 / O9 g, O5 accents nommés / O10 accent ou pas). Mots : `o_cp_ce1_mots.py`. Le même programme écrit les cartes ET leurs réserves de phrases (`outils/banques-ecrans/<id>.txt` :
6 « Avec aide », 20 « Seul », 6 « Je corrige » par écran ; « Je corrige » demande toujours une raison ou une lecture, jamais une lettre à placer).
Usage : python3 outils/lecons/o_cp_ce1.py [O1-CP O6-CE1 …]  puis  python3 outils/inserer.py <ids>, copier outils/sortie/<id>map.html dans cartes-html/<id>.html, python3 outils/integrer_images.py,
python3 outils/classes_cp_ce1.py, python3 outils/banques_ecrans.py."""
import os, sys, re, random
from demos_encore import ENCORE
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..')); sys.path.insert(0, D)
from mapgen import build, TL, TC, TR
from lhelp import *
from g_cp_ce1 import BAS, EX, P_
import o_cp_ce1_mots as M
BANQUES = os.path.join(D, '..', 'banques-ecrans')

trou = lambda x: re.sub(r'\{[^}]*\}', '___', x)
plein = lambda x: re.sub(r'[{}]', '', x)
cible = lambda x: re.search(r'\{([^}]*)\}', x).group(1)
mot = lambda x: re.sub(r'[{}]', '', re.search(r'\S*\{[^}]*\}\S*', x).group(0))
def apres(x, n=1):
    r = x[x.index('}') + 1:]; r = re.match(r'[a-zàâçéèêëîïôûùüœ]*', r).group(0); return r[:n]
def it(p, choix, hint=None, ask=None, fill=None):
    assert len(set(choix)) == len(choix), choix
    return dict(p=p, choix=choix, hint=hint, ask=ask, fill=fill)
def ligne(i, aide):
    s = (i['p'] or '—') + ' | '
    if i['fill'] is not None: s += f"fill={i['fill']} | "
    if i['ask']: s += f"ask={i['ask']} | "
    if aide and i['hint']: s += f"hint={i['hint']} | "
    return s + ' | '.join(i['choix'])
UN = lambda a: ("un " + a) if a else ""

# ---------------- fabriques d'exercices (une par sorte de question)
def nas_trou(x):
    t = cible(x); a = apres(x)
    h = f"Après, il y a un {a} : j’écris {t}." if a else "Rien après : j’écris n."
    return it(trou(x), [t, 'n' if t == 'm' else 'm'], h)
def nas_raison(x):
    t = cible(x); a = apres(x)
    if t == 'm': c = [f"Après le m, il y a un {a}.", f"Après le m, il y a un {'t' if a != 't' else 'd'}.", "On écrit toujours m."]
    else: c = [f"Après le n, il y a un {a} : ni b ni p." if a else "Rien après le n : ni b ni p.", "Après le n, il y a un b.", "On écrit toujours n."]
    return it(plein(x), c, c[0], f"Pourquoi j’écris {t} dans ce mot ?", '')
AUTRES_MUETTES = ['t', 'd', 's', 'c', 'g', 'p']
def muet_trou(g, preuve, avec_preuve=False):
    l = cible(g); autres = [x for x in AUTRES_MUETTES if x != l][:2]
    p = (f"Je dis « {preuve} » : " if avec_preuve else "") + trou(g)
    return it(p, [l] + autres, f"Je dis « {preuve} » : j’entends le {l}.")
def muet_raison(g, preuve):
    l = cible(g); m = mot(g)
    c = [f"Parce qu’on dit « {preuve} ».", f"Parce qu’on entend le {l} dans « {m} ».", f"Parce que les mots finissent toujours par un {l}."]
    return it(plein(g), c, f"Je dis « {preuve} » : j’entends le {l}.", f"Pourquoi « {m} » finit-il par un {l} ?", '')
SONS = {'z': "« z » : zzz", 's': "« s » : sss", 'k': "« k » : k", 'g': "« g » : gue", 'j': "« j » : je"}
def lecture(x, lettre, son, autre, h):
    return it(plein(x), [SONS[son], SONS[autre]], h, f"Dans ce mot, le {lettre} se lit…", '')
def s_lecture(x):
    t = cible(x)
    return lecture(x, 's', 'z' if t == 's' else 's', 's' if t == 's' else 'z', "Un s entre deux voyelles : il fait « z »." if t == 's' else "Deux s : ils font « s ».")
def c_lecture(x, son):
    a = apres(x); return lecture(x, 'c', son, 'k' if son == 's' else 's', f"Après le c, il y a un {a} : il fait [{son}].")
def s_trou(x):
    t = cible(x); return it(trou(x), [t, 'ss' if t == 's' else 's'], "Entre deux voyelles, un seul s fait « z »." if t == 's' else "Pour « s » entre deux voyelles, j’écris ss.")
def s_raison(x):
    t = cible(x)
    c = (["J’entends « z » entre deux voyelles : un seul s.", "J’entends « s » entre deux voyelles.", "On écrit toujours un seul s."] if t == 's' else
         ["J’entends « s » entre deux voyelles : avec un seul s, on lirait « z ».", "J’entends « z » entre deux voyelles.", "On écrit toujours deux s."])
    return it(plein(x), c, c[0], f"Pourquoi j’écris {t} dans ce mot ?", '')
def c_trou(x):
    t = cible(x); a = apres(x)
    if t == 'ç': return it(trou(x), ['ç', 'c'], f"Après, il y a un {a} : sans cédille, on lirait « k ».")
    return it(trou(x), ['c', 'ç'], f"Après, il y a un {a} : le c fait déjà « s ».")
def c_raison(x):
    t = cible(x); a = apres(x)
    if t == 'ç': return it(plein(x), [f"Après, il y a un {a} : sans cédille, on lirait « k ».", "Après, il y a un e.", "On met toujours une cédille sous le c."], None, "Pourquoi j’écris ç dans ce mot ?", '')
    return it(plein(x), [f"Après, il y a un {a} : le c fait déjà « s ».", "Après, il y a un o.", "Le c n’a jamais de cédille."], None, "Pourquoi le c n’a-t-il pas de cédille ici ?", '')
def g_lecture(x, son):
    a = apres(x); return lecture(x, 'g', son, 'j' if son == 'g' else 'g', f"Après le g, il y a un {a} : il fait [{son}].")
def g_trou(x, autre):
    t = cible(x); a = apres(x)
    H = {'gu': f"Après, il y a un {a} : sans u, on lirait « j ».", 'ge': f"Après, il y a un {a} : sans e, on lirait « g »."}
    h = H.get(t) or (f"J’entends « j » : j’écris g, sans {autre[1:]}." if apres(x) in ('e', 'i', 'é', 'è', 'ê', 'y') else f"J’entends « g » : j’écris g, sans {autre[1:]}.")
    return it(trou(x), [t, autre], h)
def g_raison(x, sorte):
    t = cible(x); a = apres(x)
    C = {'gu': [f"Après, il y a un {a} : sans u, on lirait « j ».", "Après, il y a un a.", "On écrit toujours gu."],
         'ge': [f"Après, il y a un {a} : sans e, on lirait « g ».", "Après, il y a un i.", "On écrit toujours ge."],
         'g': [f"Après, il y a un {a} : g fait déjà « g ».", "Après, il y a un e.", "On n’écrit jamais gu."],
         'gj': [f"Après, il y a un {a} : g fait « j ».", "Après, il y a un a.", "Le g fait toujours « j »."]}[sorte]
    return it(plein(x), C, None, f"Pourquoi j’écris {t} dans ce mot ?", '')
ACC = {'é': "l’accent aigu", 'è': "l’accent grave", 'ê': "l’accent circonflexe"}
H_ACC = {'é': "Il monte vers la droite : l’accent aigu.", 'è': "Il descend vers la droite : l’accent grave.", 'ê': "Un petit chapeau : l’accent circonflexe."}
def acc_nom(x):
    t = cible(x); return it(plein(x), [ACC[t]] + [v for k, v in ACC.items() if k != t], H_ACC[t], "Quel accent sur le e de ce mot ?", '')
def acc_son(x):
    t = cible(x); b = "« é » comme é" if t == 'é' else "« è » comme è"; a = "« è » comme è" if t == 'é' else "« é » comme é"
    return it(plein(x), [b, a], f"Il y a {t} : j’entends {b[:3]}.", "Le e qui a un accent se lit…", '')
def acc_trou(x, choix):
    t = cible(x); ch = [t] + [c for c in choix if c != t][:2]
    if t == 'e': h = f"Après, il y a deux consonnes ({apres(x, 2)}) : pas d’accent."
    else: h = {'é': "J’entends « é » : é.", 'è': "J’entends « è » et une seule consonne suit : è.", 'ê': "Mot à mémoriser : ê, le petit chapeau."}[t]
    return it(trou(x), ch, h)
def acc_raison(x):
    t = cible(x)
    C = {'é': ["J’entends « é ».", "J’entends « è ».", "Après, il y a deux consonnes."], 'è': ["J’entends « è » et une seule consonne suit.", "J’entends « é ».", "Après, il y a deux consonnes."],
         'ê': ["C’est un mot à mémoriser : le e a un petit chapeau.", "J’entends « é ».", "Après, il y a deux consonnes."],
         'e': [f"Après le e, il y a deux consonnes : pas d’accent.", "J’entends « é ».", "C’est un mot à mémoriser avec ê."]}[t]
    return it(plein(x), C, None, f"Pourquoi j’écris {t} dans ce mot ?", '')

# ---------------- cartes
C = []
def carte(lid, belt, titre, sous, nuage, indice, cadres, ecrans, tn=32):
    C.append(dict(lid=lid, belt=belt, titre=titre, sous=sous, nuage=nuage, indice=indice, cadres=cadres, ecrans=ecrans, tn=tn))
def mots_demo(c):
    return {m for _, _, _, _, ex in c['cadres'] for m in re.findall(r"[a-zàâçéèêëîïôûùüœ]+", re.sub(r'<[^>]+>', '', ex).lower()) if len(m) > 3}
def sans(L, ban):
    out = []
    for x in L:
        g = x[0] if isinstance(x, tuple) else x
        ws = set(re.findall(r"[a-zàâçéèêëîïôûùüœ]+", plein(g).lower()))
        if not (ws & ban): out.append(x)
    return out
def mel(rng, *L):
    out = [y for x in L for y in x]; rng.shuffle(out); return out
def ecr(sec, titre, entete, aide_seul, corrige):
    """entete : (ask, fill, hint) ; aide_seul : 26 exercices ; corrige : 6"""
    assert len(aide_seul) >= 26 and len(corrige) >= 6, (titre, len(aide_seul), len(corrige))
    return dict(sec=sec, titre=titre, entete=entete, a=aide_seul[:6], s=aide_seul[6:26], c=corrige[:6])
# chaque carte : fonction qui reçoit (rng, ban) et rend ses 4 écrans
def o_nas(rng, ban, cad):
    Mm = sans(M.NAS_M, ban); N = sans(M.NAS_N, ban); rng.shuffle(Mm); rng.shuffle(N)
    E1 = ("Complète : m ou n ?", "hl", "Devant b ou p, j’écris m ; sinon, j’écris n.")
    return [ecr('a', cad['a'], E1, [nas_trou(x) for x in Mm[:26]], [nas_raison(x) for x in Mm[26:32]]),
            ecr('b', cad['b'], E1, [nas_trou(x) for x in N[:26]], [nas_raison(x) for x in N[26:32]]),
            ecr('c', cad['c'], (None, None, "Je regarde la lettre qui suit."), [nas_raison(x) for x in mel(rng, Mm[:13], N[:13])], [nas_raison(x) for x in mel(rng, Mm[13:16], N[13:16])]),
            ecr('a', 'Je m’entraîne encore', E1, [nas_trou(x) for x in mel(rng, Mm[32:45], N[32:45])], [nas_raison(x) for x in mel(rng, Mm[45:48], N[45:48])])]
def o_muet(rng, ban, cad):
    A = sans(M.MUET_ADJ, ban); N = sans(M.MUET_NOM, ban); rng.shuffle(A); rng.shuffle(N)
    E1 = ("Quelle lettre muette à la fin ?", "hl", "Je dis le mot au féminin, ou un mot de la même famille.")
    return [ecr('a', cad['a'], E1, [muet_trou(*x) for x in A[:26]], [muet_raison(*x) for x in A[26:32]]),
            ecr('b', cad['b'], E1, [muet_trou(*x) for x in N[:26]], [muet_raison(*x) for x in N[26:32]]),
            ecr('c', cad['c'], (None, None, "Je dis le mot qui fait entendre la lettre."), [muet_raison(*x) for x in mel(rng, A[:13], N[:13])], [muet_raison(*x) for x in mel(rng, A[13:16], N[13:16])]),
            ecr('a', 'Je m’entraîne encore', E1, [muet_trou(*x, True) for x in mel(rng, A[16:29], N[16:29])], [muet_raison(*x) for x in mel(rng, A[32:], N[32:])][:6])]
def o_sc_cp(rng, ban, cad):
    Z = sans(M.S_Z, ban); SS = sans(M.S_SS, ban); CS = sans(M.C_S, ban); CK = sans(M.C_K, ban); CC = sans(M.C_CED, ban)
    for L_ in (Z, SS, CS, CK, CC): rng.shuffle(L_)
    return [ecr('a', cad['a'], (None, None, "Un s entre deux voyelles fait « z » ; ss fait « s »."), [s_lecture(x) for x in mel(rng, Z[:13], SS[:13])], [s_lecture(x) for x in mel(rng, Z[13:16], SS[13:16])]),
            ecr('b', cad['b'], (None, None, "Devant e, i, y, le c fait « s » ; devant a, o, u, il fait « k »."), [c_lecture(x, 's') for x in CS[:13]] + [c_lecture(x, 'k') for x in CK[:13]], [c_lecture(x, 's') for x in CS[13:16]] + [c_lecture(x, 'k') for x in CK[13:16]]),
            ecr('c', cad['c'], ("Complète : s ou ss ?", "hl", "Entre deux voyelles : s fait « z », ss fait « s »."), [s_trou(x) for x in mel(rng, Z[16:29], SS[16:29])], [s_raison(x) for x in mel(rng, Z[29:32], SS[29:32])]),
            ecr('b', 'Je m’entraîne encore', ("Complète : c ou ç ?", "hl", "Devant a, o, u, pour « s », j’écris ç."), [c_trou(x) for x in mel(rng, CC[:16], CS[16:26])], [c_raison(x) for x in mel(rng, CC[16:19], CS[26:29])])]
def o_sc_ce1(rng, ban, cad):
    Z = sans(M.S_Z, ban); SS = sans(M.S_SS, ban); CS = sans(M.C_S, ban); CK = sans(M.C_K, ban); CC = sans(M.C_CED, ban)
    for L_ in (Z, SS, CS, CK, CC): rng.shuffle(L_)
    E1 = ("Complète : s ou ss ?", "hl", "Entre deux voyelles : s fait « z », ss fait « s ».")
    return [ecr('a', cad['a'], E1, [s_trou(x) for x in mel(rng, Z[:13], SS[:13])], [s_raison(x) for x in mel(rng, Z[13:16], SS[13:16])]),
            ecr('b', cad['b'], ("Complète : c ou ç ?", "hl", "Devant a, o, u, pour « s », j’écris ç."), [c_trou(x) for x in mel(rng, CC[:16], CS[:10])], [c_raison(x) for x in mel(rng, CC[16:19], CS[10:13])]),
            ecr('c', cad['c'], (None, None, "Je regarde la lettre qui suit le c."), [c_lecture(x, 's') for x in CS[13:26]] + [c_lecture(x, 'k') for x in CK[:13]], [c_lecture(x, 's') for x in CS[26:29]] + [c_lecture(x, 'k') for x in CK[13:16]]),
            ecr('a', 'Je m’entraîne encore', E1, [s_trou(x) for x in mel(rng, Z[16:29], SS[16:29])], [s_raison(x) for x in mel(rng, Z[29:32], SS[29:32])])]
def o_g_cp(rng, ban, cad):
    G = sans(M.G_G, ban); J = sans(M.G_J, ban); U = sans(M.G_GU, ban)
    for L_ in (G, J, U): rng.shuffle(L_)
    E3 = ("Complète : g ou gu ?", "hl", "Devant e, i, pour « g », j’écris gu.")
    return [ecr('a', cad['a'], (None, None, "Devant a, o, u, le g fait « g » ; devant e, i, il fait « j »."), [g_lecture(x, 'g') for x in G[:18]] + [g_lecture(x, 'j') for x in J[:8]], [g_lecture(x, 'g') for x in G[18:22]] + [g_lecture(x, 'j') for x in J[8:10]]),
            ecr('b', cad['b'], (None, None, "Devant a, o, u, le g fait « g » ; devant e, i, il fait « j »."), [g_lecture(x, 'j') for x in J[10:28]] + [g_lecture(x, 'g') for x in G[22:30]], [g_lecture(x, 'j') for x in J[28:32]] + [g_lecture(x, 'g') for x in G[30:32]]),
            ecr('c', cad['c'], E3, [g_trou(x, 'g') for x in U[:16]] + [g_trou(x, 'gu') for x in G[:10]], [g_raison(x, 'gu') for x in U[16:19]] + [g_raison(x, 'g') for x in G[10:13]]),
            ecr('c', 'Je m’entraîne encore', E3, mel(rng, [g_trou(x, 'g') for x in U[19:]], [g_trou(x, 'gu') for x in J[:26 - len(U[19:])]]), [g_raison(x, 'gj') for x in J[26:29]] + [g_raison(x, 'g') for x in G[13:16]])]
def o_g_ce1(rng, ban, cad):
    G = sans(M.G_G, ban); J = sans(M.G_J, ban); U = sans(M.G_GU, ban); GE = sans(M.G_GE, ban)
    for L_ in (G, J, U, GE): rng.shuffle(L_)
    return [ecr('a', cad['a'], ("Complète : g ou gu ?", "hl", "Devant e, i, pour « g », j’écris gu."), mel(rng, [g_trou(x, 'g') for x in U[:14]], [g_trou(x, 'gu') for x in G[:12]]), [g_raison(x, 'gu') for x in U[14:17]] + [g_raison(x, 'g') for x in G[12:15]]),
            ecr('b', cad['b'], ("Complète : g ou ge ?", "hl", "Devant a, o, pour « j », j’écris ge."), mel(rng, [g_trou(x, 'g') for x in GE[:18]], [g_trou(x, 'ge') for x in G[15:23]]), [g_raison(x, 'ge') for x in GE[18:21]] + [g_raison(x, 'g') for x in G[23:26]]),
            ecr('c', cad['c'], (None, None, "Je regarde la lettre qui suit le g."), [g_lecture(x, 'j') for x in J[:13]] + [g_lecture(x, 'g') for x in G[26:] + G[:13 - len(G[26:])]], [g_lecture(x, 'j') for x in J[13:16]] + [g_lecture(x, 'g') for x in G[13:16]]),
            ecr('a', 'Je m’entraîne encore', ("Complète avec g, gu ou ge.", "hl", "Je regarde la lettre qui suit."), mel(rng, [g_trou(x, 'g') for x in U[17:] + GE[21:]], [g_trou(x, 'gu') for x in J[16:16 + 26 - len(U[17:] + GE[21:])]]), [g_raison(x, 'gj') for x in J[-6:-3]] + [g_raison(x, 'ge') for x in GE[:3]])]
def o_acc_cp(rng, ban, cad):
    A = sans(M.E_AIGU, ban); G = sans(M.E_GRAVE, ban); X = sans(M.E_CIRC, ban)
    for L_ in (A, G, X): rng.shuffle(L_)
    E1 = (None, None, "aigu : é ; grave : è ; circonflexe : ê.")
    return [ecr('a', cad['a'], E1, mel(rng, [acc_nom(x) for x in A[:18]], [acc_nom(x) for x in G[:4] + X[:4]]), [acc_nom(x) for x in A[18:22] + G[4:5] + X[4:5]]),
            ecr('b', cad['b'], E1, mel(rng, [acc_nom(x) for x in G[5:23]], [acc_nom(x) for x in A[22:26] + X[5:9]]), [acc_nom(x) for x in G[23:27] + A[26:27] + X[9:10]]),
            ecr('c', cad['c'], E1, mel(rng, [acc_nom(x) for x in X[10:28]], [acc_nom(x) for x in A[27:31] + G[27:31]]), [acc_nom(x) for x in X[28:32] + A[31:32] + G[31:32]]),
            ecr('a', 'Je m’entraîne encore', (None, None, "é se lit « é » ; è et ê se lisent « è »."), mel(rng, [acc_son(x) for x in A[:13]], [acc_son(x) for x in G[:7] + X[:6]]), [acc_son(x) for x in A[13:16] + G[7:9] + X[6:7]])]
def o_acc_ce1(rng, ban, cad):
    A = sans(M.E_AIGU, ban); G = sans(M.E_GRAVE, ban); X = sans(M.E_CIRC, ban); S = sans(M.E_SANS, ban)
    for L_ in (A, G, X, S): rng.shuffle(L_)
    return [ecr('a', cad['a'], ("Complète : é ou è ?", "hl", "J’écoute : « é » s’écrit é ; « è » s’écrit è."), mel(rng, [acc_trou(x, 'éèe') for x in A[:13] + G[:13]]), [acc_raison(x) for x in A[13:16] + G[13:16]]),
            ecr('b', cad['b'], ("Complète : è ou ê ?", "hl", "« è » s’écrit è ; ê est dans des mots à mémoriser."), mel(rng, [acc_trou(x, 'èêé') for x in G[16:29] + X[:13]]), [acc_raison(x) for x in G[29:32] + X[13:16]]),
            ecr('c', cad['c'], ("Complète le mot.", "hl", "Devant deux consonnes, le e n’a pas d’accent."), mel(rng, [acc_trou(x, 'eèé') for x in S[:20]] + [acc_trou(x, 'éèe') for x in A[16:22]]), [acc_raison(x) for x in S[20:25] + A[22:23]]),
            ecr('a', 'Je m’entraîne encore', ("Complète le mot.", "hl", "J’écoute, puis je regarde les lettres qui suivent."), mel(rng, [acc_trou(x, 'eèé') for x in S[25:32]] + [acc_trou(x, 'éèê') for x in A[23:30] + G[32:] + X[16:28]]), [acc_raison(x) for x in X[28:30] + A[30:32] + S[32:34]])]

B_ = lambda t: f'<b>{t}</b>'
carte('O1-CP', 'Blanche', 'm ou n ?', 'la lettre qui suit', 'm<br>ou n ?', 'Je regarde la lettre qui suit.',
  [('a', 'Devant b, p : m', 'vert', 'j’écris <b>m</b>', 'la<b>m</b>pe · ja<b>m</b>be'), ('b', 'Ailleurs : n', 'rouge', 'j’écris <b>n</b>', 've<b>n</b>t · ma<b>n</b>teau'), ('c', 'Je vérifie', 'bleu', 'la lettre d’après', 'to<b>m</b>be : <b>m</b> + <b>b</b>')], o_nas, 40)
carte('O2-CP', 'Jaune', 'La lettre muette', 'à la fin du mot', 'La lettre<br>muette', 'Je dis le mot au féminin, ou un mot de la même famille.',
  [('a', 'Au féminin', 'vert', 'je l’entends', 'gran<b>d</b> → gran<b>d</b>e'), ('b', 'Dans la famille', 'orange', 'un mot de la famille', 'lai<b>t</b> → lai<b>t</b>ier'), ('c', 'Je prouve', 'bleu', 'je dis le mot qui aide', 'gro<b>s</b> → gro<b>ss</b>e')], o_muet)
carte('O3-CP', 'Orange', 's et c', 'comment ils se lisent', 'Le s<br>et le c', 'Je regarde les lettres autour.',
  [('a', 'Le s', 'vert', 'entre deux voyelles : « z »', 'ro<b>s</b>e · mai<b>s</b>on'), ('b', 'Le c', 'orange', 'devant e, i : « s »', '<b>c</b>erise · <b>c</b>inéma'), ('c', 's ou ss ?', 'bleu', 'ss fait « s »', 'poi<b>ss</b>on')], o_sc_cp, 36)
carte('O4-CP', 'Verte', 'Le g', 'g, gu', 'Le g', 'Je regarde la lettre qui suit le g.',
  [('a', 'g + a, o, u', 'vert', 'g fait « g »', '<b>g</b>are · <b>g</b>omme'), ('b', 'g + e, i', 'orange', 'g fait « j »', '<b>g</b>irafe · pa<b>g</b>e'), ('c', 'gu', 'bleu', 'pour « g » devant e, i', 'ba<b>gu</b>e')], o_g_cp, 40)
carte('O5-CP', 'Bleue', 'Les accents', 'je les nomme', 'Les<br>accents', 'aigu : é ; grave : è ; circonflexe : ê.',
  [('a', 'L’accent aigu', 'vert', 'il monte', 'un b<b>é</b>b<b>é</b>'), ('b', 'L’accent grave', 'orange', 'il descend', 'la m<b>è</b>re'), ('c', 'L’accent circonflexe', 'violet', 'un petit chapeau', 'la t<b>ê</b>te')], o_acc_cp, 36)
carte('O6-CE1', 'Violette', 'm ou n ?', 'la lettre qui suit', 'm<br>ou n ?', 'Je regarde la lettre qui suit.',
  [('a', 'm devant b, p', 'vert', 'j’écris <b>m</b>', 'cha<b>m</b>bre · no<b>m</b>bre'), ('b', 'n ailleurs', 'rouge', 'j’écris <b>n</b>', 'o<b>n</b>cle · mo<b>n</b>de'), ('c', 'Je prouve', 'bleu', 'je dis la lettre qui suit', 'po<b>m</b>pier : <b>m</b> + <b>p</b>')], o_nas, 40)
carte('O7-CE1', 'Marron', 'La lettre muette', 'je la prévois', 'La lettre<br>muette', 'Je dis le mot au féminin, ou un mot de la même famille.',
  [('a', 'Au féminin', 'vert', 'je l’entends', 'froi<b>d</b> → froi<b>d</b>e'), ('b', 'Dans la famille', 'orange', 'un mot de la famille', 'den<b>t</b> → den<b>t</b>iste'), ('c', 'Je prouve', 'bleu', 'je dis le mot qui aide', 'blan<b>c</b> → blan<b>ch</b>e')], o_muet)
carte('O8-CE1', 'Noire', 's et c', 's ou ss, c ou ç', 'Le s<br>et le c', 'Je regarde les lettres autour.',
  [('a', 's ou ss ?', 'vert', 'entre deux voyelles', 'vali<b>s</b>e · ta<b>ss</b>e'), ('b', 'c ou ç ?', 'orange', 'devant a, o, u : ç', 'gar<b>ç</b>on'), ('c', '« s » ou « k » ?', 'bleu', 'la lettre qui suit', '<b>c</b>ube · <b>c</b>itron')], o_sc_ce1, 36)
carte('O9-CE1', 'Blanche', 'Le g', 'g, gu, ge', 'Le g', 'Je regarde la lettre qui suit le g.',
  [('a', 'g ou gu ?', 'vert', 'devant e, i : gu', 'ba<b>gu</b>e · <b>g</b>are'), ('b', 'g ou ge ?', 'orange', 'devant a, o : ge', 'pi<b>ge</b>on'), ('c', '« g » ou « j » ?', 'bleu', 'la lettre qui suit', '<b>g</b>omme · <b>g</b>irafe')], o_g_ce1, 40)
carte('O10-CE1', 'Jaune', 'Accent ou pas ?', 'é, è, ê ou e', 'Accent<br>ou pas ?', 'J’écoute, puis je regarde les lettres qui suivent.',
  [('a', 'é', 'vert', 'pour « é »', 'une <b>é</b>cole'), ('b', 'è ou ê', 'orange', 'pour « è »', 'le p<b>è</b>re · la for<b>ê</b>t'), ('c', 'e sans accent', 'bleu', 'devant deux consonnes', 'la t<b>e</b>rre')], o_acc_ce1, 36)

COUL = {'vert': '#23845a', 'rouge': '#c62828', 'bleu': '#1f5fc4', 'orange': '#e67e22', 'violet': '#7b3fa0'}
GUIDE = {'a': 'girl', 'b': 'boy', 'c': 'girl'}
PICTO = {'a': 'loupe', 'b': 'etiquette', 'c': 'liste'}
def etoiles(ex): return re.sub(r'</?b>', '*', ex).replace('**', '')
def lecon_q(i, ent):
    ask = i['ask'] or ent[0]; fill = i['fill'] if i['fill'] is not None else ent[1]
    return Q(i['p'] if i['p'] else '', i['choix'], i['hint'] or ent[2], ask, fill or None)
def faire(c, banque=True):
    lid = c['lid']; code, niv = lid.split('-')
    geoms = {'a': TL, 'b': TR, 'c': BAS}; boxes = []
    for k, titre, col, texte, ex in c['cadres']:
        b = dict(id=k, col=col, geom=geoms[k], title=titre, style='padding-top:62px', html=P_(texte, 24) + EX(ex, 30))
        if k == 'b': b['avatar'] = ('girl', 1255, 285); b['html'] = P_(texte, 24, 'padding-right:70px') + EX(ex, 28, 'margin-right:118px')
        if k == 'c': b['avatar'] = ('boy', 392, 610); b['html'] = '<div style="padding-left:120px">' + P_(texte, 24) + EX(ex, 30) + '</div>'
        boxes.append(b)
    out, zones = build(lid, c['nuage'], f'Orthographe — {code} — {niv}', '', boxes, title_size=c['tn'])
    rng = random.Random(lid); ban = mots_demo(c)
    cad = {k: t for k, t, *_ in c['cadres']}; ex = {k: (e, t) for k, _, _, t, e in c['cadres']}
    E_ = c['ecrans'](rng, ban, cad)
    ecrans = []; txt = []
    for e in E_:
        k = e['sec']; exm, t = ex[k]; ent = e['entete']
        demo = ENCORE.get(lid) if e['titre'] == 'Je m’entraîne encore' and lid in ENCORE else [(etoiles(exm), re.sub(r'<[^>]+>', '', t[0].upper() + t[1:]) + '.')]
        qs = [lecon_q(i, ent) for i in e['a'][:4]]
        ecrans.append(E(k, PICTO[k] if e['titre'] != 'Je m’entraîne encore' else 'coche', e['titre'], GUIDE[k], ent[2], demo, qs[0], qs[1:], cumul=True))
        h = "ch" + (f" | ask={ent[0]}" if ent[0] else "") + (f" | fill={ent[1]}" if ent[1] else "") + f" | hint={ent[2]}"
        txt += [f"== {e['titre']} | {h}", "-- aide"] + [ligne(i, True) for i in e['a']] + ["-- seul"] + [ligne(i, False) for i in e['s']] + ["-- corrige"] + [ligne(i, False) for i in e['c']] + [""]
        tous = e['a'] + e['s'] + e['c']; cles = [(i['p'], tuple(i['choix']), i['ask']) for i in tous]
        assert len(set(cles)) == 32, (lid, e['titre'], len(set(cles)))
        for i in tous: assert i['p'].count('___') <= 1 and '’___' not in i['p'], i['p']
    sections = [{'id': k, 'nom': t, 'couleur': COUL[col]} for k, t, col, *_ in c['cadres']]
    save(lid, {'id': lid, 'f': 'O', 'lesson': True, 'niveau': niv, 'code': code, 'ceinture': c['belt'], 'titre': c['titre'], 'sous': c['sous']}, sections, ecrans, zones)
    if banque: open(os.path.join(BANQUES, f'{lid}.txt'), 'w', encoding='utf-8').write("\n".join(txt))

if __name__ == '__main__':
    voulus = [a for a in sys.argv[1:] if not a.startswith('-')]
    for c in C:
        if not voulus or c['lid'] in voulus: faire(c)
