#!/usr/bin/env python3
"""Cartes de français COUPÉES (25/12/2026, règle de l'enseignante : « une ceinture = une carte = un numéro »).
La carte G3 portait deux numéros de Boussole (G4 · G8), au CE2, au CM1 et au CM2 ; la carte C6-CM2 aussi (C5·1 · C5·2). Chacune devient deux cartes, dans la copie rangée
pour Boussole SEULEMENT (`NUM_BOUSSOLE`, outils/numerotation_boussole.py). Ouverte ailleurs (en ligne, TABLEAU DE BORD de la clé), la page garde les cartes entières
jusqu'à la rentrée 2027 ; un lien vers une moitié y ouvre la carte entière. (La carte V6-7 du CP, elle, est coupée partout : V6-CP et V207-CP, lecons/cases_cp_ce1.py.)
  Chaîne des accords du CE2 (G7-CE2, G8 · G9 ; 25/12/2026, « coupe en deux ») : ses écrans du groupe nominal rejoignent G38-CE2, les autres G39-CE2 = G9 (la carte G5-CE2 et la chaîne) ; elle n'est plus montrée dans Boussole.
  G34 = G4 (le groupe nominal), G38 = G8 (les accords dans le GN) : CE2, CM1, CM2 ; C61-CM2 = C5·1, C62-CM2 = C5·2.
Rien n'est recopié : les écrans et leurs phrases sont pris dans les cartes entières quand la page s'ouvre. Corriger un exercice = corriger la carte entière.
Usage :  python3 outils/cartes_coupees.py --dessiner [ids]   → images/<id>.jpg, cartes-html/<id>.html, zones (outils/cartes_coupees_zones.json)
         python3 outils/cartes_coupees.py                    → pose le bloc /*CARTES-COUPEES*/ dans index.html (rejouable)"""
import json, os, re, shutil, sys
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..')
sys.path[:0] = [D, os.path.join(D, 'lecons')]
ZONES = os.path.join(D, 'cartes_coupees_zones.json')
COUL = {'bleu': '#1f5fc4', 'vert': '#23845a', 'violet': '#7b3fa0', 'orange': '#e67e22', 'rouge': '#c62828', 'gris': '#5f6b7a', 'nom': '#0a7d1c', 'adj': '#9c128f'}

def _li(sec, txt, *ex): return f'<li data-sec="{sec}">{txt}<span class="exs">' + ''.join(f'<i>{x}</i>' for x in ex) + '</span></li>'
def _box(cl, titre, *lis): return f'<div class="cm2-box{cl}"><h3>{titre}</h3><ul>' + ''.join(lis) + '</ul></div>'

def g34(niv):
    s = '' if niv == 'CM1' else '-' + niv; e = 'G3' + s; nom = 'nom' if niv == 'CE2' else 'nom noyau'
    ec = [(e, 'Des mots autour d’un nom', 'gn'), (e, 'Le déterminant', 'gn'), (e, 'Le mot le plus important', 'noyau'),
          (e, 'Le nom ne s’enlève pas' if niv == 'CE2' else 'Le noyau ne s’enlève pas', 'noyau'), (e, 'Il dit comment est le nom', 'adj'), (e, 'J’enrichis le GN', 'adj')]
    if niv == 'CM2': ec += [(e, 'Le complément du nom', 'adj'), (e, 'Épithète ou attribut ?', 'adj')]
    return dict(id='G34' + s, code='G34', de='G3', entiere=e, num='G4', f='G', niveau=niv, ceinture='Jaune', titre='Le groupe nominal', sous='déterminant, nom, adjectif' + (', complément du nom' if niv == 'CM2' else ''),
                sections=[('gn', 'Le GN, c’est…', 'gris'), ('noyau', 'Le ' + nom, 'nom'), ('adj', 'L’adjectif', 'adj')], ecrans=ec, retiens=['gn', 'noyau', 'adj'])

