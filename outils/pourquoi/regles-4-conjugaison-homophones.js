/* ---- conjugaison : questions qui ne demandent pas d'écrire une forme du verbe ---- */
const TERM_PERS={ai:'je',as:'tu',a:'il',ons:'nous',ez:'vous',ont:'ils'};
function conjugaison(x){
  const {ask,w,r}=x, P=net(x.p), W=q(w), mot=cite(ask)||P.replace(/^\w+ → /,'');
  if(/À quel temps est|Quel est le temps|est à quel temps|est au…/.test(ask)) return tempsNom({...x,w:w.replace(/^au /,'le ')},mot);
  if(/infinitif/.test(ask)&&/^Quel est l’infinitif|^L’infinitif de/.test(ask)){
    const a=(FORMES[bas(w)]||[]); if(a.some(z=>z.t==='I')) return `${W} est un autre verbe.`; if(a.length) return petit(x)?`${W} est conjugué. Dis « il faut… ».`:`${W} est une forme conjuguée. Dis « il faut… » : que dis-tu ?`;
    return 'Ce n’est pas un infinitif. Dis « il faut… » : que dis-tu ?'; }
  if(/quelle est la terminaison/i.test(ask)){
    if(/-$/.test(w)) return `${W}, c’est le radical : c’est le début du verbe.`; if(!/^-/.test(w)) return `${W} est le sujet. On cherche la fin du verbe.`;
    const f=bas(P.split(' ').pop().replace(/[.!?]/g,'')), t=w.slice(1); return f&&!f.endsWith(t)?`Regarde la fin du verbe : ce n’est pas ${W}.`:t.length>r.length-1?'Tu as pris une lettre du radical avec la terminaison.':'Il manque une lettre à cette terminaison.'; }
  if(/quel est le radical|^Le radical de/i.test(ask)){ if(/^-/.test(w)) return 'C’est la terminaison. Le radical est le début du verbe.'; const f=bas(mot===P||!mot?P.split(' ').pop().replace(/[.!?]/g,''):mot);
    return f===bas(w)?`${W} est le verbe entier : enlève la terminaison.`:/^Le radical/.test(ask)||w.length>r.length?'Il reste encore un morceau de la terminaison.':'Tu as enlevé trop de lettres.'; }
  if(/Comment le verbe est-il coupé/.test(ask)) return w.split(' + ')[0].length<r.split(' + ')[0].length?'Le radical est trop court. Pense à l’infinitif sans -er.':'Tu as laissé une lettre de la terminaison dans le radical.';
  if(/À quel groupe/.test(ask)) return /^1er/.test(w)?(/aller/.test(P)?'Attention : « aller » est une exception.':'Regarde l’infinitif : il ne finit pas par -er.'):/^2e/.test(w)?'Dis le verbe avec « nous » : il ne finit pas par -issons.':'L’infinitif finit par -er, et ce n’est pas le verbe « aller ».';
  if(/ /.test(w)&&/marque du futur|marque de l’imparfait/.test(ask)){ const a=(FORMES[bas(w).split(' ').pop()]||[]).filter(z=>TN[z.t]&&z.t!=='s')[0]; return a?`${W} est ${TN[a.t]}.`:''; }
  if(/marque de temps|marque du futur|marque de l’imparfait/.test(ask)){ if(w==='aucune') return 'Compare avec le présent : des lettres s’ajoutent avant la fin.'; if(/r/.test(w)&&r==='aucune') return 'Le r est la marque du futur. Ce verbe n’est pas au futur.';
    if(r==='aucune') return 'Au présent, il n’y a rien entre le radical et la fin du verbe.'; const s=w.replace(/-/g,''); if(/^i$/.test(s)&&r.replace(/-/g,'')==='ai') return 'Il manque une lettre à cette marque de temps.'; if(s==='ai'&&r.replace(/-/g,'')==='r'&&!/ai$/.test(bas(mot||P))) return `${W} est la marque de l’imparfait. Ce verbe n’est pas à l’imparfait.`; return /^(ai|as|a|ons|ez|ont|s|t|ent|nt|is|it)$/.test(s)&&r.replace(/-/g,'')==='r'?`${W} dit la personne : on cherche ce qui dit le temps.`:s.length>2?`${W} fait partie du radical : on cherche ce qui dit le temps.`:`On ne trouve pas ${W} à cette place dans le verbe.`; }
  if(/marque de personne/.test(ask)){ const s=w.replace(/-/g,''), t=r.replace(/-/g,''); if(s==='r') return '« r » dit le temps, le futur. On cherche ce qui dit la personne.'; if(s.length>t.length&&s.endsWith(t)) return 'Tu as pris aussi une lettre qui dit le temps. Garde seulement la fin.'; return s.length>=3||s.length>1&&s!=='ai'&&bas((mot||P).split(' ').pop()).startsWith(s)?`${W} fait partie du radical. Regarde la fin du verbe.`:/^(ai|i)$/.test(s)?`${W} dit le temps : on cherche ce qui dit la personne.`:''; }
  if(/passé en premier/.test(ask)) return 'Cela se passe après. Cherche le verbe au plus-que-parfait.';
  const av=ask.match(/^Pourquoi « (\w+|êtes) » \?$/), c=w.match(/^Avec (\w+), on écrit/), PP={je:1,'j’':1,tu:2,il:3,elle:3,nous:4,vous:5,ils:6,elles:6};
  if(c&&PP[c[1]]&&petit(x)){ const v=['être','avoir'].find(i=>PRES[i].includes(av?av[1]:'')); return v?`Avec « ${c[1]} », on écrit « ${PRES[v][PP[c[1]]]} ».`:''; }
  if(x.id==='C1-CP'&&/^Pourquoi/.test(ask)){ const b=w.match(/va avec (\w+)/); if(b&&av){ const v=['être','avoir'].find(i=>PRES[i].includes(av[1]))||(PRES.être.includes(cite(w))?'être':PRES.avoir.includes(cite(w))?'avoir':''); if(v&&PP[b[1]]) return `Avec « ${b[1]} », on dit « ${PRES[v][PP[b[1]]]} ».`; }
    const b2=w.match(/verbe (être|avoir) avec (\w+)/); if(b2&&PP[b2[2]]) return `Le verbe ${b2[1]} avec « ${b2[2]} », c’est « ${PRES[b2[1]][PP[b2[2]]]} ».`; }
  return ''; }
