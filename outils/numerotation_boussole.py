#!/usr/bin/env python3
"""Numérotation de Boussole dans la copie des cartes rangée pour Boussole (19/12/2026, demande de l'enseignante : « une seule page du CP au CM2 », « la numérotation en vigueur
avec Boussole : G1 même compétence pour les 5 niveaux »).
Quand la page est ouverte depuis un dossier « BOUSSOLE » (clé USB : BOUSSOLE/Ressources/Cartes interactives, en file:) — et SEULEMENT là (`NUM_BOUSSOLE`) :
  - toutes les cartes affichent le code de COMPÉTENCE de Boussole, au niveau de la carte (ancienne carte G3 au CE2 → « G4 · G8 » ; O3 au CM1 → « O1·2 », comme au CE2 : un point = une étape de la case) ;
    les cartes du CP, du CE1 et celles écrites pour Boussole l'affichaient déjà (CODE_AFFICHE, outils/codes_affiches.py) ;
  - l'étiquette dessinée en haut à gauche de l'image de la carte est recouverte par une étiquette au même endroit (`chipBou`, géométrie de CHIP_CM2) ;
  - les cinq niveaux sont montrés (CP, CE1, CE2, CM1, CM2).
Ouverte ailleurs (TABLEAU DE BORD de la clé, en ligne), rien ne change : anciens codes au CE2, CM1, CM2 jusqu'à la rentrée 2027 (décision du 16/12/2026).
UNE COMPÉTENCE = UN NUMÉRO (24/12/2026, règle de l'enseignante) : les révisions du CM en orthographe portent le numéro du CE2 (O1·1 à O1·5, O2, plus O4·x) ;
« La chaîne des accords » du CM = G10 (accord du participe passé, 25/12/2026, choix de l'enseignante) ; celle du CE2 est partagée entre G8 et G9 (cartes_coupees.py) ; homonymes = V6·2 à tous les niveaux, polysémie = V6·1 au CM ; verbes irréguliers du CM2 = C5·1 · C5·2.
Table CODE_COMPETENCE (clé « code interne|niveau ») : calculée dans Boussole (rcpAncienVersNouveau puis codeAffCeint, 19/12/2026) ; homophones (H) : gardent leur code (règle de Boussole).
Les noms internes ne changent pas (id, code, adresses, dates, résultats, liens de Boussole et des pages vivantes).
Usage : python3 outils/numerotation_boussole.py      (rejouable ; à relancer si un outil réécrit codeAff, niveauVisible ou chipCM2)"""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent

CODE_COMPETENCE = {
 "G1|CE2": "G1·1", "G1|CM1": "G1", "G1|CM2": "G1", "G2|CE2": "G2", "G2|CM1": "G2", "G2|CM2": "G2", "G3|CE2": "G4 · G8", "G3|CM1": "G4 · G8", "G3|CM2": "G4 · G8",
 "G4|CE2": "G3", "G4|CM1": "G3", "G4|CM2": "G3", "G5|CE2": "G9", "G5|CM1": "G9", "G5|CM2": "G9", "G6|CE2": "G1·2", "G6|CM1": "G5", "G6|CM2": "G5",
 "G7|CE2": "G8 · G9", "G7|CM1": "G10", "G7|CM2": "G10",
 "C1|CE2": "C1", "C1|CM1": "C1", "C1|CM2": "C1", "C2|CE2": "C2", "C2|CM1": "C2", "C2|CM2": "C2", "C3|CE2": "C3", "C3|CM1": "C3", "C3|CM2": "C3",
 "C4|CE2": "C4·1", "C4|CM1": "C4·1", "C4|CM2": "C4·1", "C5|CE2": "C4·2", "C5|CM1": "C4·2", "C5|CM2": "C4·2", "C6|CE2": "C5·1", "C6|CM1": "C5·1", "C6|CM2": "C5·1",
 "C7|CE2": "C5·2", "C7|CM1": "C5·2", "C7|CM2": "C5·2", "C8|CM2": "C7", "C9|CM2": "C8",
 "O1|CE2": "O1·1", "O1|CM1": "O1·1", "O1|CM2": "O1·1", "O2|CE2": "O2", "O2|CM1": "O2", "O2|CM2": "O2", "O3|CE2": "O1·2", "O3|CM1": "O1·2", "O3|CM2": "O1·2",
 "O4|CE2": "O1·3", "O4|CM1": "O1·3", "O4|CM2": "O1·3", "O5|CE2": "O1·4", "O5|CM1": "O1·4", "O5|CM2": "O1·4", "O6|CE2": "O1·5", "O6|CM1": "O1·5", "O6|CM2": "O1·5",
 "O7|CE2": "O3", "O7|CM1": "O3", "O7|CM2": "O3", "O8|CM1": "O6·1", "O8|CM2": "O6·1", "O9|CM1": "O6·2", "O9|CM2": "O6·2", "O10|CM1": "O6·3", "O10|CM2": "O6·3",
 "O11|CM1": "O6·4", "O11|CM2": "O6·4", "O12|CM1": "O6·5", "O12|CM2": "O6·5",
 "V1|CE2": "V1", "V1|CM1": "V1", "V1|CM2": "V1", "V2|CE2": "V2", "V2|CM1": "V2", "V2|CM2": "V2", "V3|CE2": "V4", "V3|CM1": "V4", "V3|CM2": "V4",
 "V4|CE2": "V3", "V4|CM1": "V3", "V4|CM2": "V3", "V5|CE2": "V5", "V5|CM1": "V5", "V5|CM2": "V5", "V6|CE2": "V6·2", "V6|CM1": "V6·2", "V6|CM2": "V6·2",
 # une carte écrite pour Boussole, par son identifiant : elle passe avant CODE_AFFICHE
 "V406": "V6·1", "V506-CM2": "V6·1", "C6-CM2": "C5·1 · C5·2",
}