def g38(niv):
    s = '' if niv == 'CM1' else '-' + niv; e = 'G3' + s; nom = 'nom' if niv == 'CE2' else 'nom noyau'
    ec = [(e, 'Masculin ou féminin', 'genre'), (e, 'Des féminins qui s’entendent' if niv == 'CE2' else 'Des féminins qui changent', 'genre'), (e, 'Singulier ou pluriel', 'nombre'),
          (e, 'Des pluriels en x', 'att'), (e, 'Des pluriels en -aux', 'att'), (e, 'Des mots qui ne changent pas', 'att'), *([('G7-CE2', 'Le nom commande', 'verif'), ('G7-CE2', 'Deux adjectifs, un seul nom', 'verif')] if niv == 'CE2' else []), (e, 'Je vérifie les accords', 'verif')]
    fem = _li('genre', 'Au <b>féminin</b>, j’ajoute souvent <b>e</b>. Parfois, la fin du mot change.', 'un ami → une ami<b>e</b>', *(('joyeux → joy<b>euse</b>', 'lecteur → lec<b>trice</b>') if niv == 'CE2' else ('gros → gro<b>sse</b>', 'doux → dou<b>ce</b>')))
    lis = [fem, _li('nombre', 'Au <b>pluriel</b>, j’ajoute souvent <b>s</b>.', 'un chat → des chat<b>s</b>', 'le chat noir → le<b>s</b> chat<b>s</b> noir<b>s</b>'),
           _li('att', 'Attention : pluriel en <b>x</b>, <b>-al → -aux</b> ; déjà en -s, -x, -z : pas de changement.', 'un gâteau → des gâteau<b>x</b>', 'un cheval → des chev<b>aux</b>', 'un pays → des pays'),
           _li('verif', f'Le <b>{nom}</b> commande : le <b>déterminant</b> et l’<b>adjectif</b> s’accordent avec lui.', 'le petit chat → la petite chatte', 'une belle fleur → de belles fleurs')]
    if niv == 'CM2': lis.append(_li('verif', 'Le <b>complément du nom</b> ne s’accorde pas avec le nom noyau.', 'un pot <b>de confiture</b> → des pots <b>de confiture</b>'))
    return dict(id='G38' + s, code='G38', de='G3', entiere=e, num='G8', f='G', niveau=niv, ceinture='Jaune', titre='Les accords dans le groupe nominal', sous='masculin, féminin, singulier, pluriel',
                sections=[('genre', 'Masculin → féminin', 'bleu'), ('nombre', 'Singulier → pluriel', 'vert'), ('att', 'Attention !', 'rouge'), ('verif', f'Le {nom} commande', 'orange')], ecrans=ec,
                html=_box({'CE2': ' ce2', 'CM1': ' cm1', 'CM2': ''}[niv], {'CE2': 'Au CE2, je retiens', 'CM1': 'En CM1, je retiens', 'CM2': 'Je retiens'}[niv], *lis))

C61 = dict(id='C61-CM2', code='C61', de='C6', entiere='C6-CM2', num='C5·1', f='C', niveau='CM2', ceinture='Violette', titre='Les verbes irréguliers au présent', sous='aller, faire, dire, venir, pouvoir, vouloir, voir, prendre',
           sections=[('aller', 'aller, faire', 'bleu'), ('dire', 'dire, venir', 'vert'), ('pouvoir', 'pouvoir, vouloir', 'violet'), ('voir', 'voir, prendre', 'orange'), ('att', 'Attention !', 'rouge')],
           ecrans=[('C6', 'aller et faire', 'aller'), ('C6', 'dire et venir', 'dire'), ('C6', 'pouvoir et vouloir', 'pouvoir'), ('C6', 'voir et prendre', 'voir'), ('C6', 'Les pièges', 'att'), ('C6-CM2', 'Au présent', 'att')],
           retiens=['aller', 'dire', 'pouvoir', 'voir', 'att'], retiensDe='C6')
