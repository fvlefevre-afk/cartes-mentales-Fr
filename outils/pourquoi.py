#!/usr/bin/env python3
"""Met dans index.html le bloc /*POURQUOI-JS*/…/*POURQUOI-JS-FIN*/ (« pourquoi c'est faux » : outils/pourquoi/*.txt puis regles-*.js) et ses points d'accroche dans startAtoi.
À relancer après toute modification d'outils/pourquoi/ (relance sans effet sinon), puis : node outils/verifier_pourquoi.mjs.  --check : dit seulement si index.html est à jour."""
import json, pathlib, re, sys
ICI = pathlib.Path(__file__).resolve().parent; D = ICI/"pourquoi"; p = ICI.parent/"index.html"
lire = lambda f: (D/f).read_text(encoding="utf-8").strip()
js = lambda t: json.dumps(t, ensure_ascii=False)
bloc = ("/*POURQUOI-JS*/\nconst POURQUOI=(()=>{\nconst MAL_TXT=" + js(" ".join(lire("mal-ecrites.txt").split("\n"))) + ",FORMES_TXT=" + js(lire("formes.txt")) + ",RAISONS_TXT=" + js(lire("raisons.txt")) + ";\n"
        + "\n".join(f.read_text(encoding="utf-8") for f in sorted(D.glob("regles-*.js"))) + "return {raison,raisonClic,raisonOrdre,pour,dire};\n})();\nCartesExo.pourquoi=POURQUOI;   /* pour les tests automatiques */\n/*POURQUOI-JS-FIN*/\n")
avant = s = p.read_text(encoding="utf-8")
s = re.sub(r"/\*POURQUOI-JS\*/\n.*?/\*POURQUOI-JS-FIN\*/\n", "", s, flags=re.S)
ancre = "/* Couleurs des classes de mots (17/11/2026"
assert s.count(ancre) == 1
i = s.index(ancre); s = s[:i] + bloc + s[i:]
# points d'accroche : (texte d'origine, texte posé) ; le moteur commun (BIB-JS) n'est pas touché
O = "id:t.id,titre:e.titre,niv:niveauDe(t),p:(A&&A.p)||''"
ACCROCHES = [
 ("reveler:()=>{ if(k) revele(k); }});\n    }",
  "reveler:()=>{ if(k) revele(k); }});\n      /* pourquoi c'est faux (25/12/2026) : raison propre à la réponse choisie, outils/pourquoi/ */\n"
  "      const o={"+O+",k}; if(cur.t==='o'){ o.mots=rep.map(c=>c.mot); o.cible=cibleMots; } else if(cur.t==='s') o.ecrit=el.value; else { o.n=+el.dataset.n; o.jeton=toks[o.n]; o.jetons=toks; }\n"
  "      POURQUOI.dire(ctx,POURQUOI.pour(o),ctx.erreurs()>=2||mode==='aide',k&&k.choose?k.choose[k.ok]:'');\n    }"),
 ("montre=c[0].t;", "montre=c[0].t; cur.jeton=c[0];"),
 ("montre=cur.juste?k.choose[k.ok]:pick(mauv);", "montre=cur.juste?k.choose[k.ok]:pick(mauv); cur.n=k.choose.indexOf(montre);"),
 ("ctx.faute(cur.juste?'Regarde bien : sa réponse est juste.':'Regarde bien : sa réponse est fausse.'); }",
  "ctx.faute(cur.juste?'Regarde bien : sa réponse est juste.':'Regarde bien : sa réponse est fausse.');\n"
  "          if(!cur.juste){ const m=POURQUOI.pour({"+O+",k:tasks[0],n:cur.n,jeton:cur.jeton,jetons:toks}); if(m) POURQUOI.dire(ctx,'Sa réponse est fausse. '+m); } }"),
 (".stage{position:relative}.lire-st{", ".fb-lire{font-size:1.15rem;line-height:1;padding:.25rem .4rem;margin-left:.3rem;border:2px solid #cfd6e4;border-radius:.6rem;background:#fff;cursor:pointer;vertical-align:middle}\n.stage{position:relative}.lire-st{"),
]
for a, b in ACCROCHES:
    if s.count(b) == 1: continue
    assert s.count(a) == 1, a
    s = s.replace(a, b)
if "--check" in sys.argv:
    print("pourquoi : à jour" if s == avant else "pourquoi : index.html n'est pas à jour, lancer python3 outils/pourquoi.py"); sys.exit(s != avant)
p.write_text(s, encoding="utf-8"); print("pourquoi : bloc posé (%d Ko)" % (len(bloc.encode())//1024))