/* formes de verbe mal écrites parmi les réponses (elles ne sont jamais citées) */
function formeInconnue(x){
  if(!/^C|^G5|^G4/.test(x.fam+x.id.slice(1))&&!/^C/.test(x.id)) return ''; const R=analyse(x.r,x.niv); if(!R.length||analyse(x.w,'CM2').length||/\s/.test(x.w.replace(/^\S+ /,''))&&!analyse(x.r,x.niv).length) return '';
  const r=bas(x.r), w=bas(x.w), t=R[0], g=(a,b)=>r.includes(a)&&w.includes(b);
  if(/ /.test(r)&&r.split(' ')[0]===w.split(' ')[0]) return 'L’auxiliaire est juste. Regarde la fin du participe passé.'; if(/avoir|être/.test(t.aux||'')||/ /.test(r)) return 'L’auxiliaire ou la fin du participe ne va pas. Vérifie les deux.';
  if(/geo|gea/.test(r)&&/g[oa]/.test(w)) return 'Devant a ou o, la lettre g seule se lit comme dans « gâteau ».';
  if(/ç/.test(r)&&/c[oa]/.test(w)) return 'Devant a ou o, la lettre c sans cédille se lit « k ».';
  if(/ç/.test(w)&&!/ç/.test(r)) return 'La cédille ne va pas ici. Regarde l’infinitif.';
  if(sansAcc(r)===sansAcc(w)) return 'Les lettres sont justes, mais un accent ne va pas.';
  if(/^C406/.test(x.id)&&/-eler/.test(x.titre)) return 'Le radical ne va pas. La fin du verbe est-elle muette ? Pense à la règle.';
  if(/i(e|es|ent)$/.test(r)&&/y(e|es|ent)$/.test(w)) return 'Devant un e muet, le y ne reste pas dans ce verbe.';
  if(t.t==='s') return 'Ce n’est pas une forme de ce verbe. Son passé simple est à connaître par cœur.';
  if(t.t==='f') return 'Le radical ne va pas. Au futur, ce verbe a un radical spécial.'.replace(/^(.*)$/,/^C6|^C7/.test(x.id)?'$1':'Ce n’est pas une forme de ce verbe. Vérifie le radical.');
  return /iss/.test(r)&&!/iss/.test(w)?'Il manque un morceau entre le radical et la fin du verbe.':'Ce n’est pas une forme de ce verbe. Pense à son tableau.'; }
