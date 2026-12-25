#!/usr/bin/env python3
"""« Pourquoi c'est faux », dans le vrai navigateur : python3 outils/tester_pourquoi.py [leçons]. Sur chaque écran, en « Seul » et « Je corrige », répond faux exprès (choix, clic sur un mot,
étiquettes en désordre, dictée) et vérifie que la bulle dit la raison calculée par CartesExo.pourquoi, avec son bouton 🔊, sans la bonne réponse au premier essai."""
import datetime, os, sys, collections
from playwright.sync_api import sync_playwright
f = 'file://' + os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'))
ids = sys.argv[1:] or ['C1-CP', 'V2-CP', 'O1-CP', 'C2-CE1', 'G3-CE1', 'O6-CE1', 'G3-CE2', 'C3-CE2', 'O4-CE2', 'H1', 'G3', 'C405', 'V406', 'O6', 'H5-CM2', 'C5-CM2', 'G5-CM2']
FAUX = r"""()=>{ const s=CartesExo.derniere,c=s.cur(),box=document.querySelector('.atoi'),k=c.a&&c.a.tasks&&c.a.tasks[0]; let sorte='', bon='';
  const p0=CartesExo.pourquoi.pour; let m=null; CartesExo.pourquoi.pour=o=>m=p0(o);
  if(c.t==='o'){ sorte='ordre'; for(let i=0;i<40;i++){ const L=[...document.querySelectorAll('.mot:not(.used)')]; if(!L.length) break; L.sort((a,b)=>+b.dataset.n-+a.dataset.n)[0].click(); } bon=c.cible; }
  else if(c.t==='s'){ sorte='dictée'; bon=k.choose[k.ok]; const i=document.querySelector('#saisie'); i.value=bon.slice(0,-1)||'x'; document.querySelector('#valSaisie').click(); }
  else if(c.t==='c'){ sorte='corrige'; if(c.juste) sorte='corrige (juste)'; const b=[...document.querySelectorAll('.choice')].find(z=>(+z.dataset.n===0)!==c.juste); b.click(); }
  else if(k.choose){ sorte='choix'; bon=k.choose[k.ok]; [...document.querySelectorAll('.choice')].find(z=>+z.dataset.n!==k.ok).click(); }
  else { sorte='clic'; const L=[...document.querySelectorAll('.tk')].filter(z=>/[a-zà-ÿ]/i.test(z.textContent)); for(const b of L){ b.click(); if(m!=null) break; } if(m==null&&(c.fait||s.ctx.erreurs()===0)) return null; }   /* tous les mots touchés étaient justes */
  CartesExo.pourquoi.pour=p0; const bu=document.querySelector('.sheet .guide .bubble')||document.querySelector('.atoi .fb');
  return {sorte,m,bon,bulle:bu.textContent,voix:!!bu.querySelector('.fb-lire')}; }"""
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg = b.new_page(viewport={'width': 1200, 'height': 850}, reduced_motion='reduce'); a = datetime.date.today()
    pg.clock.set_system_time(datetime.datetime(a.year + (a.month >= 7), 6, 30, 12))
    pg.add_init_script("localStorage.setItem('francais-classes-locales', JSON.stringify(['CP','CE1','CE2','CM1','CM2']))")
    pb = []; N = collections.Counter(); ex = {}; pg.on('pageerror', lambda e: pb.append('erreur : ' + str(e)))
    for lid in ids:
        i = 0
        while True:
            pg.goto(f + f'#t={lid}/{i}'); pg.wait_for_timeout(80)
            if not pg.query_selector('#main .cu-et'): break
            for et in ('Seul', 'Je corrige'):
                c = pg.query_selector(f'.cu-et:has-text("{et}")')
                if not c: continue
                c.click(); pg.wait_for_timeout(30)
                n = pg.evaluate("CartesExo.derniere?CartesExo.derniere.file.length:0")
                for x in range(n):
                    pg.evaluate("n=>{const s=CartesExo.derniere,F=s.file; F.push(F.shift()); s.charger();}", x)
                    r = pg.evaluate(FAUX)
                    if not r: continue
                    N[r['sorte'] + (' avec raison' if r['m'] else ' sans raison')] += 1; ou = f"{lid}/{i} {et} {r['sorte']}"
                    if r['m'] and (r['m'] not in r['bulle'] or not r['voix']): pb.append(f"{ou} : la bulle ne dit pas la raison : {r}")
                    if r['m'] and 'La bonne réponse est' in r['bulle']: pb.append(f"{ou} : bonne réponse donnée au premier essai : {r}")
                    if not r['bulle'].startswith('✗') and r['bulle'][:1] != '✗': pb.append(f"{ou} : pas de message : {r}")
                    if r['m']: ex.setdefault(r['sorte'], r['bulle'])
            i += 1
        if not i: pb.append(lid + ' : ne s’ouvre pas')
    b.close()
for k, v in sorted(N.items()): print(f'{k} : {v}')
for k, v in ex.items(): print('  ex.', k, '→', v)
print('\n'.join(pb[:20]) or 'TOUT EST BON'); sys.exit(bool(pb))
