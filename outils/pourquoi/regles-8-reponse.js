/* ---- mot touché dans la phrase : k = tâche (click s, v ou x), t = mot touché, r = son rôle ('s', 'v', 'x' ou ''), mots = tous les mots, n = le numéro du mot touché ---- */
const TEMPSMOT=/^(hier|demain|aujourd’hui|maintenant|soudain|parfois|souvent|toujours|bientôt|puis|ensuite|enfin|alors)$/i;
function raisonClic({id,niv,k,t,r,mots,n}){
  if(!/[a-zà-ÿœ]/i.test(t)) return ''; const T=q(t.replace(/[.,;:!?…»]+$/,'').replace(/^«\s*/,'').trim()), pt=niv==='CP'||niv==='CE1', b=bas(t.replace(/[.,;:!?]+$/,'')), A=k.ask||'', F=FORMES[b]||[], conj=F.some(a=>a.p)&&!/^(la|le|les|un|une|des|mes|tes|ses|leur|nous|vous|porte|ferme|cours|livre|place|montre|marche|danse|voile|classe|pêche|lance|tour)$/.test(b), inf=F.some(a=>a.t==='I')&&!/^(le|l’|un|mon|ton|son|du|au|ce)$/i.test((mots||[])[n-1]||'');
  const plusieurs=/ /.test(b), det=/^(le|la|les|l’|un|une|des|du|mon|ma|mes|ton|ta|tes|son|sa|ses|notre|nos|votre|vos|leur|leurs|ce|cet|cette|ces|au|aux|d’|de)$/.test(b), prep=/^(à|dans|sur|sous|avec|pour|sans|chez|par|en|vers|devant|derrière|pendant|depuis|entre)$/.test(b);
  if(k.click==='s'){ if(r==='v') return `${T} est le verbe. On cherche ${pt?'qui fait l’action':'qui le commande'}.`; return pt?`${T} ne dit pas qui fait l’action.`:`Ce n’est pas ${T} qui commande le verbe.`; }
  if(k.click==='v'){ if(r==='s') return `${T} est le sujet. ${pt?'On cherche l’action.':'On cherche le mot qu’il commande.'}`; if(inf&&!conj) return `${T} est à l’infinitif : il ne change pas avec le sujet.`; if(TEMPSMOT.test(b)) return `${T} dit quand. Ce n’est pas le verbe.`; return `Dis la phrase avec « hier » ou « demain » : ${T} ne change pas.`; }
  if(/verbe de cette phrase/.test(A)) return `${T} ne dit pas ce qu’il faut faire.`;
  if(/négation/.test(A)) return conj?`${T} est le verbe : la négation est autour de lui.`:`${T} ne sert pas à dire non.`;
  if(/groupes nominaux/.test(A)) return conj&&!plusieurs?`${T} est le verbe : il ne fait pas partie d’un groupe nominal.`:`Dans ${T}, il n’y a pas de déterminant avec son nom.`;
  if(/déterminant/.test(A)) return prep?`${T} n’est pas placé pour accompagner un nom : il introduit un groupe.`.replace('n’est pas placé pour accompagner un nom : il introduit un groupe','ne dit pas si le nom est au singulier ou au pluriel'):`${T} n’est pas un petit mot placé devant un nom.`;
  if(/nom noyau|Clique sur le nom( du groupe sujet)?\.$/.test(A)) return conj?`${T} est le verbe. On cherche un nom.`:det?`${T} est un déterminant. On cherche le nom qu’il accompagne.`:`${T} donne une précision : on pourrait l’enlever.`;
  if(/l’adjectif/.test(A)) return conj?`${T} est le verbe. On cherche comment est le nom.`:det?`${T} est un petit mot devant le nom. Il ne dit pas comment il est.`:`${T} ne dit pas comment est le nom.`;
  if(/nom qui fait l’action/.test(A)) return conj?`${T} est l’action. On cherche qui la fait.`:det?`${T} n’est pas un nom : c’est un petit mot.`:`${T} ne fait pas l’action.`;
  if(/l’adverbe/.test(A)) return conj?`${T} est le verbe. On cherche le mot qui le précise.`:det?`${T} est un petit mot devant un nom.`:`${T} peut changer. Un adverbe ne change jamais.`;
  if(/complément d’objet|le COI/.test(A)) return conj&&!plusieurs?`${T} est le verbe. On cherche ce qui le complète.`:n===0&&!/^(à|dans|sur|sous|le (matin|soir|lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche)|chaque|ce|cette|hier|demain|pendant)/i.test(b)?`${T} ${det?'fait partie du sujet':'est le sujet'}. On cherche ce qui complète le verbe.`:`${T} ne complète pas directement le verbe.`.replace('directement ',/COI/.test(A)?'':'directement ').replace(/^(.*) ne complète pas le verbe\.$/,'$1 n’est pas le complément du verbe avec « à » ou « de ».');
  if(/va sous « /.test(A)) return `${T} ne se range pas sous ${q(cite(A))}.`;
  if(/l’intrus/.test(A)) return `${T} va bien avec les autres mots.`;
  if(/pronom sujet/.test(A)) return conj?`${T} est le verbe. On cherche qui le commande.`:pt?`${T} n’est pas un pronom sujet : je, tu, il, elle…`:`${T} n’est pas un pronom sujet. Pense à la liste : je, tu, il, elle, on…`;
  if(/verbes conjugués/.test(A)) return inf&&!conj?`${T} est à l’infinitif : il n’est pas conjugué.`:`Dis la phrase avec « hier » ou « demain » : ${T} ne change pas.`;
  if(/complément du nom/.test(A)) return `${T} fait partie du groupe principal. On cherche ce qui précise le nom.`;
  if(/la préposition/.test(A)) return conj?`${T} est le verbe. On cherche un petit mot invariable.`:det?`${T} est un déterminant : il accompagne le nom.`:`${T} n’est pas un petit mot qui introduit un groupe.`;
  if(/conjonction/.test(A)) return `${T} ne relie pas les deux parties de la phrase.`;
  if(/les paroles/.test(A)) return 'Ce morceau dit qui parle. Cherche ce qui est dit.';
  if(/nom propre/.test(A)) return /^[A-ZÀ-Ý]/.test(t)&&n===0?`${T} a une majuscule parce qu’il commence la phrase.`:`${T} n’a pas de majuscule : ce n’est pas un nom propre.`;
  return ''; }
