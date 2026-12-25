/* ---- grammaire ---- */
const SIGNES={'.':1,'?':1,'!':1,'un point':'.','un point d’interrogation':'?','un point d’exclamation':'!','une virgule':','};
function signe(x){
  const s=c=>SIGNES[c]===1?c:SIGNES[c], w=s(x.w), r=s(x.r); if(!w||!r||r===',') return '';
  if(/guillemets/i.test(x.titre)) return '';
  if(x.niv==='CP') return {'.':r==='?'?'Ici, on ne raconte pas.':'Ici, on ne raconte pas calmement.','?':'Ici, on ne pose pas de question.','!':'Ici, on ne crie pas une émotion.',',':'La virgule ne finit pas la phrase.'}[w];
  return {'.':r==='?'?'Avec un point, la phrase raconte. Ici, elle attend une réponse.':'Avec un point, la phrase raconte simplement. Ici, on sent une émotion.','?':'Le point d’interrogation sert à poser une question. Ici, on n’attend pas de réponse.','!':'Le point d’exclamation montre une émotion : la joie, la peur, la surprise…',',':'La virgule ne finit pas une phrase.'}[w];
}
const TYPES={déclarative:'Une phrase déclarative raconte ou informe. Ce n’est pas ce que fait celle-ci.',interrogative:'Une phrase interrogative pose une question. Ici, on n’attend pas de réponse.',impérative:'Une phrase impérative donne un ordre ou un conseil. Ici, personne ne donne d’ordre.',
  'je raconte':'Cette phrase ne raconte pas quelque chose.','je demande':'Cette phrase ne pose pas de question.','j’ordonne':'Cette phrase ne donne pas d’ordre.'};
const EMO={'la colère':'La colère, c’est quand on est fâché. Relis la phrase avec la voix.','la peur':'La peur, c’est quand on se sent en danger. Relis la phrase avec la voix.','la joie':'La joie, c’est quand on est très content. Relis la phrase avec la voix.','la surprise':'La surprise, c’est quand on ne s’attend pas à quelque chose.','la douleur':'La douleur, c’est quand on a mal. Relis la phrase avec la voix.','l’admiration':'L’admiration, c’est quand on trouve quelque chose très beau ou très réussi.'};
const NEG={jamais:'« jamais » veut dire « à aucun moment ».',rien:'« rien » veut dire « aucune chose ».',personne:'« personne » veut dire « aucune personne ».',plus:'« plus » veut dire que c’était vrai avant et que c’est fini.',pas:'« pas » dit seulement non.'};
const QUEST={qui:'« Qui » demande une personne.',quand:'« Quand » demande un moment.',où:'« Où » demande un lieu.',comment:'« Comment » demande une manière.',pourquoi:'« Pourquoi » demande une raison.',combien:'« Combien » demande un nombre.',que:'« Que » demande une chose.',quel:'« Quel » demande de choisir une chose.'};
const RELIE={et:'« et » ajoute une chose à une autre.',ou:'« ou » propose un choix : ou bien l’un, ou bien l’autre.',mais:'« mais » oppose deux idées.',car:'« car » donne la cause : on peut dire « parce que ».',donc:'« donc » annonce la conséquence : on peut dire « alors ».',si:'« si » pose une condition.',quand:'« quand » dit le moment.','parce que':'« parce que » donne la cause.','parce qu’':'« parce que » donne la cause.',or:'« or » apporte une information nouvelle.',ni:'« ni » ajoute dans une phrase négative.',lorsque:'« lorsque » dit le moment.',puis:'« puis » dit ce qui vient après.'};
/* classe d'un mot : ce que serait la classe choisie, et pourquoi elle ne va pas ici */
function classe(x,mot){
  const m=q(mot), w=x.w.replace(/^(?:un|une) /,''), r=x.r.replace(/^(?:un|une) /,''), pt=petit(x);
  if(/^nom, /.test(w)&&/^nom, /.test(r)) return /sujet/.test(w)?`${m} est bien un nom, mais ce n’est pas lui qui commande le verbe.`:`${m} est bien un nom, mais il ne complète pas le verbe : il le commande.`;
  if(/^nom, sujet/.test(w)) return `Ici, ${m} ne commande pas le verbe : ce n’est pas le sujet.`;
  if(/^nom, compl/.test(w)) return `Ici, ${m} ne nomme pas une personne, un animal ou une chose.`;
  switch(w){
    case 'verbe': return x.id==='G4-CP'?`${m} ne dit pas ce que l’on fait.`:pt?`Ici, ${m} n’est pas une action : il ne se conjugue pas.`:`Ici, ${m} n’est pas conjugué avec un sujet : ce n’est pas un verbe.`;
    case 'nom': case 'nom commun': if(r==='nom propre') return `${m} est le nom d’une seule personne ou d’un seul lieu. Regarde sa première lettre.`;
      return x.id==='G4-CP'?`${m} ne nomme pas une chose, un animal ou une personne.`:`Ici, ${m} ne nomme pas une personne, un animal ou une chose.`;
    case 'nom propre': return r==='nom commun'?`${m} n’a pas de majuscule : ce n’est pas le nom d’une seule personne.`:'Un nom propre, c’est le nom d’une personne ou d’un lieu : Lina, Paris.';
    case 'adjectif': return `Ici, ${m} ne dit pas comment est le nom.`;
    case 'déterminant': return pt?'Un déterminant va devant un nom : un, mes, ces.':'Un déterminant est un petit mot placé devant un nom : « un », « mes », « ces ».';
    case 'pronom personnel sujet': return 'Un pronom sujet remplace un nom : je, tu, il, elle…';
    case 'pronom': return `Un pronom remplace un nom. Ici, ${m} est placé devant un nom.`;
    case 'adverbe': return `${m} peut changer : un adverbe ne change jamais.`;
    case 'petit mot': return 'Un petit mot va devant un nom : un, le, des.';
    case 'article défini': return 'Les articles définis sont : le, la, l’, les.';
    case 'article indéfini': return 'Les articles indéfinis sont : un, une, des.';
    case 'déterminant possessif': return 'Un déterminant possessif dit à qui est la chose : mon, ta, leurs.';
    case 'déterminant démonstratif': return 'Un déterminant démonstratif montre : ce, cet, cette, ces.';
  } return ''; }