C62 = dict(id='C62-CM2', code='C62', de='C6', entiere='C6-CM2', num='C5·2', f='C', niveau='CM2', ceinture='Violette', titre='Les verbes irréguliers aux autres temps', sous='futur, imparfait, passé composé, plus-que-parfait, passé simple',
           sections=[('fi', 'Futur et imparfait', 'bleu'), ('pc', 'Passé composé', 'vert'), ('pqp', 'Plus-que-parfait', 'violet'), ('ps', 'Passé simple', 'rouge')],
           ecrans=[('C7', 'Au futur', 'fi'), ('C7', 'À l’imparfait', 'fi'), ('C6-CM2', 'Au futur et à l’imparfait', 'fi'), ('C7', 'Le participe passé', 'pc'), ('C7', 'Avec avoir ou être', 'pc'),
                   ('C6-CM2', 'Passé composé et plus-que-parfait', 'pqp'), ('C6-CM2', 'Au passé simple', 'ps')],
           html=_box('', 'Je retiens',
             _li('fi', '<b>Futur</b> : le radical change, la terminaison reste ; deux r à <i>pouvoir</i> et <i>voir</i>.', 'j’<b>ir</b>ai · je <b>fer</b>ai · je <b>viendr</b>ai', 'je pou<b>rr</b>ai · je ve<b>rr</b>ai'),
             _li('fi', '<b>Imparfait</b> : je pars du radical de <i>nous</i> au présent.', 'nous faisons → je <b>fais</b>ais', 'nous prenons → il <b>pren</b>ait'),
             _li('pc', '<b>Passé composé</b> : avoir ou être au présent + participe passé ; <i>aller</i> et <i>venir</i> se conjuguent avec être.', 'j’<b>ai</b> fait · il <b>a</b> pris', 'elle <b>est</b> venue'),
             _li('pqp', '<b>Plus-que-parfait</b> : avoir ou être à l’imparfait + participe passé.', 'j’<b>avais</b> fait · il <b>avait</b> pris', 'elle <b>était</b> venue'),
             _li('ps', '<b>Passé simple</b> : dans les récits, à la 3e personne.', 'il fit, ils firent · il alla, ils allèrent', 'il vint, ils vinrent · il prit, ils prirent')))
G39 = dict(id='G39-CE2', code='G39', de='G5', entiere='G5-CE2', aussi=[['G7', 'G7-CE2']], num='G9', f='G', niveau='CE2', ceinture='Verte', titre="L'accord sujet-verbe", sous='le verbe change avec le sujet ; toute la chaîne des accords',
           sections=[('regle', 'La règle', 'bleu'), ('pronom', 'Le sujet → un pronom', 'vert'), ('methode', 'Ma méthode', 'orange'), ('chaine', 'Toute la chaîne', 'rouge')],
           ecrans=[('G5-CE2', 'Le sujet commande le verbe', 'regle'), ('G5-CE2', 'Les terminaisons à connaître', 'regle'), ('G5-CE2', 'Je remplace le sujet', 'pronom'), ('G7-CE2', 'Le groupe sujet s’accorde', 'pronom', 'Deux sujets avec « et »'),
                   ('G5-CE2', 'Ma méthode en 4 étapes', 'methode'), ('G7-CE2', 'Le sujet commande le verbe', 'methode', 'Un sujet plus long'), ('G5-CE2', 'Je vérifie ma phrase', 'methode'), ('G7-CE2', 'Toute la chaîne', 'chaine'), ('G7-CE2', 'Je vérifie une phrase', 'chaine')],
           html=_box(' ce2', 'Au CE2, je retiens',
             _li('regle', 'Le <b>sujet</b> commande le <b>verbe</b>.', 'il chant<b>e</b>', 'tu chant<b>es</b>', 'ils chant<b>ent</b>'),
             _li('pronom', 'Je remplace le sujet par un pronom pour trouver la terminaison.', 'Les enfants (= <b>ils</b>) jouent.', 'Léa et moi (= <b>nous</b>) jouons.'),
             _li('chaine', '<b>Toute la chaîne</b> : j’accorde le groupe nominal, puis le verbe.', 'Le petit chat dort.', 'Les petit<b>s</b> chat<b>s</b> dorm<b>ent</b>.')))