/* étiquettes à remettre en ordre : L = mots posés, C = phrase attendue (mots) */
function raisonOrdre(L,C){
  if(/^[a-zà-ÿœ]/.test(L[0])&&/^[A-ZÀ-ÝŒ]/.test(C[0])) return 'La première étiquette a une majuscule. La tienne n’en a pas.'; const f=L[L.length-1];
  if(/[.!?…]$/.test(C[C.length-1])&&!/[.!?…]$/.test(f)) return 'La dernière étiquette a un point. La tienne n’en a pas.';
  if(L[0]===C[0]&&f===C[C.length-1]) return 'Le début et la fin sont justes. Regarde le milieu.'; return ''; }
/* ---- raisons écrites à la main : « ## écran » (ou « ## code > écran »), puis « bonne réponse | réponse fausse | raison » ;
   « … | raison | morceau de la phrase ou de la question » : seulement pour cet exercice-là ---- */
const ECRITES={}, ICI={}; { let t=''; RAISONS_TXT.split('\n').forEach(l=>{ if(/^## /.test(l)) t=l.slice(3).trim(); else if(l.includes(' | ')){ const [r,w,m,ici]=l.split(' | '); ECRITES[t+'|'+r+'|'+w+(ici?'|'+ici:'')]=m; if(ici) (ICI[t+'|'+r+'|'+w]=ICI[t+'|'+r+'|'+w]||[]).push(ici); } }); }
const ecrite=x=>{ for(const t of [x.id+' > '+x.titre,x.titre]){ const k=t+'|'+x.r+'|'+x.w, ici=(ICI[k]||[]).find(z=>(x.p+' '+x.ask).includes(z)); if(ici) return ECRITES[k+'|'+ici]; if(ECRITES[k]) return ECRITES[k]; } return ''; };
/* ---- ordre des règles ---- */
const FINV=/(?:ent|ons|ez|ai|as|ait|ais|aient|ont|ra|ras|t)$/;
function choisir(x){
  const F=x.fam; let m=ecrite(x); if(m) return m;
  m=relis(x); if(m) return m;   /* regles-64 */
  if(x.k&&x.k.img) return `C’est l’image de ${q(x.w)}. Écoute encore le mot.`;
  const vc=vocabCarte(x); if(vc) return vc; if(F==='V') return definition(x)||vocabulaire(x);
  if(MAL.has(bas(x.w).replace(/^\S+ /,''))&&F!=='O'&&F!=='C') return ecriture(x);
  if(F==='H') return homophone(x)||verbe(x)||accord(x);
  if(F==='O'){ const z=memoire(x); if(z) return z; }   /* mots à mémoriser : regles-92 */
  if(F==='O') return orthographe(x)||determinant(x)||(MAL.has(bas(x.w))||x.w.length>2&&/___/.test(x.p)&&/[a-zà-ÿœ]___/i.test(x.p)?ecriture(x):'');
  if(F==='C') return conjugaison(x)||verbe(x)||(/négation|encadre/i.test(x.titre+x.ask)?grammaire(x):'')||(apresAvoir(x.p)||apresEtre(x.p)?accord(x):formeInconnue(x))||pronomC(x);
  const vb=/^G5|^G10/.test(x.id)||/(^|[\s,’])(je|tu|il|elle|on|nous|vous|ils|elles) ___/i.test(net(x.p))||FINV.test(x.w)&&FINV.test(x.r), sR=x.w===x.r+'s'||x.r===x.w+'s';
  return grammaire(x)||determinant(x)||(vb&&!sR?verbe(x)||accord(x):accord(x)||(sR?'':verbe(x))); }
/* « Quel pronom va avec cette forme ? » */
function pronomC(x){ const PP={je:1,'j’':1,tu:2,il:3,elle:3,on:3,nous:4,vous:5,ils:6,elles:6}, w=bas(x.w).split(/[ ,/]/)[0], r=bas(x.r).split(/[ ,/]/)[0]; if(!PP[w]||!PP[r]||PP[w]===PP[r]||x.w.split(' ').length>3) return '';
  const v=[...net(x.p+' '+cite(x.ask)).matchAll(/[a-zà-ÿœ]+/gi)].map(z=>bas(z[0])).find(z=>(FORMES[z]||[]).some(a=>a.p===PP[r]&&a.p)&&!/^(tu|il|la|le|les|des)$/.test(z)); if(!v||(FORMES[v]||[]).some(a=>a.p===PP[w])) return '';
  return `${q(v)} ne va pas avec ${q(w)}. ${petit(x)?'Regarde la fin du verbe.':'Regarde la terminaison du verbe.'}`; }
/* dernier contrôle : jamais la bonne réponse, jamais trop long */
const LONG={CP:75,CE1:95,CE2:140,CM1:150,CM2:150}, ech=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
const donne=(m,r)=>{ const c=bas(m), z=bas(r).replace(/[.!?]$/,''); return z.length>=5?new RegExp('(^|[^a-zà-ÿœ])'+ech(z)+'($|[^a-zà-ÿœ])').test(c):c.includes('« '+z+' »')||/^-/.test(z)&&new RegExp(ech(z)+'($|[^a-zà-ÿœ])').test(c); };
function raison(x){
  if(!x.r||!x.w||x.w===x.r) return ''; x={...x,p:x.p||'',ask:x.ask||'',titre:x.titre||'',fam:x.id[0]};
  if(x.fam==='R') return ''; const bon=m=>m&&m.length<=LONG[x.niv]&&!donne(m,x.r); const m=(choisir(x)||'').trim(); if(bon(m)) return m;
  const c=COMPLEMENTS[x.fam], z=c?(c(x)||'').trim():''; if(bon(z)) return z;
  const d=(derniersTrous(x)||'').trim(); return bon(d)?d:''; }