/* pronoms sujets */
const PRP={il:['m','s'],elle:['f','s'],ils:['m','p'],elles:['f','p']};
function pronomSujet(x){
  const w=bas(x.w), r=bas(x.r); if(!PRP[w]||!PRP[r]) return '';
  const g=PRP[w][0]!==PRP[r][0], n=PRP[w][1]!==PRP[r][1], W=q(w), pl=PRP[w][1]==='p';
  if(n&&!g||n&&g&&petit(x)) return petit(x)?`${W}, c’est pour ${pl?'plusieurs':w==='elle'?'une seule':'un seul'}.`:`${W} remplace un groupe au ${NT[PRP[w][1]]}. Ici, le groupe est au ${NT[PRP[r][1]]}.`;
  if(g&&!n) return petit(x)?`${W}, c’est pour le ${GT[PRP[w][0]]}.`:`${W} remplace un groupe ${GT[PRP[w][0]]}.${r==='ils'?' Ici, il y a au moins un nom masculin.':' Ici, le groupe est '+GT[PRP[r][0]]+'.'}`;
  return `${W} remplace un groupe au ${GT[PRP[w][0]]} ${NT[PRP[w][1]]}. Ici, le groupe est au ${GT[PRP[r][0]]} ${NT[PRP[r][1]]}.`;
}
/* pronoms compléments : le, la, les, l’ (COD) ; lui, leur (COI) ; il, elle, eux… */
const PC={le:['d','m','s'],la:['d','f','s'],les:['d','?','p'],'l’':['d','?','s'],lui:['i','?','s'],leur:['i','?','p']};
function pronomCompl(x){
  const w=bas(x.w), r=bas(x.r); if(!PC[r]) return ''; const W=q(w);
  if(/^(il|elle|ils|elles)$/.test(w)) return `${W} est un pronom sujet. Ici, le groupe remplacé complète le verbe.`;
  if(w==='eux') return '« eux » ne se met pas juste devant le verbe.';
  if(!PC[w]) return ''; const a=PC[r], b=PC[w];
  if(a[0]!==b[0]) return b[0]==='i'?`${W} remplace « à quelqu’un ». Ici, il n’y a pas de « à » après le verbe.`:`${W} remplace un groupe placé sans petit mot après le verbe. Ici, il y a « à ».`;
  if(a[2]!==b[2]) return `${W} remplace un groupe au ${NT[b[2]]}. Ici, le groupe est au ${NT[a[2]]}.`;
  if(a[1]!=='?'&&b[1]!=='?'&&a[1]!==b[1]) return `${W} remplace un groupe ${GT[b[1]]}. Ici, le groupe est ${GT[a[1]]}.`;
  return ''; }