/* ---- homophones (H) : chaque mot se prouve par un remplacement ; jamais le jumeau, seul le mot choisi est cité ---- */
function homophone(x){
  const w=bas(x.w), r=bas(x.r), W=q(w), ap=((net(x.p).split('___')[1]||'').match(/^\s*([a-zà-ÿœ’-]+)/i)||[])[1]||'', n=x.id.slice(0,2);
  if(!/___/.test(x.p||'')){ if(/virgule/i.test(x.ask)) return /^(Avant|Après)/.test(x.w)?`Relis à voix haute : tu ne fais pas de pause ${bas(x.w).replace(/ «.*/,'')} ce mot.`:''; return grammaire(x); }
  if(n==='H2'){
    if(w==='on') return `${W} remplace des personnes. Dis « il » à la place : cela ne va pas.`; if(w==='là') return `${W} montre un lieu. Dis « ici » à la place : cela ne va pas.`; if(w==='où') return `${W} demande un lieu ou en dit plus sur un lieu. Ce n’est pas le cas ici.`;
    if(w==='a'&&r==='à') return 'Un accent manque : ce mot n’est pas le verbe avoir.'; if(w==='à'&&r==='a') return 'Ici, c’est le verbe avoir : on peut dire « avait ».';
    if(w==='qu’elle') return `${W} : c’est pour une seule. Relis le début de la phrase.`; if(w==='qu’elles') return `${W} : c’est pour plusieurs. Relis le début de la phrase.`; }
  if(n==='H3'){
    if(DET[w]&&DET[r]) return determinant(x);
    if(w==='à') return r==='au'?`${W} et « le » ne restent pas ensemble devant ce nom.`:/^sans/.test(r)?'Essaie de dire le contraire, « avec » : la phrase reste possible.':`${W} ne montre rien. Ici, on montre une chose ou un être.`;
    if(DET[w]) return `${W} montre une chose et va devant un nom. Ici, on ne montre rien.`;
    if(w==='sans') return `${W} est le contraire de « avec ». Ici, ce n’est pas le sens.`; }
  if(n==='H4'&&RELIE[w]) return RELIE[w]+' Ici, ce n’est pas le sens.';
  if(n==='H5'){
    if(DET[w]&&DET[r]) return determinant(x);
    if(w==='c’est'&&r==='c’était') return `${W} parle du présent. Relis le début de la phrase.`; if(w==='c’était'&&r==='c’est') return `${W} parle du passé. Relis la phrase.`;
    if(w==='c’est') return `${W} veut dire « cela est ». Dis-le à la place : cela ne va pas.`; if(w==='c’était') return `${W} veut dire « cela était ». Dis-le à la place : cela ne va pas.`;
    if(/^s’/.test(w)) return `${W} fait partie d’un verbe et suit « il » ou « elle ».`; if(w==='ses') return `${W} va devant un nom au pluriel. Regarde le mot qui suit.`;
    if(DET[w]) return `${W} va devant un nom ou devant un verbe. Relis la phrase : cela ne va pas.`;
    if(w==='qui') return 'Après « qui », on trouve le verbe. Regarde le mot qui suit.'; if(w==='que') return r==='qui'?'Après « que », on trouve un sujet. Regarde le mot qui suit.':'« que » ne contient pas le petit mot « de ». Relis : on parle de quoi ?'; if(w==='dont') return '« dont » contient le petit mot « de ». Ici, il n’y a pas de « de ».'; }
  if(n==='H6'){ if(w==='nous') return `${W} va devant un verbe. Regarde le mot qui suit.`; if(r==='nous') return `${W} va devant un nom. Regarde le mot qui suit.`; if(r==='les'&&/^leurs?$/.test(w)) return `${W} dit à qui est la chose. Ici, on ne le dit pas.`; if(w==='les') return `${W} ne dit pas à qui est la chose et va devant un pluriel.`; return determinant(x); }
  if(n==='H7'){
    if(/^(me|te|se)$/.test(w)&&/^(me|te|se)$/.test(r)) return `${W} va avec ${{me:'« je »',te:'« tu »',se:'« il », « elle », « ils » ou « elles »'}[w]}. Cherche le sujet.`;
    if(w==='ce') return `${W} va devant un nom. Regarde le mot qui suit.`;
    if(w==='c’est') return `${W} veut dire « cela est ». Dis-le à la place : cela ne va pas.`;
    if(w==='se'&&r==='ce') return `${W} va devant un verbe. Regarde le mot qui suit.`; if(w==='se'&&/^s’est|se sont/.test(r)) return `${W} va devant un verbe conjugué. Ici, un participe passé suit.`; if(w==='se'&&r==='s’en') return `${W} ne suffit pas : ici, il y a aussi l’idée « de là » ou « de cela ».`;
    if(w==='s’est'&&r==='se') return `${W} va devant un participe passé. Ici, le verbe est conjugué.`; if(w==='s’est'&&r==='se sont') return `${W} va avec « il » ou « elle ». Ici, il y en a plusieurs.`; if(w==='se sont'&&r==='s’est') return `${W} va avec « ils » ou « elles ». Ici, il n’y en a qu’un.`; if(w==='s’est'&&r==='ce') return `${W} fait partie d’un verbe. Ici, un nom suit.`; if(w==='s’est'&&r==='s’en') return `${W} va devant un participe passé. Ici, le verbe est conjugué.`; if(w==='s’en') return `${W} contient l’idée « de là » ou « de cela ». Ici, elle n’y est pas.`; }
  return ''; }
