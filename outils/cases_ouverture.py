#!/usr/bin/env python3
"""⚙ Réglages : une case à cocher par ceinture pour l'ouvrir ou la fermer (28/11/2026, demande de l'enseignante : « ouvrir ou fermer l'accès aux ceintures juste en
cochant chacune d'elles »). Les boutons « Ouvrir » / « Fermer » sont retirés ; la date reste modifiable ; « Prévue » ne se montre que si la date a été changée.
Cocher : la date prévue si elle est passée, sinon aujourd'hui. Décocher : la date prévue si elle est à venir (l'ouverture prévue est gardée), sinon fermée.
Rejouable, sans effet s'il est déjà posé ; à lancer après date_prevue.py. Usage : python3 outils/cases_ouverture.py [fichier …]"""
import os, pathlib, re, sys
F = [pathlib.Path(x) for x in sys.argv[1:]] or [pathlib.Path(os.environ["HABILLAGE_FICHIER"]) if os.environ.get("HABILLAGE_FICHIER") else pathlib.Path(__file__).resolve().parent.parent / "index.html"]

CSS = """
/* cases d'ouverture (cases_ouverture.py) */
#regDlg .rg-l{grid-template-columns:minmax(0,1fr) 9.5rem 7.5rem 4.6rem}
#regDlg .rg-case{display:flex;align-items:center;gap:.6rem;cursor:pointer;padding:.15rem 0;margin:0;font-weight:400}
#regDlg .rg-case input{width:1.35rem;height:1.35rem;flex:none;margin:0;cursor:pointer;accent-color:#1b7a3a}
#regDlg .rg-case b{min-width:2.6rem}
#regDlg .rg-l button[data-rgp].egal{visibility:hidden}
@media(max-width:640px){#regDlg .rg-l{grid-template-columns:auto 1fr auto}#regDlg .rg-case{grid-column:1/-1}#regDlg .rg-l input[type=date],#regDlg .rg-l em{grid-column:auto}}
"""
AIDE = "<p class=\"rg-note\">Cochez une ceinture pour l’ouvrir, décochez-la pour la fermer.</p>"

for P in F:
    s = P.read_text(encoding="utf-8")
    if "data-rgco=" in s: print("déjà posé"); continue

    def une_fois(motif, par, nom):
        global s
        s2, n = re.subn(motif, par, s)
        if n != 1: sys.exit(f"{P.name} : « {nom} » trouvé {n} fois (attendu : 1)")
        s = s2

    # 1. la ligne d'une ceinture : case + code + titre, date, état, « Prévue »
    def ligne(m):
        q = m["q"]
        return (f'<div class="rg-l"><label class="rg-case"><input type="checkbox" data-rgco="${{{m["v"]}}}"${{ouv?{q} checked{q}:{q}{q}}} aria-label="Ouvrir ${{{m["v"]}}}"><b>${{{m["v"]}}}</b><span>{m["titre"]}</span></label>'
                f'{m["champ"]}{m["etat"]}<button type="button" data-rgp="${{{m["v"]}}}" class="${{d===((OUVERTURE_PREVUE[nivReg]||{{}})[{m["brut"]}]||{q}{q})?{q}egal{q}:{q}{q}}}" title="{m["bulle"]}">Prévue</button></div>')
    motif = (r'<div class="rg-l"><b>\$\{(?P<v>[ck])\}</b><span>(?P<titre>\$\{esc\([^}]*\)\})</span>(?P<champ><input type="date" [^>]*>)(?P<etat><em .*?</em>)'
             r'<button type="button" data-rgo="\$\{[ck]\}">Ouvrir</button><button type="button" data-rgf="\$\{[ck]\}">Fermer</button><button type="button" data-rgp="\$\{[ck]\}" title="(?P<bulle>[^"]*)">Prévue</button></div>')
    m0 = re.search(motif, s)
    if not m0: sys.exit(f"{P.name} : ligne d'une ceinture introuvable (lancer date_prevue.py avant)")
    simple = "dlg.addEventListener('change'" in s   # français : guillemets simples
    def ligne2(m):
        d = m.groupdict(); d["q"] = "'" if simple else '"'; d["brut"] = "code(t)" if simple else "c[1]"
        return ligne(d)
    une_fois(motif, ligne2, "ligne d'une ceinture")
    une_fois(r'<div class="rg-lst">', AIDE + '\n  <div class="rg-lst">', "liste")

    # 2. cocher / décocher
    q = "'" if simple else '"'
    gestion = (f"if(i.dataset.rgco!=null){{const c=i.dataset.rgco,p=(OUVERTURE_PREVUE[nivReg]||{{}})[c]||{q}{q},v=i.checked?(p&&p<=AUJ?p:AUJ):(p>AUJ?p:{q}{q});"
               f"BROUILLON.dates=BROUILLON.dates||{{}};(BROUILLON.dates[nivReg]=BROUILLON.dates[nivReg]||{{}})[c]=v;apres();"
               f"const n=dlg.querySelector(`[data-rgco=\"${{c}}\"]`);if(n)n.focus({{preventScroll:true}});return;}}\n  ")
    une_fois(r"( dlg\.addEventListener\([\"']change[\"'],e=>\{const i=e\.target;\n  )", lambda m: m[1] + gestion, "changement")
    # 3. présentation
    une_fois(r"(\.rg-l:last-child\{border-bottom:0\})", lambda m: m[1] + CSS, "style")
    P.write_text(s, encoding="utf-8"); print("posé")