/* déterminants : possessifs, démonstratifs, articles, quel */
const DET={mon:['1','m','s'],ma:['1','f','s'],mes:['1','?','p'],ton:['2','m','s'],ta:['2','f','s'],tes:['2','?','p'],son:['3','m','s'],sa:['3','f','s'],ses:['3','?','p'],notre:['4','?','s'],nos:['4','?','p'],votre:['5','?','s'],vos:['5','?','p'],leur:['6','?','s'],leurs:['6','?','p'],
  ce:['d','m','s'],cet:['d','m','s'],cette:['d','f','s'],ces:['d','?','p'],le:['a','m','s'],la:['a','f','s'],les:['a','?','p'],un:['i','m','s'],une:['i','f','s'],des:['i','?','p'],quel:['q','m','s'],quelle:['q','f','s'],quels:['q','m','p'],quelles:['q','f','p']};
const AQUI={1:'à moi',2:'à toi',3:'à lui ou à elle',4:'à nous',5:'à vous',6:'à eux ou à elles'};
function determinant(x){
  const w=bas(x.w), r=bas(x.r), a=DET[r], b=DET[w]; if(!a||!b||!/___/.test(x.p||'')) return ''; const W=q(w);
  const suiv=((net(x.p).split('___')[1]||'').match(/^\s*([a-zà-ÿœ’-]+)/i)||[])[1]||'', voy=VOY.includes(bas(suiv)[0])||/^h/i.test(suiv);
  const pron=/^(le|la|les)$/.test(w)&&/^(le|la|les)$/.test(r)&&/\?|\./.test(net(x.p).split('___')[0])&&/^H5|^G4/.test(x.id);
  if(a[0]!==b[0]){ if(AQUI[a[0]]&&AQUI[b[0]]) return `${W} veut dire que c’est ${AQUI[b[0]]}. Ici, à qui est-ce ?`; return ''; }
  if(pron) return a[2]!==b[2]?`${W} remplace un nom au ${NT[b[2]]}. Ici, le nom est au ${NT[a[2]]}.`:a[1]!=='?'&&b[1]!=='?'&&a[1]!==b[1]?`${W} remplace un nom ${GT[b[1]]}. Relis le nom dans la première phrase.`:'';
  if(a[2]!==b[2]) return x.niv==='CP'?`${W}, c’est pour ${b[2]==='p'?'plusieurs':b[1]==='f'?'une seule':'un seul'}.`:`${W} va devant un nom au ${NT[b[2]]}. Ici, le nom est au ${NT[a[2]]}.`;
  if(r==='ce'&&w==='cet') return '« cet » va devant une voyelle ou un h muet. Regarde la première lettre du nom.';
  if(r==='cet'&&w==='ce') return '« ce » va devant une consonne. Regarde la première lettre du nom.';
  if(/^(mon|ton|son)$/.test(r)&&/^(ma|ta|sa)$/.test(w)&&voy) return `${W} ne se met pas devant une voyelle. Dis les deux mots ensemble.`;
  if(a[1]!=='?'&&b[1]!=='?'&&a[1]!==b[1]) return x.niv==='CP'?`${W} va avec un nom ${GT[b[1]]}.`:`${W} va devant un nom ${GT[b[1]]}. Ici, le nom est ${GT[a[1]]}.`;
  return ''; }
