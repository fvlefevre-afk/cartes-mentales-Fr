#!/usr/bin/env python3
"""Imprimer les cartes, deux par feuille A4 portrait (24/12/2026, demande de l'enseignante).
Pose dans la page le bloc /*IMPRESSION-CARTES*/ … /*IMPRESSION-CARTES-FIN*/ : impression_site.js (propre à cette page) puis impression_cartes.js
(le même dans les cartes de français et de maths : le garder identique dans les deux dépôts). Accès enseignant seulement.
Rejouable : modifier les deux .js, jamais le bloc dans index.html, puis relancer. Usage : python3 impression_cartes.py [fichier …]"""
import os, pathlib, sys

ICI = pathlib.Path(__file__).resolve().parent
DEB, FIN = "/*IMPRESSION-CARTES*/", "/*IMPRESSION-CARTES-FIN*/"
MATHS = (ICI / "cases_ouverture.py").exists() and ICI.name == "outils-dev"

def bloc():
    code = "\n".join((ICI / f).read_text(encoding="utf8").strip() for f in ("impression_site.js", "impression_cartes.js"))
    if "</script" in code: sys.exit("« </script » interdit dans le bloc")
    if MATHS: suite = """
{const r=majRail;majRail=function(id){r(id);const z=document.getElementById("rail");if(z&&!z.hidden)IMPR.rail(z,"carte");};
const s=construireSommaire;construireSommaire=function(){s();IMPR.rail(document.getElementById("domBtns"),"choix");};
const m=menuEnseignant;menuEnseignant=function(){m();IMPR.menu();};
IMPR.rail(document.getElementById("domBtns"),"choix");const z=document.getElementById("rail");if(z&&!z.hidden)IMPR.rail(z,"carte");}"""
    else: suite = """
{const r=majRail;majRail=function(t){r(t);const z=document.getElementById("rail");if(z&&!z.hidden)IMPR.rail(z,z.dataset.mode==="lecon"?"carte":"choix");};
const m=menuEnseignant;menuEnseignant=function(){m();IMPR.menu();};}"""
    return DEB + "\n" + code + suite + "\n" + FIN

def poser(f):
    s = f.read_text(encoding="utf8")
    if MATHS:
        A, B = '<script id="impressionCartes">', "</script>\n"
        if A in s:
            a = s.index(A); s = s[:a] + s[s.index(FIN + B, a) + len(FIN + B):]
        i = s.find("<!--ACCES-ACCUEIL-DEBUT-->")
        if i < 0: i = s.rfind("</body>")
        nv = s[:i] + A + bloc() + B + s[i:]
    else:
        if DEB in s:
            a = s.index(DEB); s = s[:a] + s[s.index(FIN, a) + len(FIN) + 1:]
        r = "load();render();\n})();"      # fin du script de la page : tout ce dont le bloc a besoin est déjà défini
        if s.count(r) != 1: sys.exit("page non reconnue : %s" % f)
        nv = s.replace(r, bloc() + "\n" + r)
    f.write_text(nv, encoding="utf8")
    print("impression des cartes :", f)

if __name__ == "__main__":
    for f in sys.argv[1:] or [os.environ.get("HABILLAGE_FICHIER") or ICI.parent / "index.html"]:
        poser(pathlib.Path(f))