CARTES = [f(n) for n in ('CE2', 'CM1', 'CM2') for f in (g34, g38)] + [G39, C61, C62]

# ---------------------------------------------------------------- dessin
def dessiner(c):
    import g_cartes as G, ce2_cadres as Q, g3_cartes as G3
    from mapgen import build as _b
    lid, niv, DEUX, DEUXUN = c['id'], c['niveau'], Q.DEUX_DEUX, Q.DEUX_UN
    Q.CARTES.setdefault(lid, None)      # texte agrandi au plus grand facteur qui laisse la place du nuage (auto)
    G.ZMAX.update({'C61-CM2': 1.05, 'C62-CM2': 1.3})
    e = lambda t: f'<span class="e">{t}</span>'; fl = '<span class="arrow">→</span>'; T = lambda t: f'<span class="t">{t}</span>'
    P = lambda t, st='': f'<p class="txt" style="font-size:20px;margin:0 0 4px;{st}">{t}</p>'
    X = lambda *l: '<div class="exl" style="font-size:20px;line-height:1.5;margin-top:4px">' + '<br>'.join(l) + '</div>'
    chip = f"{ {'G': 'Grammaire', 'C': 'Conjugaison'}[c['f']] } — {c['num']} — {niv}"
    pal = {'gris': G3.PAL_PERSO['gris'], 'nom': G3.PAL_PERSO['nom'], 'adj': G3.PAL_PERSO['adj']}
    if c['code'] == 'G34':
        rec = []
        vieux = G3.build; G3.build = lambda l, t, ch, leg, boxes, **k: rec.append((boxes, leg)) or ('', {})
        try: G3.carte(lid, chip, niv)
        finally: G3.build = vieux
        boxes = [dict(b) for b in rec[0][0] if b['id'] in ('gn', 'noyau', 'adj')]
        for b, g in zip(boxes, DEUXUN):
            l, t, w, h = b['geom']; b['figs'] = [(n, g[0] + g[2] - (l + w - x), g[1] + (y - t), z) for n, x, y, z in b.get('figs', [])]; b['geom'] = g
            b['html'] = b['html'].replace('text-align:center;padding:4px 10px;margin-top:6px', 'text-align:center;padding:4px 10px;margin-top:6px;line-height:1.95')   # deux noms entourés l'un sous l'autre
        a = [lid, 'Le groupe<br>nominal', chip, rec[0][1]]; kw = dict(sub='le GN', title_size=40, legend_pos='right:26px;top:14px')
        G.CSS_CARTE[lid] = G3.CSS_PERSO
    elif c['code'] == 'G38':
        nom = 'nom' if niv == 'CE2' else 'nom noyau'
        chg = (f'joyeux {fl} joyeu{e("se")} · lecteur {fl} lect{e("rice")}' if niv == 'CE2' else f'gros {fl} gro{e("sse")} · doux {fl} dou{e("ce")}')
        H = dict(genre=P(f'J’ajoute souvent un {e("e")}.') + X(f'un ami content {fl} un{e("e")} ami{e("e")} content{e("e")}') + P('Parfois, la fin du mot change :', 'margin-top:6px') + X(chg),
                 nombre=P(f'J’ajoute souvent un {e("s")}.') + X(f'le chat noir {fl} le{e("s")} chat{e("s")} noir{e("s")}', f'une fleur jaune {fl} de{e("s")} fleur{e("s")} jaune{e("s")}'),
                 att=f'<ul style="font-size:19px;line-height:1.35"><li>Pluriel en {e("x")} : des gâteau{e("x")}, des jeu{e("x")}.</li><li><b>-al</b> {fl} <b>-aux</b> : un cheval, des chev{e("aux")}.</li>'
                     f'<li>Déjà <b>-s, -x, -z</b> : une souris {fl} des souris.</li><li>Déjà <b>-e</b> au masculin : un vélo rouge {fl} une moto rouge.</li></ul>',
                 verif=P(f'Le <span class="d">déterminant</span> et l’<span class="a">adjectif</span> s’accordent avec le <b style="color:#0a7d1c">{nom}</b>.', 'padding-right:100px')
                       + X(f'<span class="d">des</span> <span class="n">fleurs</span> <span class="a">jaunes</span>') + (P('Le <b style="color:#5e35b1">complément du nom</b> ne s’accorde pas : des pots <b>de confiture</b>.', 'margin-top:6px') if niv == 'CM2' else ''))
        boxes = [dict(id=k, col=col, geom=g, title=t, html=H[k], style='padding-top:52px') for (k, t, col), g in zip(c['sections'], DEUX)]
        boxes[3]['avatar'] = ('girl', 1252, 600)
        boxes = G.style(boxes, lid); a = [lid, 'Les accords<br>dans le GN', chip, f'<span class="d">dét.</span> · <b style="color:#0a7d1c">{nom}</b> · <span class="a">adjectif</span>']
        kw = dict(sub='', title_size=36, legend_pos='left:50%;transform:translateX(-50%);top:8px'); G.CSS_CARTE[lid] = G3.CSS_PERSO
    elif c['code'] == 'G39':
        b5, a, kw = G.lire_carte('G5-CE2'); b7 = {b['id']: b for b in G.lire_carte('G7-CE2')[0]}; P5 = {b['id']: b for b in b5}
        P5['methode'] = dict(P5['methode'], html=P5['methode']['html'].split('<div class="ex"')[0], avatar=('boy', 546, 610))
        ch = b7['chaine']['html']; k = ch.index('<p class="txt" style="text-align:center;margin-top:10px">'); f = ch.index('<div class="ex" style="text-align:center;font-size:20px')
        H = dict(P5, chaine=dict(b7['chaine'], col='rouge', title='Toute la chaîne', html=ch[:k] + ch[f:]))
        boxes = G.style([dict(H[i], geom=g) for i, g in zip(('regle', 'pronom', 'methode', 'chaine'), DEUX)], lid)
        a = [lid, a[1], chip, G.lire_carte('G7-CE2')[1][3]]; kw = dict(kw, legend_pos='left:50%;transform:translateX(-50%);top:8px'); G.CSS_CARTE[lid] = G.CSS_CARTE.get('G7-CE2')
    elif c['code'] == 'C61':
        boxes, a, kw = G.lire_carte('C6'); boxes = [{k: v for k, v in b.items() if (b['id'], k) != ('att', 'avatar')} for b in boxes]; boxes = G.style(boxes, lid); a = list(a); a[0], a[2] = lid, chip
    else:
        H = dict(fi=P('<b>Futur</b> : le radical change.') + X(f'j’i{T("rai")} · je fe{T("rai")} · je viend{T("rai")} · je pour{T("rai")}') + P('<b>Imparfait</b> : je pars de « nous » au présent.', 'margin-top:6px') + X(f'nous fais<b>ons</b> {fl} je fais{T("ais")}'),
                 pc=P('avoir ou être <b>au présent</b> + participe passé') + X('j’<b>ai</b> fait · il <b>a</b> dit · tu <b>as</b> pris', 'il <b>a</b> vu · il <b>a</b> pu · il <b>a</b> voulu', 'je <b>suis</b> allé · elle <b>est</b> venue'),
                 pqp=P('avoir ou être <b>à l’imparfait</b> + participe passé', 'padding-right:20px') + X('j’<b>avais</b> fait · il <b>avait</b> dit', 'elle <b>était</b> venue · ils <b>étaient</b> allés'),
                 ps=P('Dans les récits, à la 3<sup>e</sup> personne') + X('il fit, ils firent · il dit, ils dirent · il vit, ils virent', 'il alla, ils allèrent · il vint, ils vinrent', 'il prit, ils prirent · il put · il voulut'))
        boxes = G.style([dict(id=k, col=col, geom=g, title=t, html=H[k], style='padding-top:52px') for (k, t, col), g in zip(c['sections'], DEUX)], lid)
        a = [lid, 'Les verbes<br>irréguliers', chip, '<span class="t">terminaison</span>']; kw = dict(sub='aux autres temps', title_size=34, legend_pos='left:50%;transform:translateX(-50%);top:8px')
    z = G.auto(lid, a, kw, boxes)
    shutil.copy(os.path.join(D, 'sortie', f'{lid}_carte.jpeg'), os.path.join(R, 'images', f'{lid}.jpg')); G.garder_html(lid)
    return z

