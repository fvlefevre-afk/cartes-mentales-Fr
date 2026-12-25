/* ---- lien avec la page (« Je m'entraîne ») : appelé par startAtoi, juste après le message du moteur commun, qu'il remplace quand une raison est sûre ---- */
/* dictée à trous : le mot écrit est comparé aux réponses fausses connues, puis au mot attendu (accents, une lettre en trop ou en moins) */
function raisonEcrit(x,ecrit){
  const N=s=>s.trim().replace(/'/g,'’').normalize('NFC').toLowerCase(), SA=s=>N(s).normalize('NFD').replace(/[\u0300-\u036f]/g,''), e=N(ecrit), r=N(x.r); if(!e) return 'Écris d’abord le mot.';
  const w=x.choose.find((c,n)=>n!==x.ok&&N(c)===e), m=w?raison({...x,w}):''; if(m) return m;
  if(SA(e)===SA(r)) return 'Les lettres sont bonnes. Regarde bien les accents.';
  const une=(a,b)=>a.length===b.length+1&&[...a].some((_,i)=>a.slice(0,i)+a.slice(i+1)===b);
  return une(r,e)?'Tu y es presque : il manque une lettre.':une(e,r)?'Tu y es presque : il y a une lettre en trop.':''; }
/* o = {id, titre, niv, p, k, mots (étiquettes posées), cible, ecrit, n (réponse choisie), jeton, jetons} ; '' = garder le message général */
function pour(o){ try{
  if(o.mots) return raisonOrdre(o.mots,o.cible); const k=o.k; if(!k) return '';
  if(k.click){ const T=o.jetons.filter(z=>z.sp==null&&!z.blank); return o.jeton?raisonClic({id:o.id,niv:o.niv,k,t:o.jeton.t,r:o.jeton.r,mots:T.map(z=>z.t),n:T.indexOf(o.jeton)})||'':''; }
  if(!k.choose) return ''; const x={id:o.id,titre:o.titre,niv:o.niv,p:o.p,ask:k.ask,choose:k.choose,ok:k.ok,r:k.choose[k.ok],k};
  return o.ecrit!=null?raisonEcrit(x,o.ecrit):raison({...x,w:k.choose[o.n]});
}catch(_){ return ''; } }
/* bouton 🔊 dans le message : la raison lue par la voix de l'ordinateur (effacé avec le message) */
function voix(box,txt){ const f=box.closest('.sheet'), fb=f&&f.querySelector('.guide .bubble')||box.querySelector('.fb');   /* même place que le message du moteur : la bulle du personnage */
  if(!fb||!('speechSynthesis' in window)) return; const b=document.createElement('button'); b.type='button'; b.className='fb-lire'; b.title='Écouter'; b.setAttribute('aria-label','Écouter'); b.textContent='🔊';
  b.onclick=ev=>{ ev.stopPropagation(); try{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(txt.replace(/[«»]/g,'')); u.lang='fr-FR'; u.rate=.85; speechSynthesis.speak(u); }catch(_){} }; fb.append(' ',b); }
/* montre la raison ; revele : la bonne réponse vient d'être montrée (2e erreur, ou « Avec aide ») */
function dire(ctx,m,revele,rep){ if(!m) return; const t=m+(revele?' '+(rep?`La bonne réponse est « ${rep} ».`:'Les mots à trouver sont colorés.'):''); ctx.dire(t,'bad'); voix(ctx.box,t); }
