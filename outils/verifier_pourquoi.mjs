/* Contrôle des raisons « pourquoi c'est faux » (25/12/2026) : node outils/verifier_pourquoi.mjs [--liste=<fichier>] [--sans=<fichier>] [--fam=C,G]
   Passe TOUTES les réponses fausses des exercices (banques d'outils/banques-ecrans) dans les règles posées dans index.html et refuse une raison vide de sens, trop longue, qui donne la bonne réponse,
   attachée à une réponse juste, qui cite une forme mal écrite (homophones : un mot jumeau), ou « on entend » à partir du CE2. Écrit la part des réponses fausses qui ont leur raison. */
import {readFileSync,writeFileSync,readdirSync} from 'fs';
import {fileURLToPath} from 'url'; import {dirname,join} from 'path';
const ici=dirname(fileURLToPath(import.meta.url)), opt=n=>(process.argv.find(a=>a.startsWith('--'+n+'='))||'').split('=')[1], D=join(ici,'pourquoi');
const bloc='const MAL_TXT='+JSON.stringify(readFileSync(join(D,'mal-ecrites.txt'),'utf8').trim().split('\n').join(' '))+',FORMES_TXT='+JSON.stringify(readFileSync(join(D,'formes.txt'),'utf8').trim())+',RAISONS_TXT='+JSON.stringify(readFileSync(join(D,'raisons.txt'),'utf8').trim())+';\n'+readdirSync(D).filter(f=>/^regles-.*\.js$/.test(f)).sort().map(f=>readFileSync(join(D,f),'utf8')).join('\n');
const M=new Function(bloc+'\nreturn {raison,raisonClic,ECRITES,ICI,FORMES,LONG};')();
/* exercices : lus dans index.html */
const html=readFileSync(join(ici,'..','index.html'),'utf8');
const BQ=JSON.parse(html.split('\n').find(l=>l.startsWith('/*BANQUE-ECRANS*/')).replace(/^\/\*BANQUE-ECRANS\*\/const BANQUE_ECRANS=/,'').replace(/;(\/\*.*)?$/,''));
const niveau=id=>(id.match(/-(CP|CE1|CE2|CM2)$/)||[,'CM1'])[1], net=s=>String(s||'').replace(/[\[\](){}<>^~%#|*§]/g,'');
const JUM={H2:['a','à'],H3:['on','ont','la','là','l’a','ou','où'],H4:['ce','se','c’est','s’est','ces','ses'],H5:['et','est','mais','mes'],H6:['donc','dont','la','là','l’a','s’est','c’est','ces','ses'],H7:['quel','quelle','quels','quelles','qu’elle','qu’elles','sont','son','mais','mes']};
/* mot cité dans une raison : une réponse proposée qui n'est pas un vrai mot ne se cite jamais ; liste des réponses mal écrites : le dictionnaire d'outils/pourquoi/mal-ecrites.txt */
const MAL=new Set(readFileSync(join(D,'mal-ecrites.txt'),'utf8').split('\n').filter(Boolean));
const FAIBLE=/^Relis la (phrase|devinette)|^Est-ce possible|n’a pas le même sens|ne veut pas dire la même|n’est pas l’inverse/;
/* même découpage de la phrase que la page */
const jetons=p=>{ const o=[]; p.replace(/\[([^\]]+)\]|\(([^)]+)\)|<([^>]+)>|(___)|([^[\]()<>]+?(?=___|[[\]()<>]|$))/g,(m,s,v,x,b,pl)=>{ if(s!=null)o.push({t:s,r:'s'}); else if(v!=null)o.push({t:v,r:'v'}); else if(x!=null)o.push({t:x,r:'x'}); else if(pl) pl.split(/\s+/).forEach(w=>{ if(w) o.push({t:w,r:''}); }); }); return o; };
let err=0; const dire=(...a)=>{ if(err++<40) console.log('✗',...a); }, C={}, sortie=new Map(), sans=new Map(), servies=new Set();
const fams=(opt('fam')||'C,G,H,O,V').split(',');
for(const [id,E] of Object.entries(BQ)){ const F=id[0]; if(F==='R'||!fams.includes(F)) continue; const niv=niveau(id), c=C[F+' '+niv]=C[F+' '+niv]||{n:0,ok:0,f:0,cn:0,cok:0};
  for(const [titre,B] of Object.entries(E)) for(const x of [...B.aide,...B.seul,...B.corrige]) for(const k of x.tasks||[]){
    const teste=(m,r,w)=>{ if(m!==m.trim()||/undefined|null|NaN|« »|\s\s/.test(m)) dire(id,titre,'mal formée :',m); if(m.length>M.LONG[niv]) dire(id,titre,'trop longue :',m); if(!/[.?!…]$/.test(m)) dire(id,titre,'sans point :',m);
      if(!['CP','CE1'].includes(niv)&&/entend|le son /.test(m.replace(/« [^»]+ »/g,''))) dire(id,titre,'« on entend » :',m); if(/[①-⑳]|\[|\bma méthode/i.test(m)) dire(id,titre,'interdit :',m);
      for(const z of m.matchAll(/« ([^»]+) »/g)) for(const u of z[1].toLowerCase().split(/[^a-zà-ÿœ’-]+/)) if(MAL.has(u)) dire(id,titre,'forme mal écrite citée :',m);
      if(F==='H'){ const t=JUM[id.slice(0,2)]||[], s=m.replace('« '+String(w).toLowerCase()+' »','').replace('« '+w+' »',''); for(const z of s.matchAll(/« ([^»]+) »/g)) if(t.includes(z[1].toLowerCase())&&!net(x.p).toLowerCase().includes(z[1])) dire(id,titre,'mot jumeau cité :',m); } };
    if(k.choose){ const r=k.choose[k.ok]; if(M.raison({id,titre,niv,p:x.p,ask:k.ask,choose:k.choose,ok:k.ok,w:r,r,k})) dire(id,titre,'raison sur une réponse juste');
      k.choose.forEach((w,n)=>{ if(n===k.ok) return; if(w===r) return; c.n++; for(const t of [titre,id+' > '+titre]) { const K=t+'|'+r+'|'+w, i=(M.ICI[K]||[]).find(z=>((x.p||'')+' '+(k.ask||'')).includes(z)); servies.add(i?K+'|'+i:K); } const m=M.raison({id,titre,niv,p:x.p,ask:k.ask,choose:k.choose,ok:k.ok,w,r,k});
        const cle=[titre,k.ask||'',x.p||'',r,w].join(' | '); if(!m){ sans.set(cle,(sans.get(cle)||new Set()).add(id)); return; }
        c.ok++; if(FAIBLE.test(m)) c.f++; teste(m,r,w); const s=m.toLowerCase(), z=r.toLowerCase().replace(/[.!?]$/,''); if(s.includes('« '+z+' »')||z.length>=6&&new RegExp('(^|[^a-zà-ÿœ])'+z.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'($|[^a-zà-ÿœ])').test(s)) dire(id,titre,'donne la bonne réponse',r,':',m);
        const g=id+'\t'+titre+'\t'+m.replace(/« [^»]+ »/g,'« … »'); if(!sortie.has(g)) sortie.set(g,[]); sortie.get(g).push(`${(k.ask||'').slice(0,90)} | ${x.p||''} | ${r} ✗ ${w} → ${m}`); }); }
    else if(k.click){ const T=jetons(x.p); T.forEach((t,n)=>{ if(t.r===k.click||!/[a-zà-ÿœ]/i.test(t.t)) return; c.cn++; const m=M.raisonClic({id,niv,k,t:t.t,r:t.r,mots:T.map(z=>z.t),n}); if(!m){ sans.set([titre,k.ask||k.click,x.p,'clic',t.t].join(' | '),new Set([id])); return; } c.cok++; teste(m,'',t.t);
        for(const b of T.filter(z=>z.r===k.click)) if(b.t!==t.t&&m.includes('« '+b.t+' »')) dire(id,titre,'donne le mot à trouver :',m);
        const g=id+'\t'+titre+'\t'+m.replace(/« [^»]+ »/g,'« … »'); if(!sortie.has(g)) sortie.set(g,[]); sortie.get(g).push(`${k.ask||k.click} | ${x.p} ✗ ${t.t} → ${m}`); }); } } }
for(const k of Object.keys(M.ECRITES)) if(!servies.has(k)&&fams.length===5) dire('raison écrite qui ne sert à aucun exercice (ou à une réponse juste) :',k);
let N=0,O=0,FA=0,CN=0,CO=0; for(const [k,v] of Object.entries(C).sort()){ N+=v.n;O+=v.ok;FA+=v.f;CN+=v.cn;CO+=v.cok; console.log(k.padEnd(6),`${v.ok} / ${v.n} réponses fausses (${Math.round(100*v.ok/v.n)} %)`,v.f?`dont ${v.f} « relis avec ce mot »`:'',v.cn?`; mots touchés ${v.cok} / ${v.cn}`:''); }
console.log(`Total ${O} / ${N} (${Math.round(100*O/N)} %), dont ${FA} simples invitations à relire ; mots touchés ${CO} / ${CN} ; ${Object.keys(M.ECRITES).length} raisons écrites à la main`);
if(opt('liste')) writeFileSync(opt('liste'),[...sortie].map(([g,L])=>`${g.replace(/\t/g,' · ')}  ×${L.length}\n${[...new Set(L)].map(l=>'    '+l).join('\n')}`).join('\n'));
if(opt('sans')) writeFileSync(opt('sans'),[...sans].map(([k,s])=>`${[...s].join(',')} | ${k}`).join('\n'));
{ const m=html.match(/\/\*POURQUOI-JS\*\/\n([\s\S]*?)\/\*POURQUOI-JS-FIN\*\//); if(!m||!readdirSync(D).filter(f=>/^regles-.*\.js$/.test(f)).every(f=>m[1].includes(readFileSync(join(D,f),'utf8')))||!m[1].includes(JSON.stringify(readFileSync(join(D,'raisons.txt'),'utf8').trim()))) dire('index.html n’est pas à jour : python3 outils/pourquoi.py'); }
console.log(err?`${err} ERREUR(S)`:'TOUT EST BON'); process.exit(err?1:0);
