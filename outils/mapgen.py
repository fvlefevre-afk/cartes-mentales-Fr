import os, math, subprocess
D = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(D, 'sortie'); os.makedirs(SORTIE, exist_ok=True)
CSS = open(os.path.join(D, 'common.css')).read()

PAL = {  # couleur: (bordure, fond, fond du titre)
    'vert': ('#23845a', '#eef8f1', '#cdeedb'),
    'bleu': ('#1f5fc4', '#eef4fd', '#d3e3fb'),
    'violet': ('#7b3fa0', '#f5effa', '#e6d6f3'),
    'orange': ('#e67e22', '#fff5ea', '#fde1c4'),
    'rouge': ('#c62828', '#fff3f2', '#fbd5d2'),
    'turquoise': ('#00838f', '#eaf7f8', '#cdeef1'),
    'rose': ('#c2185b', '#fdf0f5', '#fbe0ea'),
    'indigo': ('#5e35b1', '#f3effc', '#e0d7f6'),  # compléments d'objet (G6)
    'marron': ('#8d5524', '#faf3ec', '#eedccb'),  # compléments circonstanciels (G6)
    'or': ('#9a8400', '#fbf7da', '#f3e79a'),  # déterminant, couleur de son personnage (26/11/2026)
    'prune': ('#9c128f', '#fbeaf9', '#f1c6ec'),  # adjectif, couleur de son personnage (26/11/2026)
    'ciel': ('#0b8fd6', '#eaf6fd', '#c6e7fa'),  # déterminant, code des personnages (G4, 17/11/2026)
    'gris': ('#5f6b7a', '#f1f3f5', '#dde1e6'),  # cadre sans classe de mot (G4 « Variable ou invariable ? »)
}
# Positions standard (comme G3)
TL = (18, 86, 430, 330)
TC = (485, 44, 430, 288)
TR = (952, 86, 430, 330)
BL = (18, 568, 892, 350)
BR = (945, 568, 437, 350)
CX, CY = 700, 440


def branch(b, dy=0):
    l, t, w, h = b['geom']
    col = PAL[b['col']][0]
    bx = l + w / 2
    by = t + h if t < CY else t
    bx = min(max(bx, l + 60), l + w - 60)
    if t < CY and l < CX and l + w < CX:   # gauche haut
        ex, ey = l + w - 5, t + h * 0.65
    elif t < CY and l > CX:                # droite haut
        ex, ey = l + 5, t + h * 0.65
    elif t < CY:                            # centre haut
        ex, ey = CX, t + h - 5
    else:                                   # bas
        ex, ey = min(max(CX + (bx - CX) * 0.6, l + 80), l + w - 80), t + 5
    ang = math.atan2(ey - CY - dy, ex - CX)
    sx, sy = CX + 115 * math.cos(ang), CY + dy + 75 * math.sin(ang)
    mx, my = (sx + ex) / 2, (sy + ey) / 2
    return f'<path d="M{sx:.0f} {sy:.0f} Q{mx:.0f} {sy:.0f} {ex:.0f} {ey:.0f}" stroke="{col}"/>'


# Étiquette des cartes : toujours « CM1 » (04/11/2026, demande de l'enseignante : « plus aucune mention de CE2 ni de CM2 » dans les cartes du dossier
# cm1 simple niveau ; remplace l'étiquette « CE2 - CM1 - CM2 » / « CM1 - CM2 » des cartes partagées entre classes, mise le même jour). Les cartes qui ont
# une version par niveau (C6, C7, G2, G3, G6-CE2, C8-CM2…) gardent leur niveau.
CHIP_NIVEAUX = {}