BLOC = ("/*NUM-BOUSSOLE*/const NUM_BOUSSOLE=location.protocol==='file:'&&/\\/BOUSSOLE\\//i.test(decodeURIComponent(location.pathname));"
        "const CODE_COMPETENCE=" + json.dumps(CODE_COMPETENCE, ensure_ascii=False, separators=(",", ":")) + ";"
        "const DOM_NOM={G:'Grammaire',C:'Conjugaison',O:'Orthographe',V:'Vocabulaire',H:'Homophones'};"
        "function chipBou(t){const b=t.copieDe||t.id,c=CHIP_CM2[b]||[13,9,330,47,(DOM_NOM[code(t)[0]]||'')+' — ','',20],n=t.niveau||niveauChoisi(),d=c[4].split(' — ')[0];"
        "return `<span class=\"chip2 ${c[5]}\" style=\"left:${c[0]/14}%;top:${c[1]/9.33}%;min-width:${c[2]/14}%;height:${c[3]/9.33}%;font-size:${c[6]/14}cqw;padding:0 .8cqw;white-space:nowrap\">${esc(d+' — '+codeAff(t)+' — '+n)}</span>`;}"
        "/*NUM-BOUSSOLE-FIN*/")

REMPL = [
    ("const codeAff=t=>CODE_AFFICHE[t.id]||(NUM_BOUSSOLE&&CODE_COMPETENCE[code(t)+'|'+(t.niveau||niveauChoisi())])||code(t);",
     "const codeAff=t=>(NUM_BOUSSOLE&&CODE_COMPETENCE[t.id])||CODE_AFFICHE[t.id]||(NUM_BOUSSOLE&&CODE_COMPETENCE[code(t)+'|'+(t.niveau||niveauChoisi())])||code(t);"),
    ("niveauVisible=n=>ENSEIGNANT||classesVis().includes(n)",
     "niveauVisible=n=>ENSEIGNANT||NUM_BOUSSOLE||classesVis().includes(n)"),
    ("function chipCM2(t){if(NUM_BOUSSOLE&&!CODE_AFFICHE[t.id])return chipBou(t);if((t.niveau||'CM1')==='CM1')return '';",
     "function chipCM2(t){if(NUM_BOUSSOLE&&(CODE_COMPETENCE[t.id]||!CODE_AFFICHE[t.id]))return chipBou(t);if((t.niveau||'CM1')==='CM1')return '';"),
]

def main():
    P = R / "index.html"; s = P.read_text(encoding="utf-8")
    if "/*NUM-BOUSSOLE*/" in s:
        s, n = re.subn(r"/\*NUM-BOUSSOLE\*/.*?/\*NUM-BOUSSOLE-FIN\*/", lambda m: BLOC, s, flags=re.S)
    else:
        a = "/*CODES-AFFICHES-FIN*/"
        if s.count(a) != 1: sys.exit("repère /*CODES-AFFICHES-FIN*/ introuvable")
        s = s.replace(a, a + BLOC)
    for vieux, neuf in REMPL:
        if neuf in s: continue
        if s.count(vieux) != 1: sys.exit("motif introuvable (un outil a changé la page ?) : " + vieux[:60])
        s = s.replace(vieux, neuf)
    P.write_text(s, encoding="utf-8")
    print("numérotation de Boussole posée (", len(CODE_COMPETENCE), "codes )")

if __name__ == "__main__":
    main()