# ---------------------------------------------------------------- bloc d'index.html
JS = r"""const COUPEES=[];CARTES_COUPEES.forEach(c=>{const ec=[],B={};
  c.ecrans.forEach(([id,titre,sec,neuf])=>{const e=(LESSONS[id]||{ecrans:[]}).ecrans.find(x=>x.titre===titre);if(!e){console.error('carte coupée : écran introuvable',c.id,id,titre);return;}
    ec.push(Object.assign({},e,{sec},neuf?{titre:neuf}:{}));const b=(BANQUE_ECRANS[id]||{})[titre];if(b)B[neuf||titre]=b;});
  let html=c.html||'';if(c.retiens){const T=document.createElement('template');T.innerHTML=contenuRetiens(TRACES.find(t=>t.id===(c.retiensDe||c.entiere)));
    T.content.querySelectorAll('li[data-sec]').forEach(l=>{if(!c.retiens.includes(l.dataset.sec))l.remove();});html=T.innerHTML;if(c.niveau==='CM2')html=html.replace('En CM1, je retiens','Je retiens');}
  LESSONS[c.id]={sections:c.sections.map(([id,nom,couleur,zone])=>({id,nom,couleur,zone})),ecrans:ec};BANQUE_ECRANS[c.id]=B;CODE_AFFICHE[c.id]=c.num;
  COUPEES.push(Object.assign({id:c.id,f:c.f,lesson:true,ceinture:c.ceinture,titre:c.titre,sous:c.sous,html,moitieDe:c.de},c.id===c.code?{}:{niveau:c.niveau,code:c.code}));});
if(NUM_BOUSSOLE){const W=new Set(CARTES_COUPEES.map(c=>c.entiere));[...W].forEach(id=>{const k=TRACES.findIndex(t=>t.id===id);if(k>=0)TRACES.splice(k,1,...COUPEES.filter((_,n)=>CARTES_COUPEES[n].entiere===id));});
  CARTES_COUPEES.forEach(c=>(c.aussi||[]).forEach(([,id])=>{const k=TRACES.findIndex(t=>t.id===id);if(k>=0)TRACES.splice(k,1);}));}
/* adresses : dans Boussole, l'ancienne carte entière ouvre sa première moitié ; ailleurs, une moitié ouvre la carte entière */
function lienCoupe(h){const t=h.match(/^#t=([^/]+)/),m=h.match(/^#([A-Z]\d+)(?:&niveau=(CP|CE1|CE2|CM1|CM2))?(&seance)?$/),n=m&&(m[2]||niveauChoisi());
  if(NUM_BOUSSOLE){const c=CARTES_COUPEES.find(c=>[[c.de,c.entiere],...(c.aussi||[])].some(([k,id])=>t?id===decodeURIComponent(t[1]):m&&k===m[1]&&c.niveau===n));return !c?h:t?'#t='+c.id:h.replace('#'+m[1],'#'+c.code);}
  const c=CARTES_COUPEES.find(c=>t?c.id===decodeURIComponent(t[1]):m&&c.code===m[1]);return !c?h:t?'#t='+c.entiere:h.replace('#'+c.code,'#'+c.de);}"""