const estInf=m=>(FORMES[bas(m)]||[]).some(a=>a.t==='I');
function grammaire(x){
  const {ask,p,w,r,titre}=x, mot=cite(ask), W=q(w), P=net(p);
  if(SIGNES[w]&&SIGNES[r]) return signe(x);
  if(TYPES[w]&&TYPES[r]) return petit(x)?{'je raconte':r==='je demande'?'Cette phrase attend une réponse.':'Cette phrase demande de faire quelque chose.','je demande':'Cette phrase n’attend pas de réponse.','j’ordonne':'Cette phrase ne demande pas de faire quelque chose.'}[w]||'':TYPES[w];
  if(EMO[w]&&EMO[r]) return EMO[w];
  if(w==='affirmative'&&r==='négative') return 'Cherche autour du verbe : il y a deux petits mots qui disent non.';
  if(w==='négative'&&r==='affirmative') return 'Une phrase négative a deux mots autour du verbe, comme « ne… pas ». Ici, il n’y en a pas.';
  if(/^Quelle phrase est (déclarative|interrogative|impérative)/.test(ask)){ const t=RegExp.$1;
    if(/\?$/.test(w)) return 'Cette phrase finit par un point d’interrogation : elle pose une question.';
    if(t==='interrogative') return 'Cette phrase ne finit pas par un point d’interrogation : elle ne pose pas de question.';
    return t==='impérative'?'Cette phrase raconte ou informe : elle ne donne pas d’ordre.':'Cette phrase donne un ordre ou un conseil : elle ne raconte pas.'; }
  if(/négation encadre|» encadre…/.test(ask)&&/^(le|la|les|l’)/.test(w)) return /participe/.test(w)?'Les deux mots de la négation sont placés avant le participe passé. Qu’y a-t-il entre eux ?':'Regarde le mot placé entre les deux mots de la négation.';
  if(/mot de la négation complète/.test(ask)&&NEG[w]) return NEG[w]+' Relis ce qui est entre parenthèses.';
  if(/mot interrogatif/.test(ask)&&QUEST[bas(w)]) return QUEST[bas(w)]+' Relis la réponse.';
  if(ask==='Pour dire non :') return w==='non'?'« non » ne se met pas dans la phrase.':w==='ne'?'« ne » va avant le verbe.':'« pas » va après le verbe.';
  if(/^Quel mot faut-il écrire/.test(ask)&&/^(ne|n’)$/.test(w)) return w==='ne'?'« ne » va devant une consonne. Regarde la première lettre du mot suivant.':'« n’ » va devant une voyelle. Regarde la première lettre du mot suivant.';
  if(/est-elle posée/.test(ask)) return {'avec la voix':'Avec la voix, l’ordre des mots ne change pas et rien ne s’ajoute.','avec « est-ce que »':'Cherche « est-ce que » dans la question : il n’y est pas.','le sujet après le verbe':'Ici, le sujet est placé avant le verbe.'}[w]||'';
  if(/le sujet après le verbe/.test(ask)&&/\?$/.test(w)) return /^est-ce/i.test(w)?'Cette question commence par « est-ce que ».':/-(je|tu|il|elle|on|nous|vous|ils|elles|ce)\b/.test(w)?'':'Dans cette question, le sujet est resté avant le verbe.';
  if(/avec « est-ce que »/.test(ask)&&/\?$/.test(w)&&!/est-ce qu/i.test(w)) return 'Dans cette question, il n’y a pas « est-ce que ».';
  if(/^Je donne un ordre/.test(ask)||/^Je donne l’ordre/.test(ask)){
    if(/^(tu|nous|vous) /i.test(w)) return 'Dans un ordre, on n’écrit pas le sujet.';
    const f=/ons$/.test(w)?'nous':/ez$|^(dites|faites|soyez)$/i.test(w)?'vous':'tu'; return cite(ask)&&f!==cite(ask)?`${W} donne un ordre à « ${f} ».`:''; }
  if(/exprime une émotion/.test(ask)) return /\?$/.test(w)?'Cette phrase pose une question.':'Cette phrase informe simplement : elle ne montre pas d’émotion.';
  if(/^Combien de phrases/.test(ask)) return 'Compte les points à la fin des phrases.';
  if(/^Combien de groupes nominaux/.test(ask)) return +w>+r?'Tu en as compté trop. Un groupe nominal a un déterminant et un nom.':'Il en manque. Cherche chaque nom avec son déterminant.';
  if(/^Combien de compléments circ/.test(ask)) return +w>+r?'Tu en as compté trop. Ne compte que les groupes que l’on peut supprimer et déplacer.':'Il en manque. Essaie de déplacer ou de supprimer chaque groupe.';
  if(/^Combien de propositions/.test(ask)) return +w>+r?'Tu en as compté trop. Un infinitif n’est pas un verbe conjugué.':'Il en manque. Compte tous les verbes conjugués.';
  /* sujet et compléments */
  if(/^Quel est le sujet/.test(ask)){ const f=bas(P), k=f.indexOf(bas(w)); if(/^(que|qui|où)$/i.test(w)) return `${W} pose la question : ce n’est pas le sujet.`;
    if((FORMES[bas(w).replace(/^(se |s’)/,'')]||[]).some(a=>a.p)) return `${W} est le verbe. On cherche qui le commande.`;
    if(k===0||/^[\s,]*$/.test(P.slice(0,Math.max(0,k)))||/^(À la|À l’|Au|Aux|Dans|Sur|Sous|Pendant|En|Vers|Devant|Derrière|Près|Au fond de|Par|De|Chez|Après|Avant|Entre|Autour) ?/.test(P)&&k>0&&k<30&&!/,/.test(P.slice(0,k))) return `Essaie « c’est… qui » avec ${W} : cela ne va pas. Ce groupe donne une précision.`;
    return `Essaie « c’est… qui » avec ${W} : cela ne va pas. Ce groupe complète le verbe.`; }
  if(/est le complément d’objet/.test(ask)||/groupe est le COI/.test(ask)){ if((FORMES[bas(w)]||[]).some(a=>a.p)) return `${W} est le verbe. On cherche ce qui le complète.`;
    if(/COI/.test(ask)&&/ /.test(w)&&bas(P).startsWith(bas(w))) return `${W} contient le sujet et le verbe. On cherche seulement le complément.`;
    const s=(p.match(/\[([^\]]+)\]/)||[])[1]; if(s&&bas(s)===bas(w)||!s&&(sujetDe(P)===bas(w)||P.startsWith(w)&&/^(le|la|les|l’|un|une|des|mon|ma|mes|ton|ta|tes|son|sa|ses|nos|notre|votre|vos|leurs?|je|tu|il|elle|on|nous|vous|ils|elles)/i.test(w)&&!/(matin|soir|midi|jour|année|semaine|nuit|di)$/.test(w))) return `${W} est le sujet : il commande le verbe.`;
    return `${W} donne une précision : on peut déplacer ce groupe ou le supprimer.`; }
  if(/est un complément circonstanciel/.test(ask)||/peut-on supprimer/.test(ask)){ if((FORMES[bas(w)]||[]).some(a=>a.p)) return `${W} est le verbe : sans lui, il n’y a plus de phrase.`;
    if(bas(w)===sujetDe(P)||P.startsWith(w)&&/^[A-ZÀ-Ý]/.test(w)) return `${W} est le sujet : on ne peut pas le supprimer.`;
    if(/ /.test(w)) return `${W} complète directement le verbe : ce groupe ne se déplace pas.`; return ''; }
  if(/ne sont ni le sujet ni le verbe/.test(ask)){ const L=w.split(', '), s=sujetDe(P); return L.some(m=>(FORMES[bas(m)]||[]).some(a=>a.p))?'Tu as gardé le verbe. Retire le sujet et le verbe.':'Tu as gardé le sujet. Retire le sujet et le verbe.'; }
  if(/déplace bien le complément|met le complément au début/.test(ask)) return /^Arrive|^[A-ZÀ-Ý][a-zà-ÿ]+(e|ent|t|d) (le|la|les|ma|mon|mes|un|une|nos|notre) /.test(w)&&!bas(w).startsWith(bas(x.r).split(',')[0])&&(FORMES[bas(w.split(' ')[0])]||[]).some(a=>a.p)?'Cette phrase commence par le verbe : ce n’est pas le complément que tu as déplacé.':petit(x)?'Ici, le complément n’est pas au début de la phrase.':'Ici, le complément coupe la phrase en deux ou n’est pas à sa place. Relis à voix haute.';
  if(/^« .+ » est…$/.test(ask)||/quelle classe|nom, verbe ou petit mot|c’est…$/.test(ask)&&/nom|adjectif|déterminant|verbe|pronom|petit mot/.test(w)||/^Ici, « .+ » est…$/.test(ask)){
    const m=mot||ask.split(' : ')[0]; 
    if(w==='un COD'||w==='COD') return r.includes('attribut')?`${q(m)} ne désigne pas une autre chose : il parle du sujet.`:'Un COD suit le verbe sans « à » ni « de ». Ce n’est pas le cas ici.';
    if(w==='un COI'||w==='COI') return 'Un COI a besoin d’un petit mot comme « à » ou « de ». Ici, il n’y en a pas.';
    if(w==='attribut du sujet') return r==='épithète'?`${q(m)} est placé juste à côté du nom, sans verbe entre les deux.`:`${q(m)} ne dit pas comment est le sujet, ni qui il est.`;
    if(w==='épithète') return `Entre ${q(m)} et le nom, il y a un verbe. Une épithète touche le nom.`;
    if(w==='conjugué') return `${q(m)} ne change pas avec le sujet.`; if(w==='à l’infinitif') return `${q(m)} change avec le sujet. L’infinitif ne change pas.`;
    if(/^l[e’].*(futur|présent|imparfait|passé)/.test(w)) return tempsNom(x,m);
    const c=classe(x,m); if(c) return c; }
  if(/Dans cette phrase, « .+ » est…/.test(ask)) return /sujet/.test(w)?`Qui fait l’action ? Ce n’est pas ${q(mot)}.`:`Qui fait l’action ? Relis la phrase avec ${q(mot)}.`;
  if(/complément circonstanciel…$/.test(ask)) return {'de temps':'Un complément de temps répond à « quand ? ». Pose la question.','de lieu':'Un complément de lieu répond à « où ? ». Pose la question.','de cause':'Un complément de cause répond à « pourquoi ? ». Pose la question.'}[w]||'';
  if(/^Cette phrase est…/.test(ask)) return /^complexe/.test(w)?(/infinitif/.test(titre)?'Il y a un seul verbe conjugué : l’autre est à l’infinitif.':'Compte les verbes conjugués : tu n’en trouveras pas deux.'):'Relis bien : il y a plus d’un verbe conjugué.';
  if(/verbes conjugués/.test(ask)) return /seulement$/.test(w)?'Il manque un verbe : cherche encore.':'Un des mots choisis n’est pas un verbe conjugué.';
  if(/^Pourquoi y a-t-il une virgule/.test(ask)) return /sépare le sujet/.test(w)?'On ne met jamais de virgule entre le sujet et le verbe.':/termine/.test(w)?'C’est le point qui termine la phrase.':'';
  if(/virgule bien placée/.test(ask)) return bas(w).split(',').length>1&&w.split(',')[0].split(' ').length>r.split(',')[0].split(' ').length?'La virgule arrive trop tard : elle sépare le sujet et le verbe.':'La virgule arrive trop tôt : elle coupe le complément en deux.';
  if(/^Quel est le groupe verbal/.test(ask)) return P.startsWith(w)?`${W} est le groupe sujet. Le groupe verbal contient le verbe.`:`Dans ${W}, il manque le verbe.`;
  if(/mot (ne )?peut-on (pas )?enlever/.test(ask)) return /pas enlever/.test(ask)?`On peut enlever ${W} : on comprend encore de quoi on parle.`:`Sans ${W}, le groupe ne va plus.`;
  if(/^Quel est le nom/.test(ask)) return /^(un|une|le|la|les|l’|mon|ma|mes|ton|ta|tes|son|sa|ses|nos|notre|votre|vos|leur|leurs|des|ce|cette|ces|cet)$/i.test(w)?`${W} est le petit mot placé devant le nom.`:`${W} dit comment est le nom : ce n’est pas le nom.`;
  if(/est le déterminant/.test(ask)) return 'Le déterminant est un petit mot placé devant le nom. '+`Ce n’est pas ${W}.`;
  if(/est l’adjectif|dit comment est/.test(ask)) return (FORMES[bas(w)]||[]).some(a=>a.p)&&!/^(un|une|le|la|les)$/.test(w)?`${W} est le verbe. On cherche comment est le nom.`:`${W} ne dit pas comment est le nom.`;
  if(/^Avec quel mot .* s’accorde/.test(ask)) return bas(w)===bas(mot)?`${W} est l’adjectif : avec quel mot va-t-il ?`:`${W} est le déterminant : lui aussi suit le nom.`;
  if(/est l’adverbe/.test(ask)) return `${W} peut changer (au pluriel ou avec un autre sujet). Un adverbe ne change jamais.`;
  if(/est la préposition|est la conjonction de sub/.test(ask)) return /préposition/.test(ask)?`${W} n’est pas un petit mot invariable qui introduit un groupe.`:`${W} ne relie pas les deux parties de la phrase.`;
  if(/ne change jamais\s?\?|est invariable\s?\?/.test(ask)&&!/ /.test(w)) return `${W} peut changer : essaie au pluriel, au féminin ou avec un autre sujet.`;
  if(/est le complément du nom/.test(ask)) return `${W} contient le nom principal. On cherche le groupe qui le précise.`;
  if(/^Quel mot est le pronom sujet|^Quel est le pronom sujet/.test(ask)) return (FORMES[bas(w)]||[]).some(a=>a.p)&&!/^(la|le|les)$/i.test(w)?`${W} est le verbe. On cherche qui fait l’action.`:`${W} ne remplace pas le sujet.`;
  if(/groupe sujet par un pronom/.test(ask)) return pronomSujet({...x,w:w.split(' ')[0],r:r.split(' ')[0]});
  if(PRP[bas(w)]&&PRP[bas(r)]&&!/^Quel mot va|petit mot va devant le verbe|va avec le verbe/.test(ask)) return pronomSujet(x);
  if(/pronom va avec le verbe/.test(ask)){ const f={je:'-e',tu:'-es',il:'-e',elle:'-e',nous:'-ons',vous:'-ez',ils:'-ent',elles:'-ent'}[bas(w)]; return f?`Avec « ${bas(w)} », le verbe finit par ${f}.`:''; }
  if(/petit mot va devant le verbe/.test(ask)){ const v=((P.split('___')[1]||'').trim().split(/[\s.!?]/)[0]||'').replace(/^’/,''), inf=['être','avoir'].find(i=>PRES[i].includes(v)), k={je:1,'j’':1,tu:2,il:3,elle:3,on:3,nous:4,vous:5,ils:6,elles:6}[bas(w)];
    if(!inf||!k) return ''; if(PRES[inf][k]===v) return pronomSujet(x); return `Avec « ${bas(w)} », on dit « ${PRES[inf][k]} ».`; }
  if(/pronom remplace le (complément|groupe)|___/.test(ask+p)&&PC[bas(r)]&&(PC[bas(w)]||/^(il|elle|ils|elles|eux)$/.test(bas(w)))&&/^G4|^G5/.test(x.id)) return pronomCompl(x);
  if(/relie les deux parties/.test(ask)||RELIE[bas(w)]&&RELIE[bas(r)]) return RELIE[bas(w)]?RELIE[bas(w)]+(/^H4/.test(x.id)?'':' Relis la phrase avec ce mot.'):`${W} est dans une des deux parties : il ne les relie pas.`;
  if(/^Quel signe|bon signe/.test(ask)) return '';
  if(/pluriel de/.test(ask)&&/^Que fait-on/.test(ask)) return /^Rien/.test(w)?'Regarde la dernière lettre : le mot doit changer au pluriel.':/^Rien/.test(r)?'Regarde la dernière lettre du mot : elle est déjà celle du pluriel.':'Regarde la fin du mot : elle dit quelle lettre ajouter.';
  if(/^Pourquoi (ce mot prend-il|écrit-on ce pluriel)/.test(ask)){ const s=(P.split('→')[0]||'').trim().split(' ').pop(), f=(w.match(/par (-\S+?)\.?$/)||[])[1]; return s&&f&&!s.endsWith(f.slice(1))?`Au singulier, on écrit « ${s} » : il ne finit pas par ${f}.`:''; }
  if(/fin du mot/.test(ask)&&/^(s|x)$/.test(w)) return w==='s'?'Regarde la fin du mot au singulier : il ne prend pas un s comme les autres.':'Regarde la fin du mot au singulier : il ne prend pas de x.';
  if(/fin du mot/.test(ask)&&w==='als') return 'Au pluriel, les mots en -al changent presque tous.';
  if(/fin du mot/.test(ask)&&w==='aux'&&r==='als') return 'Ce mot est une exception : il ne suit pas la règle des mots en -al.';
  if(/^(un seul|plusieurs)$/.test(w)&&/un seul|plusieurs|Combien/.test(ask)){ return w==='un seul'?'Regarde le petit mot : il y en a plus d’un.':'Regarde le petit mot : il n’y en a pas d’autres.'; }
  if(/^(masculin|féminin)$/.test(w)){ const m=P||ask.split(' : ')[1]||''; return w==='masculin'?'On ne peut pas dire « un » devant ce nom.':'On ne peut pas dire « une » devant ce nom.'; }
  if(/^Où y a-t-il (plusieurs|une? seule?)/.test(ask)) return RegExp.$1==='plusieurs'?`${W} : il n’y en a qu’un seul.`.replace('un seul',/^(une|la|ma|ta|sa|cette)/.test(w)?'une seule':'un seul'):`${W} : il y en a plusieurs.`;
  if(/^Laquelle est une phrase/.test(ask)) return /[.!?]$/.test(w)?'':/^[a-zà-ÿ]/.test(w)?(w.split(' ').sort().join(' ')===bas(r.replace(/[.!?]/g,'')).split(' ').sort().join(' ')?'Les mots sont mélangés : on ne comprend pas.':'Il n’y a ni majuscule ni point.'):'';
  if(/donne un ordre/.test(ask)) return 'Cette phrase raconte : elle ne donne pas d’ordre.';
  if(/^Laquelle dit (oui|non)/.test(ask)) return RegExp.$1==='oui'?'Il y a « ne » et « pas » : elle dit non.':'Il n’y a pas « ne… pas » : elle dit oui.';
  if(/^Où est la majuscule/.test(ask)) return `${W} est une petite lettre.`;
  if(/^Lequel est un (nom|verbe|petit mot)/.test(ask)){ const t=RegExp.$1, d=/^(un|une|le|la|les|des|mon|ma|mes|ton|ta|tes|son|sa|ses|ce|cette|ces|l’|du|nos|vos)$/.test(w); 
    if(d) return `${W} est un petit mot : il va devant un nom.`; return t==='nom'?`${W} ne nomme pas une chose.`:t==='verbe'?`${W} ne dit pas ce que l’on fait.`:(FORMES[w]||[]).some(a=>a.p)?`${W} n’est pas un petit mot : il dit ce que l’on fait.`:`${W} n’est pas un petit mot placé devant un nom.`; }
  if(/groupe nominal\s?\?/.test(ask)&&/^(Lequel est un|Quel est le) groupe nominal/.test(ask)) return /^(il|elle|on|nous|vous|je|tu|ils|elles)( |$)/i.test(w)?(/ /.test(w)?`Dans ${W}, il y a un verbe conjugué.`:`${W} est un pronom : il n’a pas de déterminant.`):`Dans ${W}, il n’y a pas de déterminant avec un nom.`;
  if(/^Où est l’adjectif/.test(ask)) return 'Trouve d’abord le nom, puis regarde de quel côté est l’adjectif.';
  if(/^Quelle phrase est enrichie/.test(ask)) return 'Cette phrase est la plus courte : on n’y a rien ajouté.';
  if(/^Que remplace/.test(ask)) return `Remplace ${q(mot)} par ${W} : la phrase n’a plus de sens.`;
  if(/^Quel nom désigne cel/.test(ask)) return `${W} est bien un nom, mais il ne fait pas l’action.`;
  return ''; }
