/* ---- verbes : bonne personne mais mauvais temps, mauvaise personne, infinitif au lieu du participe, être au lieu d'avoir ---- */
const listePron=P=>ou([...new Set(P)].sort().flatMap(p=>p===3?['« il »','« elle »']:p===6?['« ils »','« elles »']:[q(PRON[p])]));
function motPersonne(x,W,R){
  const pw=[...new Set(W)], pr=[...new Set(R)], w=q(x.w), s=pw.every(p=>p<4), rs=pr.every(p=>p<4);
  if(/^H2/.test(x.id)&&/(^|[\s’])on ___/i.test(net(x.p))) return pw.includes(4)&&pw.length===1?`${w} va avec « nous ». Avec « on », je conjugue comme avec « il ».`:`${w} va avec ${listePron(pw)}. Avec « on », je conjugue comme avec « il ».`;
  if(x.niv==='CP'){ if(rs&&pr.includes(3)&&pw.join()==='6') return `${w}, c’est pour plusieurs.`; if(pr.join()==='6'&&pw.includes(3)) return `${w}, c’est pour un seul.`; return `${w} va avec ${listePron(pw)}.`; }
  if(x.niv==='CE1') return `${w} va avec ${listePron(pw)}. Cherche le sujet.`;
  if(/petit mot devant le verbe/.test(x.titre)) return `${w} va avec ${listePron(pw)}. Le petit mot devant le verbe n’est pas le sujet.`;
  if(/loin du verbe|se cache/.test(x.titre)&&s!==rs) return `${w} va avec ${listePron(pw)}. Le nom le plus proche du verbe n’est pas toujours le sujet.`;
  if(/inversé|après le verbe|avant le sujet/.test(x.titre)) return `${w} va avec ${listePron(pw)}. Le sujet est placé après le verbe : cherche-le.`;
  if(s!==rs&&(pw.every(p=>p<4)||pw.every(p=>p>3))) return `${w} va avec ${listePron(pw)}. Ici, le sujet est au ${rs?'singulier':'pluriel'}.`;
  return `${w} va avec ${listePron(pw)}. Quel est le sujet ici ?`;
}
function verbe(x){
  let R=analyse(x.r,x.niv), W=analyse(x.w,x.niv); if(!W.length||!R.length) return '';
  const w=q(x.w), T=tempsDemande(x), suitAux=apresAvoir(x.p)||apresEtre(x.p);
  /* être pris pour avoir, ou l'inverse */
  const ea=L=>['être','avoir'].find(v=>L.some(a=>a.inf===v)), er=ea(R), ew=ea(W);
  if(er&&ew&&er!==ew&&!W.some(a=>a.inf===er)&&!W.some(a=>a.t==='P')){
    if(x.niv==='CP') return `${w}, c’est le verbe ${ew}. Relis la phrase.`;
    if(/hier/.test(x.ask||'')) return `${w} vient du verbe ${ew}. Quel verbe vois-tu dans la première phrase ?`;
    if(/^C/.test(x.fam)&&/auxiliaire|Quelle forme/.test(x.ask||'')&&new RegExp('___'+ENTRE+' \\S*(?:é|i|u|t|s)e?s?(?=[\\s.,!?]|$)').test(net(x.p))) return `${w} vient du verbe ${ew}. Ce verbe se conjugue avec l’autre auxiliaire.`;
    const a=W.find(z=>z.inf===ew&&z.t==='p'), im=a&&IMPF[ew][a.p];
    if(/^H/.test(x.fam)&&im) return `${w} vient du verbe ${ew}. Dis « ${im} » à la place : la phrase n’a plus de sens.`;
    return `${w} vient du verbe ${ew}. Relis toute la phrase : a-t-elle un sens ?`; }
  const inf=new Set(R.map(a=>a.inf).filter(i=>W.some(b=>b.inf===i))); 
  if(!inf.size) return '';
  R=R.filter(a=>inf.has(a.inf)); W=W.filter(a=>inf.has(a.inf));
  if(suitAux&&R.some(a=>a.t==='P')) R=R.filter(a=>a.t==='P');
  else if(T&&R.some(a=>a.t===T)) R=R.filter(a=>a.t===T);
  if(R.every(a=>a.t==='P')){
    if(W.some(a=>a.t==='P')) return '';   /* deux participes : c'est une question d'accord */
    const cp=x.niv==='CE1'?'Après avoir, la fin du verbe change.':'Après l’auxiliaire, il faut le participe passé.';
    if(!suitAux&&!/participe/.test(x.ask||'')) return '';
    if(W.some(a=>a.t==='I')) return `${w} est l’infinitif. ${cp}`;
    return `${w} va avec ${listePron(W.filter(a=>a.p).map(a=>a.p))}. ${cp}`; }
  if(R.every(a=>a.t==='I')){
    if(W.some(a=>a.t==='P')&&!W.some(a=>a.p)) return `${w} est un participe passé. Dis « il faut… » : que faut-il écrire ?`;
    const P=W.filter(a=>a.p).map(a=>a.p); return P.length?`${w} est conjugué avec ${listePron(P)}. ${petit(x)?'Dis « il faut… ».':'L’infinitif, c’est le nom du verbe : dis « il faut… ».'}`:''; }
  R=R.filter(a=>a.p); if(!R.length) return '';
  const Wc=W.filter(a=>a.p);
  if(!Wc.length){ if(W.some(a=>a.t==='I')) return `${w} est l’infinitif : il n’est pas conjugué.`; return `${w} est un participe passé : il ne va pas seul avec le sujet.`; }
  const com=Wc.filter(a=>R.some(b=>b.t===a.t));
  if(com.length){ const pr=R.filter(b=>com.some(a=>a.t===b.t)).map(a=>a.p), pw=com.map(a=>a.p);
    if(pw.some(p=>pr.includes(p))) return '';
    if(/___/.test(net(x.p))&&(/(^|[\s,])tu ___/i.test(net(x.p))&&pw.includes(2)||/(^|[\s,])je ___|j’ ?___/i.test(net(x.p))&&pw.includes(1))) return '';
    return motPersonne(x,pw,pr); }
  const tw=[...new Set(Wc.map(a=>a.t))];
  if(tw.length===1&&TN[tw[0]]) return T&&T!==tw[0]?`${w} est ${TN[tw[0]]}. On cherche ${DEM[T]}.`:`${w} est ${TN[tw[0]]}. ${petit(x)?'Quand cela se passe-t-il ?':'Regarde bien quand cela se passe.'}`;
  return T?`${w} n’est pas ${TN[T]}. Regarde la fin du verbe.`:'';
}
/* ---- accords : adjectif, participe, nom ---- */
const ATTR='semble|semblent|paraît|paraissent|devient|deviennent|reste|restent|a l’air|ont l’air';
/* COD placé avant le verbe : « les a ___ », « l’avez ___ », « que Tom a ___ » */
const COD_AVANT=new RegExp('(?:(?:^|[\\s,])(?:les|la|le) |[lmt]’|(?:que |qu’)[^,.]*)(?:'+AUX+')'+ENTRE+' ___|^Quel','i');
function accord(x){
  if(!/___/.test(x.p||'')) return '';
  const e=ecartGN(x.r,x.w,x.choose), w=q(x.w), av=apresAvoir(x.p)&&!/(été|s’est|se sont) ___/.test(x.p);
  if(av){
    if(e.a.g==='m'&&e.a.n!=='p'&&(e.b.g==='f'||e.b.n==='p')&&!COD_AVANT.test(net(x.p))) return `${w} est accordé. Avec « avoir », le participe ne s’accorde pas avec le sujet.`;
    if(x.niv!=='CM2') return '';
    if(e.b.g==='m'&&e.b.n==='s'&&(e.dg||e.dn)) return `${w} n’est pas accordé. Ici, le COD est placé avant le verbe : trouve-le.`;
    if(e.dg||e.dn) return `${w} est au ${e.dit(e.b)}. Relis le COD placé avant : il est au ${e.dit(e.a)}.`;
    return ''; }
  if(!e.dg&&!e.dn) return '';
  const suj=apresEtre(x.p)||new RegExp('(?:'+ATTR+') ___').test(net(x.p));
  if(x.niv==='CP') return e.dn&&!e.dg?`${w}, c’est pour ${e.b.n==='p'?'plusieurs':'un seul'}.`:e.dg&&!e.dn?`${w} va avec un mot ${GT[e.b.g]}.`:`${w} est au ${e.dit(e.b)}.`;
  if(x.niv==='CE1') return `${w} est au ${e.dit(e.b)}. Regarde bien ${suj?'le sujet':'le nom'}.`;
  return `${w} est au ${e.dit(e.b)}. ${suj?'Le sujet':'Le nom'} est au ${e.dit(e.a)}.`;
}
/* ---- mot mal écrit parmi les réponses : on dit où regarder, sans jamais le citer ---- */
const sansAcc=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'');
function ecriture(x){
  const r=bas(x.r), w=bas(x.w); if(r===w||/\s/.test(r+w)) return '';
  if(sansAcc(r)===sansAcc(w)) return petit(x)?'Regarde bien l’accent.':'Les lettres sont justes. Regarde bien les accents.';
  const d=w.length-r.length, sous=(a,b)=>{ let i=0; for(const c of b) if(c===a[i]) i++; return i===a.length; };
  const [a,b]=[sansAcc(r),sansAcc(w)];
  if(d<0&&sous(b,a)) return d===-1?'Il manque une lettre à ce mot.':'Il manque des lettres à ce mot.';
  if(d>0&&sous(a,b)) return d===1?'Il y a une lettre en trop.':'Il y a des lettres en trop.';
  let i=0; while(a[i]===b[i]) i++; let j=0; while(a[a.length-1-j]===b[b.length-1-j]&&j<Math.min(a.length,b.length)-i) j++;
  if(i===0) return 'Regarde bien le début du mot.'; if(j===0) return petit(x)?'Regarde bien la fin du mot.':'Le début est juste. Regarde bien la fin du mot.';
  return petit(x)?'Regarde bien le milieu du mot.':'Le début et la fin sont justes. Regarde bien le milieu du mot.';
}