def poser():
    import inspect
    Z = json.load(open(ZONES, encoding='utf-8')); P = os.path.join(R, 'index.html'); s = open(P, encoding='utf-8').read(); s0 = s
    data = [dict(c, sections=[(k, n, COUL[col], Z[c['id']][k]) for k, n, col in c['sections']]) for c in CARTES]
    bloc = '/*CARTES-COUPEES*/const CARTES_COUPEES=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n' + JS + '/*CARTES-COUPEES-FIN*/'
    if '/*CARTES-COUPEES*/' in s: s = re.sub(r'/\*CARTES-COUPEES\*/.*?/\*CARTES-COUPEES-FIN\*/', lambda m: bloc, s, flags=re.S)
    else:
        a = 'const order=FAMILLES.flatMap('; assert s.count(a) == 1; s = s.replace(a, bloc + '\n' + a)
    for vieux, neuf in [
        ("return r[c]||'';}return (OUVERTURE_PREVUE[n]||{})[c]||'';};", "return r[c]||'';}return (OUVERTURE_PREVUE[n]||{})[c]||(t.moitieDe?dateOuverture(Object.assign({},t,{code:t.moitieDe,moitieDe:''})):'');};"),
        ("function render(){\n  const h=location.hash;", "function render(){\n  const h=lienCoupe(location.hash);if(h!==location.hash){location.replace(h);return;}"),
        ("s=s.split('\"noyau\"').join('\"§§noyau§§\"');X.mots.forEach(([a,b])=>{s=s.split(a).join(b);});return s.split('\"§§noyau§§\"').join('\"noyau\"');", "s=s.split('\"noyau\"').join('\"§§N§§\"');X.mots.forEach(([a,b])=>{s=s.split(a).join(b);});return s.split('\"§§N§§\"').join('\"noyau\"');"),
        (":is(.lecon-G3,.lecon-G7){", ":is(.lecon-G3,.lecon-G34,.lecon-G38,.lecon-G7){"), (":is(.lecon-G3,.lecon-G7) .circ{", ":is(.lecon-G3,.lecon-G34,.lecon-G38,.lecon-G7) .circ{")]:
        if neuf in s: continue
        assert s.count(vieux) == 1, ('motif introuvable dans index.html', vieux[:70], s.count(vieux)); s = s.replace(vieux, neuf)
    k = s.index('const IMG='); f = s.index('\n', k); IMG = json.loads(s[k + 10:f].rstrip().rstrip(';'))
    for c in CARTES: IMG[c['id']] = {'carte': f"images/{c['id']}.jpg", 'girl': IMG['G2']['girl'], 'boy': IMG['G2']['boy']}
    s = s[:k] + 'const IMG=' + json.dumps(IMG, ensure_ascii=False) + ';' + s[f:]
    if s != s0: open(P, 'w', encoding='utf-8').write(s)
    print('cartes coupées posées :', len(CARTES), '(modifié)' if s != s0 else '(déjà à jour)')

if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['--dessiner']:
        import fcntl
        for c in CARTES:
            if A[1:] and c['id'] not in A[1:]: continue
            z = dessiner(c)
            with open(ZONES + '.verrou', 'w') as v:      # plusieurs dessins à la fois : une écriture à la fois
                fcntl.flock(v, fcntl.LOCK_EX); Z = json.load(open(ZONES)) if os.path.exists(ZONES) else {}; Z[c['id']] = z
                json.dump(dict(sorted(Z.items())), open(ZONES, 'w'), ensure_ascii=False, indent=1)
        if os.path.exists(ZONES + '.verrou'): os.remove(ZONES + '.verrou')
    else:
        poser(); import subprocess; subprocess.run([sys.executable, os.path.join(D, 'integrer_images.py')], check=True)
