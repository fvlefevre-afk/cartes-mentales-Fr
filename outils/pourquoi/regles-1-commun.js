/* ===== « Pourquoi c'est faux » (25/12/2026) : quand l'élève répond faux, la carte dit ce qui ne va pas dans CETTE réponse =====
   raison(x) rend une phrase courte, ou '' (doute : l'élève garde alors l'indice et l'explication générale, comme avant).
   x = {id, titre (de l'écran), niv, p (phrase de l'exercice), ask (consigne), choose, ok, w (réponse choisie), r (bonne réponse : ne se dit JAMAIS)}
   Règles rangées par famille dans outils/pourquoi/ ; raisons écrites à la main : outils/pourquoi/raisons.txt ; formes des verbes : outils/pourquoi/formes.txt.
   Posé dans index.html par python3 outils/pourquoi.py ; contrôle : node outils/verifier_pourquoi.mjs */
const petit=x=>x.niv==='CP'||x.niv==='CE1';
const q=m=>'« '+m+' »';
const bas=s=>String(s).toLowerCase();
const ou=L=>L.length<2?L.join(''):L.slice(0,-1).join(', ')+' ou '+L[L.length-1];
const net=s=>String(s||'').replace(/[\[\](){}<>^~%#|*§]/g,'');
const cite=s=>{ const m=String(s||'').match(/« ([^»]+) »/); return m?m[1]:''; };   /* premier mot cité dans la consigne */
const VOY='aeiouyàâäéèêëîïôöùûüœæ';
/* ---- formes des verbes : {forme: [{inf, t, p}]} ; t : p présent, i imparfait, f futur, s passé simple, c conditionnel, I infinitif, P participe passé ; p : 1 à 6 ---- */
const FORMES={};
FORMES_TXT.split('\n').forEach(l=>{ const [inf,...L]=l.split(' '); L.forEach(z=>{ const [f,c]=z.split('='); (FORMES[f]=FORMES[f]||[]).push(...c.split(',').flatMap(k=>k.length>1?[...k.slice(1)].map(n=>({inf,t:k[0],p:+n})):[{inf,t:k,p:0}])); }); });
const PRES={être:['','suis','es','est','sommes','êtes','sont'],avoir:['','ai','as','a','avons','avez','ont']};
const IMPF={être:['','étais','étais','était','étions','étiez','étaient'],avoir:['','avais','avais','avait','avions','aviez','avaient']};
const PRON=['','je','tu','il','nous','vous','ils'];
const AUX='ai|as|a|avons|avez|ont|avais|avait|avions|aviez|avaient', ETRE='suis|es|est|sommes|êtes|sont|étais|était|étions|étiez|étaient|été|serai|seras|sera|serons|serez|seront|fut|furent';
const ENTRE='(?: (?:pas|plus|jamais|déjà|bien|tout|toute|toutes|enfin|souvent|vite|très|trop|presque))*';
const apresAvoir=p=>new RegExp('(?:^|[\\s’])(?:'+AUX+')'+ENTRE+' ___').test(net(p)), apresEtre=p=>new RegExp('(?:^|[\\s’])(?:'+ETRE+')'+ENTRE+' ___').test(net(p));
function analyse(f,niv){
  const m=bas(f).replace(/^(?:j’|n’)/,'').split(' ');
  if(m.length===2&&(FORMES[m[1]]||[]).some(a=>a.t==='P')){
    return (FORMES[m[0]]||[]).filter(a=>(a.inf==='être'||a.inf==='avoir')&&(a.t==='p'||a.t==='i')).map(a=>({inf:FORMES[m[1]].find(b=>b.t==='P').inf,t:a.t==='p'?'pc':'pq',p:a.p,aux:a.inf,part:m[1]})); }
  if(m.length!==1) return [];
  let L=FORMES[m[0]]||[]; if(niv!=='CM2') L=L.filter(a=>a.t!=='s');   /* pas de passé simple avant le CM2 */
  return L;
}
const TN={p:'au présent',i:'à l’imparfait',f:'au futur',s:'au passé simple',pc:'au passé composé',pq:'au plus-que-parfait'}, DEM={p:'le présent',i:'l’imparfait',f:'le futur',s:'le passé simple',pc:'le passé composé',pq:'le plus-que-parfait'};
function tempsDemande(x){ const s=(x.ask||'')+' '+((x.p||'').match(/\([^)]*\)/g)||[]).join(' ');
  return /plus-que-parfait/.test(s)?'pq':/passé composé/.test(s)?'pc':/passé simple/.test(s)?'s':/imparfait/.test(s)?'i':/futur/.test(s)?'f':/présent/.test(s)?'p':''; }
/* ---- genre et nombre d'un adjectif, d'un participe ou d'un nom, d'après les autres réponses de l'exercice ; '?' = on ne sait pas : on n'en parle pas ---- */
const INVAR=/^(?:gris|gros|bas|las|épais|frais|roux|doux|faux|vieux|jaloux|assis|mis|pris|surpris|appris|compris|promis|permis|remis|repris|admis|soumis|précis|mauvais|français|anglais|heureux|souris|bois|bras|dos|repas|tapis|nez|voix|noix|.*eux)$/;
const FEM_IRR={belle:'beau',nouvelle:'nouveau',vieille:'vieux',folle:'fou',rousse:'roux',douce:'doux',fausse:'faux',blanche:'blanc',fraîche:'frais',sèche:'sec',longue:'long',grosse:'gros',épaisse:'épais',basse:'bas',gentille:'gentil',muette:'muet',violette:'violet',nette:'net',franche:'franc',favorite:'favori',jumelle:'jumeau',géniale:'génial',jalouse:'jaloux',publique:'public',maligne:'malin'};
const masculins=f=>{ const L=[]; if(FEM_IRR[f]) L.push(FEM_IRR[f]); if(/e$/.test(f)) L.push(f.slice(0,-1)); if(/euse$/.test(f)) L.push(f.slice(0,-2)+'x',f.slice(0,-2)+'r'); if(/trice$/.test(f)) L.push(f.slice(0,-4)+'teur');
  if(/ve$/.test(f)) L.push(f.slice(0,-2)+'f'); if(/ère$/.test(f)) L.push(f.slice(0,-3)+'er'); if(/ète$/.test(f)) L.push(f.slice(0,-3)+'et'); if(/(nne|lle|sse|tte)$/.test(f)) L.push(f.slice(0,-2)); return L; };
function gn(w,choix){
  w=bas(w); const L=choix.map(bas); let n='s', b=w;
  if(INVAR.test(w)) return {g:'m',n:'?'};
  if(/aux$/.test(w)&&(L.some(c=>/ale?s?$/.test(c)&&c[0]===w[0])||/(beaux|nouveaux|jumeaux)$/.test(w))) return {g:'m',n:'p'};
  if(/s$/.test(w)){ n='p'; b=w.slice(0,-1); }
  if(!/e$/.test(b)) return {g:'m',n};
  const sing=L.map(c=>/s$/.test(c)&&!INVAR.test(c)?c.slice(0,-1):c);
  return {g:FEM_IRR[b]||masculins(b).some(m=>sing.includes(m)||INVAR.test(m)&&L.includes(m)||L.includes(m.replace(/al$/,'aux'))||L.includes(m+'x'))?'f':'?',n};
}
const GT={m:'masculin',f:'féminin'}, NT={s:'singulier',p:'pluriel'};
function ecartGN(r,w,choix){ const a=gn(r,choix), b=gn(w,choix), dg=a.g!=='?'&&b.g!=='?'&&a.g!==b.g, dn=a.n!=='?'&&b.n!=='?'&&a.n!==b.n; return {a,b,dg,dn,dit:o=>[dg?GT[o.g]:'',dn?NT[o.n]:''].filter(Boolean).join(' ')}; }
