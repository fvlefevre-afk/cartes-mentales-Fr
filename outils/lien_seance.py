#!/usr/bin/env python3
"""Leçon ouverte depuis une page d'observation ou d'entraînement collectif (28/11/2026, demande de l'enseignante, idée 374 du tableau de bord) : l'adresse « #G5&niveau=CM1&seance » ouvre la leçon
même avant sa date et même pour une classe non montrée aux élèves, dans cet onglet seulement. Uniquement quand la page est lue sur l'ordinateur ou la clé (file:) : en ligne, rien ne change pour les élèves.
Rejouable (sans effet s'il est déjà posé). Usage : python3 outils/lien_seance.py [fichier …]"""
import pathlib, sys

MATIERE = "francais"
SEANCE = ('/*SEANCE*/ /* leçon ouverte par le lien d\'une page de séance (outils/lien_seance.py) : cet onglet seulement, jamais en ligne */\n'
          'const SEANCE=(()=>{try{return new Set(JSON.parse(sessionStorage.getItem("%s-seance")||"[]"));}catch(e){return new Set();}})();\n'
          'const ouvrirSeance=id=>{SEANCE.add(id);try{sessionStorage.setItem("%s-seance",JSON.stringify([...SEANCE]));}catch(e){}};\n'
          '/*SEANCE-FIN*/\n') % (MATIERE, MATIERE)

REMPLACE = [
    ('const ENSEIGNANT=ENS_REEL&&!APERCU;\n', 'const ENSEIGNANT=ENS_REEL&&!APERCU;\n' + SEANCE),
    ('const ouverte=t=>{if(ENSEIGNANT)return true;', 'const ouverte=t=>{if(ENSEIGNANT||(location.protocol==="file:"&&SEANCE.has(t.id)))return true;'),
    (r"""const m=h.match(/^#([A-Z]\d+)(?:&niveau=(CE2|CM1|CM2))?$/);if(m){const n=niveauChoisi(),mv=m[2]&&niveauVisible(m[2])?m[2]:n,""",
     r"""const m=h.match(/^#([A-Z]\d+)(?:&niveau=(CE2|CM1|CM2))?(&seance)?$/);if(m){const s=!!m[3]&&location.protocol==='file:',n=niveauChoisi(),mv=m[2]&&(s||niveauVisible(m[2]))?m[2]:n,"""),
    ('TRACES.find(x=>code(x)===m[1]&&hasTrace(x)&&niveauVisible(niveauDe(x)));if(t){', 'TRACES.find(x=>code(x)===m[1]&&hasTrace(x)&&(s||niveauVisible(niveauDe(x))));if(t){if(s)ouvrirSeance(t.id);'),
]

def poser(f):
    t = f.read_text(encoding="utf8")
    if "/*SEANCE*/" in t:
        print("lien de séance déjà posé :", f.name); return
    for avant, apres in REMPLACE:
        if t.count(avant) != 1:
            sys.exit("page non reconnue (%s) : %s" % (avant[:50], f))
        t = t.replace(avant, apres)
    f.write_text(t, encoding="utf8")
    print("lien de séance posé :", f.name)

if __name__ == "__main__":
    for f in [pathlib.Path(x) for x in sys.argv[1:]] or [pathlib.Path(__file__).resolve().parent.parent / "index.html"]:
        poser(f)
