"""Cartes mentales du CE2 sans le 2e groupe (programme du CM1) : C1, C2, C3, C4 et G5 (23/12/2026, demande de l'enseignante :
« pour que la carte dise la même chose que la séance »). La carte du CM1 (c1.py…), avec les mêmes remplacements que les pages d'observation
(dépôt edl, outils/vivantes/corrections_francais.py, CARTE).
Usage : python3 outils/lecons/g_cartes.py C1-CE2 C2-CE2 C3-CE2 C4-CE2 G5-CE2  → images/<id>.jpg, zones dans ZONES_NIV."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mapgen import build, TL, TC, TR
from clib import T, conj
_D = os.path.dirname(os.path.abspath(__file__))

def _cadres(fichier, titres, textes):
    """cadres du CM1, titres remplacés {id: titre}, textes remplacés {id: [(ancien, nouveau)]} (ancien = None : tout le cadre)"""
    src = open(os.path.join(_D, fichier), encoding='utf-8').read()
    ns = {'__file__': os.path.join(_D, fichier)}
    exec(src[:src.index("out, zones = build(")], ns)
    res = []
    for b in ns['boxes']:
        b = dict(b); b['title'] = titres.get(b['id'], b['title'])
        for a, n in textes.get(b['id'], []):
            if a is None: b['html'] = n; continue
            assert a in b['html'], (fichier, b['id'], a)
            b['html'] = b['html'].replace(a, n)
        reste = re.search(r'2e groupe|\b(fin|grand|rempl|chois)(i|is|it|iss\w+|ir\w*)\b', re.sub(r'<[^>]+>', '', b['title'] + b['html']).replace('finit par', ''))
        assert not reste, (fichier, b['id'], reste and reste[0])
        res.append(b)
    return res, ns['legend']

_jouer = f'''
  <div style="display:flex;gap:26px">{conj([("je","jou","e"),("tu","jou","es"),("il, elle","jou","e")],20)}
  {conj([("nous","jou","ons"),("vous","jou","ez"),("ils, elles","jou","ent")],20)}</div>
  <p class="small" style="margin:10px 0 0">Mêmes terminaisons pour <b>parler</b>, <b>danser</b>, <b>aimer</b>…</p>'''
boxes, legend = _cadres('c1.py', {'g2': 'Avec jouer'}, {'rad': [(f'fin{T("issez")}', f'jou{T("ez")}'), ('chanter, finir, prendre', 'chanter, faire, prendre')], 'g2': [(None, _jouer)]})
out, zones = build('C1-CE2', 'Le présent', 'Conjugaison — C1 — CE2', legend, boxes, title_size=40, legend_pos='right:18px;top:470px')

boxes, legend = _cadres('c2.py', {}, {'term': [(f'2e groupe : je finir{T("ai")}, nous grandir{T("ons")}', f'parler : je parler{T("ai")}, nous parler{T("ons")}')]})
out, zones = build('C2-CE2', 'Le futur<br>simple', 'Conjugaison — C2 — CE2', legend, boxes, title_size=38, legend_pos='right:18px;top:470px')

boxes, legend = _cadres('c3.py', {}, {'term': [(f'2e groupe : je finiss{T("ais")}, nous finiss{T("ions")}', f'parler : je parl{T("ais")}, nous parl{T("ions")}')], 'radical': [('nous finiss', 'nous jou'), ('je finiss', 'je jou')]})
out, zones = build('C3-CE2', 'L’imparfait', 'Conjugaison — C3 — CE2', legend, boxes, title_size=38, legend_pos='right:18px;top:470px')

boxes, legend = _cadres('c4.py', {}, {'deux': [(f'fin{T("i")}', f'dans{T("é")}')], 'neg': [(f'fin{T("i")}', f'dans{T("é")}')],
    'pp': [('<td>2e groupe</td>', '<td>à retenir</td>'), (f'finir <span class="arrow">→</span> fin{T("i")}', f'{T("fait")}, {T("dit")}, {T("pris")}'), (f'j’ai rempl{T("i")} <span class="arrow">→</span> remplir', f'j’ai jou{T("é")} <span class="arrow">→</span> jouer')]})
out, zones = build('C4-CE2', 'Le passé<br>composé', 'Conjugaison — C4 — CE2', legend, boxes, title_size=38, sub='avec avoir', legend_pos='right:18px;top:470px')

_er = '''
  <p class="txt">Le sujet change, la <b>terminaison</b> change.</p>
  <div class="ex" style="font-size:20px;line-height:1.5">je chant<b>e</b> · tu chant<b>es</b> · il chant<b>e</b><br>nous chant<b>ons</b> · vous chant<b>ez</b> · ils chant<b>ent</b></div>
  <p style="font-size:20px;margin:10px 0 6px">jouer, parler, danser, ranger, regarder…</p>
  <p style="font-size:20px;margin:0">À connaître : elle <b>est</b>, elles <b>sont</b> · il <b>a</b>, ils <b>ont</b>.</p>'''
boxes, legend = _cadres('g5.py', {'groupe2': 'Les verbes en -er'}, {'groupe2': [(None, _er)]})
out, zones = build('G5-CE2', 'L’accord<br>sujet-verbe', 'Grammaire — G5 — CE2', legend, boxes, title_size=38)