def build(lid, titre, chip, legend, boxes, sub='', title_size=40, legend_pos='right:18px;top:12px', cloud_dy=0, extra_html=''):   # cloud_dy : descend le nuage central (et ses rayons, son titre) de cloud_dy px
    import re
    import codes_affiches; chip = codes_affiches.chip(lid, chip)   # CP et CE1 : code de compétence de Boussole
    if lid in CHIP_NIVEAUX: chip = re.sub(r'—\s*CM1\s*$', '— ' + CHIP_NIVEAUX[lid], chip)
    nb=lambda t: re.sub(r'« ', '«&nbsp;', re.sub(r' ([?!:;»])', r'&nbsp;\1', t))
    parts = []
    for b in boxes:
        b = dict(b, html=nb(b['html']), title=nb(b['title']))
        c, bg, hb = PAL[b['col']]
        k = c
        if 'pal' in b:   # couleurs plus soutenues, comme G1 : (bordure, fond, fond du titre, couleur des mots forts)
            c, bg, hb, k = b['pal']
        l, t, w, h = b['geom']
        extra = b.get('style', '')
        if 'ext' in b:   # cadre plein agrandi vers le haut de `ext` px (même haut que la zone cliquable en pointillés) ; le contenu garde sa place
            pad = int(re.search(r'padding-top:(\d+)px', extra).group(1)) if 'padding-top' in extra else 58
            extra = re.sub(r'padding-top:\d+px;?', '', extra) + f';padding-top:{pad + b["ext"]}px'
            t, h = t - b['ext'], h + b['ext']
        parts.append(f'<div class="box{" tint" if "pal" in b else ""}" style="--c:{c};--k:{k};--bg:{bg};--hb:{hb};left:{l}px;top:{t}px;width:{w}px;height:{h}px;{extra}"><h2 style="{b.get('hstyle','')}">{b["title"]}</h2>{b["html"]}</div>')
        if b.get('avatar'):
            who, x, y = b['avatar']
            pos = 'left:-14%;top:-6%;width:125%;height:125%' if who == 'girl' else 'left:-22%;top:-4%;width:130%;height:130%'
            parts.append(f'<div class="avw" style="--c:{c};left:{x}px;top:{y}px"><img src="file://{D}/img/G2_{who}.jpeg" style="{pos}"></div>')
    for b in boxes:   # images posées sur un cadre (dessins découpés de la carte d'origine, outils/img/g2/) : fig = (nom, x, y, largeur)
        for nom, x, y, w in b.get('figs', []):
            parts.append(f'<img src="file://{D}/img/g2/{nom}.png" style="position:absolute;left:{x}px;top:{y}px;width:{w}px">')
    branches = ''.join(branch(b, cloud_dy) for b in boxes)
    html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<svg class="bg" width="1400" height="933" viewBox="0 0 1400 933">
<g fill="none" stroke-width="7" stroke-linecap="round">{branches}</g>
<g transform="translate(0,{cloud_dy})"><g fill="#3b7dd8"><circle cx="620" cy="420" r="68"/><circle cx="700" cy="395" r="78"/><circle cx="785" cy="420" r="68"/><circle cx="600" cy="470" r="55"/><circle cx="700" cy="478" r="62"/><circle cx="805" cy="470" r="55"/></g>
<g fill="#eaf2fd"><circle cx="620" cy="420" r="64"/><circle cx="700" cy="395" r="74"/><circle cx="785" cy="420" r="64"/><circle cx="600" cy="470" r="51"/><circle cx="700" cy="478" r="58"/><circle cx="805" cy="470" r="51"/><rect x="600" y="410" width="205" height="80"/></g>
<g stroke-width="6" stroke-linecap="round"><path d="M520 400 l-26 -12" stroke="#f5b700"/><path d="M515 440 h-30" stroke="#e67e22"/><path d="M522 482 l-26 12" stroke="#c62828"/><path d="M880 400 l26 -12" stroke="#f5b700"/><path d="M885 440 h30" stroke="#23845a"/><path d="M878 482 l26 12" stroke="#7b3fa0"/></g></g>
</svg>
<div class="chip">{chip}</div>
<div class="title" style="font-size:{title_size}px;margin-top:{cloud_dy}px"><div>{titre}{f'<small>{sub}</small>' if sub else ''}</div></div>
{''.join(parts)}
{extra_html}
{f'<div style="position:absolute;{legend_pos};font-size:17px;background:#fff;border:2px solid #d8dde8;border-radius:14px;padding:2px 12px">{legend}</div>' if legend else ''}
</body></html>'''
    hp = os.path.join(SORTIE, f'{lid}map.html')
    open(hp, 'w').write(html)
    out = os.path.join(SORTIE, f'{lid}_carte.jpeg')
    subprocess.run(['python3', os.path.join(D, 'shot.py'), hp, out], check=True)
    zones = {}
    for b in boxes:
        l, t, w, h = b['geom']
        zones[b['id']] = [round(l / 14, 1), round((t - 24) / 9.33, 1), round(w / 14, 1), round((h + 24) / 9.33, 1)]
    return out, zones