function sujetDe(P){ let s=P.replace(/^[^,]*, /,m=>/^(Le|La|Les|Mon|Ma|Mes|Un|Une|Nos|Notre|L’)[^,]*, /.test(m)&&!/(matin|soir|midi|jour|année|semaine|nuit|dernier|lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|été|hiver)/.test(m)?m:'').split(' '); const L=[]; for(const m of s){ if(L.length&&(FORMES[bas(m)]||[]).some(a=>a.p)) break; L.push(m); } return L.length<s.length?bas(L.join(' ')):''; }
function tempsNom(x,m){ const T={futur:'f',présent:'p',imparfait:'i','passé simple':'s','passé composé':'pc','plus-que-parfait':'pq'}, k=Object.keys(T).find(n=>x.w.endsWith(n)); if(!k) return ''; const f=T[k];
  return {f:'Au futur, il y a un r juste avant -ai, -as, -a, -ons, -ez, -ont. Regarde la fin du verbe.',p:'Au présent, l’action se passe maintenant ou d’habitude. Regarde la fin du verbe.',i:'À l’imparfait, le verbe finit par -ais, -ait, -ions, -iez ou -aient. Regarde bien.',s:'Au passé simple, le verbe finit par exemple par -a, -it ou -èrent. Regarde bien.',pc:'Au passé composé, l’auxiliaire est au présent. Regarde le verbe.',pq:'Au plus-que-parfait, l’auxiliaire est à l’imparfait. Regarde le verbe.'}[f]; }
