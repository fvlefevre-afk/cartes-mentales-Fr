/* ---- orthographe : on part de la lettre et de ses voisines ; jamais le mot faux ---- */
function voisines(p){ const P=net(p), i=P.indexOf('___'); if(i<0) return null; const a=(P.slice(0,i).match(/[a-zà-ÿœæ]*$/i)||[''])[0], b=(P.slice(i+3).match(/^[a-zà-ÿœæ]*/i)||[''])[0]; return {av:bas(a),ap:bas(b),l:bas(a).slice(-1),s:bas(b)[0]||''}; }
const V=c=>!!c&&VOY.includes(c), DOUX=c=>!!c&&'eiyéèêëîï'.includes(c), DUR=c=>!!c&&'aouàâôûùœ'.includes(c);
/* lettre qui suit le morceau cherché dans un mot entier (s'il n'y est qu'une fois) */
function suite(p,g){ const m=bas(net(p).trim().split('→').pop().trim()).split(' ').filter(z=>z.includes(g)); if(m.length!==1||m[0].split(g).length!==2) return null; return m[0].split(g)[1][0]||''; }
function muette(x,v){ const {w,r}=x, m=v.av+r; if(w.length>1||v.ap) return ''; if(/x|z/.test(r)||MUETTE_SANS[m]||/^(O305|O205)/.test(x.id)) return `Ce mot est à mémoriser : il ne finit pas par un ${w}.`;
  return x.niv==='CP'?`Dis le mot au féminin, ou un mot de sa famille. Tu ne dis pas « ${w} ».`:petit(x)?`Dis le féminin ou un mot de la famille : la lettre ${w} ne s’y lit pas.`:`Cherche le féminin ou un mot de la même famille : la lettre ${w} ne s’y prononce pas.`; }
function lettresFausses(x){
  const v=voisines(x.p); if(!v) return ''; const {w,r}=x, pt=petit(x), S='« '+v.s+' »', dans=(...L)=>L.includes(w)&&L.includes(r), CP=x.niv==='CP';
  if(/muette/.test(x.ask)&&!/^[aeiouy]/.test(w)){ const m=muette(x,v); if(m) return m; }
  if(dans('m','n')||dans('mm','m')||dans('nn','n')){
    if(w.length===1&&r.length===1){ if(/verbe/.test(x.titre)) return 'Écris le verbe : garde la même lettre.';
      if(!v.s||!/m ou n/.test(x.ask)) return ''; const regle='mbp'.includes(v.s); if((r==='m')!==regle) return 'Attention : ce mot est une exception, il ne suit pas la règle.';
      return w==='n'?`La lettre qui suit est ${S}. Relis la règle.`:pt?`La lettre qui suit est ${S}. « m » va devant b ou p.`:`« m » s’écrit devant m, b ou p. Ici, la lettre qui suit est ${S}.`; } }
  if(['c','k','qu'].includes(r)&&['c','k','qu'].includes(w)){
    if(w==='k') return 'La lettre k est rare : on la trouve dans quelques mots venus d’ailleurs.';
    if(w==='c') return DOUX(v.s)?`Devant ${S}, la lettre c se lit « s ».`:'Ici, la règle ne suffit pas : c’est un mot à mémoriser.';
    return !v.s?'« qu » ne s’écrit pas à la fin d’un mot.':r==='k'?'Ici, la règle ne suffit pas : c’est un mot à mémoriser.':DUR(v.s)?`« qu » s’écrit surtout devant e ou i. Ici, la lettre qui suit est ${S}.`:V(v.s)?'':`« qu » s’écrit devant une voyelle. Ici, la lettre qui suit est ${S}.`; }
  if(['c','ç','s','ss'].includes(r)&&['c','ç','s','ss'].includes(w)&&!/^O9/.test(x.id)||dans('s','ss')){
    const entre=V(v.l)&&V(v.s), autre=pt?'Ce mot s’écrit avec une autre lettre.':'On lirait bien « s », mais ce mot s’écrit autrement. Pense à sa famille.';
    if(w==='ss') return !v.av?'On n’écrit jamais ss au début d’un mot.':!entre?'« ss » s’écrit seulement entre deux voyelles.':r==='s'?'Avec ss, on lirait « s ». Ici, on lit « z ».':autre;
    if(w==='s') return entre?'Entre deux voyelles, un seul s se lit « z ».':autre;
    if(w==='c') return DUR(v.s)?`Devant ${S}, la lettre c se lit « k ».`:DOUX(v.s)?autre:`Devant ${S||'une consonne'}, la lettre c se lit « k ».`;
    return DOUX(v.s)?`Devant ${S}, la lettre c n’a pas besoin de cédille.`:autre; }
  if(['g','ge','gu'].includes(r)&&['g','ge','gu'].includes(w)){
    if(w==='g') return DOUX(v.s)?`Devant ${S}, la lettre g se lit « j ».`:`Devant ${S}, la lettre g se lit comme dans « gâteau ».`;
    if(w==='ge') return r==='gu'?'Avec « ge », on lirait « j ».':DOUX(v.s)?`Devant ${S}, la lettre g se lit déjà « j » : le e ne sert à rien.`:'Avec « ge », on lirait « j ». Ici, le g se lit comme dans « gâteau ».';
    return r==='ge'?'Avec « gu », le g se lirait comme dans « gâteau ».':DOUX(v.s)?'Avec « gu », le g se lirait comme dans « gâteau ».':'Le u ne sert que devant e ou i. Regarde la lettre qui suit.'; }
  const Y=['il','ille','ill','y','i','oi','oy']; if(Y.includes(r)&&Y.includes(w)){
    if(w==='il') return v.ap?'« il » s’écrit à la fin d’un mot. Ici, le mot continue.':'« il » finit un nom masculin, après une voyelle. Regarde bien.';
    if(w==='ille') return '« ille » s’écrit après une consonne ou à la fin d’un nom féminin.';
    if(w==='ill') return /^o[iy]$/.test(r)?'« ill » ne se lit pas comme « oi ».':r==='y'?'Avec « ill », il manque un i : ici, on en lit deux.':'Regarde la lettre avant et la fin du mot : la règle est différente ici.';
    if(w==='y') return 'Le y vaut deux i, comme dans « crayon ». Ici, on n’en lit pas deux.';
    if(w==='i') return r==='y'?'Un seul i ne suffit pas : ici, on en lit deux.':'Un i tout seul ne suffit pas après cette voyelle.';
    if(w==='oi') return 'Une voyelle suit : relis la règle.'; if(w==='oy') return 'Ici, il n’y a pas de voyelle juste après.'; }
  const E=['e','é','è','ê']; if(E.includes(r)&&E.includes(w)){
    if(w==='e') return pt?'Sans accent, le e ne se lit pas comme il faut.':'Sans accent, la lettre e ne se lit pas comme il faut dans ce mot.';
    if(r==='e') return v.ap.length>1&&!V(v.ap[0])&&!V(v.ap[1])?'Regarde après le e : devant deux consonnes, pas d’accent.':'';
    if(w==='é') return pt?'« é » se lit comme dans « bébé ».':'« é » se lit comme dans « bébé ». Relis le mot.'; if(w==='è') return r==='ê'?'On lirait bien le mot, mais son accent est à mémoriser.':'« è » se lit comme dans « mère ». Relis le mot.';
    return r==='é'?'« ê » se lit comme dans « fête ». Relis le mot.':'« ê » est rare : il est dans des mots à mémoriser.'; }
  const N=['é','ée','er','té','tée','tié']; if(N.includes(r)&&N.includes(w)){
    if(w==='er') return '« -er » finit surtout des verbes. Ici, on cherche un nom.'; if(w==='ée') return '« -ée » finit un nom féminin. Regarde le petit mot placé devant.'; if(w==='é') return '« -é » finit un nom masculin. Regarde le petit mot placé devant.';
    if(w==='té') return '« -té » dit une qualité ou un état, comme la beauté.'.replace('beauté',/beau/.test(x.p)?'gaieté':'beauté'); if(w==='tée') return '« -tée » dit un contenu ou une action, comme la montée.'.replace('montée',/mon___/.test(x.p)?'dictée':'montée'); return 'Très peu de noms finissent par -tié. Celui-ci n’en fait pas partie.'; }
  const M=['ment','ement','ément','emment','amment','ament','cation','tion','sion','ssion'];
  if(/ment$|ament/.test(r)&&/ment$/.test(w)){
    if(w==='amment') return '« -amment » vient d’un adjectif en -ant. Cherche l’adjectif.'; if(w==='emment') return '« -emment » vient d’un adjectif en -ent. Cherche l’adjectif.';
    if(/[ae]mment$/.test(r)) return 'Cherche l’adjectif : il finit par -ant ou par -ent.';
    if(sansAcc(r)===sansAcc(w)&&r!=='ément') return 'Les lettres sont justes. Regarde bien les accents.';
    if(!v.av) return '';
    if(r==='ément'||r==='ement') return 'Attention : cet adverbe est une exception.'; if(w==='ément') return 'Seuls quelques adverbes finissent par -ément.';
    return /e$/.test(v.av)?'L’adjectif a déjà son e : n’en ajoute pas un autre.':'L’adjectif finit par une voyelle : on n’ajoute pas de e.'; }
  if(/ion$/.test(r)&&/ion$/.test(w)){
    if(w==='ssion') return !V(v.l)?'« ss » s’écrit seulement entre deux voyelles.':r==='sion'?'Avec ss, on lirait « s ». Ici, on lit « z ».':'On lirait bien « s », mais ce nom s’écrit autrement. Pense au verbe.';
    if(w==='sion') return V(v.l)?'Entre deux voyelles, un seul s se lit « z ».':'« -sion » existe après une consonne, mais pas dans ce nom. Pense au verbe.';
    return r==='cation'?'Il manque un morceau. Pense au verbe de la famille.':'C’est la fin la plus fréquente, mais pas ici. Pense au verbe.'; }
  const U=['eur','eure','œur','eu','œu','euse','trice']; if(U.includes(r)&&U.includes(w)){
    if(/œ/.test(w)) return 'Très peu de mots s’écrivent avec œ. Celui-ci n’en fait pas partie.'; if(/œ/.test(r)) return 'Ce mot est à mémoriser : son écriture est rare.';
    if(w==='trice') return '« -trice » vient d’un masculin en -teur, comme « acteur ». Cherche le masculin.'.replace('acteur',/ac___/.test(x.p)?'directeur':'acteur'); if(w==='euse') return r==='trice'?'Cherche le masculin : il finit par -teur.':'« -euse » nomme une femme. Ce n’est pas le cas ici.';
    if(w==='eure') return /euse|trice/.test(r)?'Ce féminin est rare. Cherche le masculin.':'Un nom en « eur » finit le plus souvent sans e.'; return /euse|trice/.test(r)?'« -eur » finit le mot au masculin. Ici, c’est une femme.':'Ce mot est une exception, ou un adjectif au féminin.'; }
  if(w.length===1&&r===w+w){ if(/^a$/.test(v.av)) return 'Le mot commence par a- : relis la règle.'; if(/^(e|o|co)$/.test(v.av)) return `Le mot commence par ${v.av==='co'?'com-, col- ou cor-':v.av+'-'} : relis la règle.`; if(v.av==='i') return 'Enlève le préfixe : par quelle lettre commence le mot ?'; return 'Une seule consonne ne suffit pas. Pense à un mot de la même famille.'; }
  if(r.length===1&&w===r+r){ if(v.s&&!V(v.s)) return 'On ne double pas une consonne devant une autre consonne.'; return v.av==='i'?'Enlève le préfixe : le mot commence par une voyelle.':/^(a|e|o|co)$/.test(v.av)?'Attention : ce mot est une exception.':'Ici, la consonne ne se double pas. Pense à un mot de la même famille.'; }
  return ''; }
/* mots sans famille qui aide, ou dont la famille montre une autre lettre (jus, juteux) */
const MUETTE_SANS={};
'sirop corps temps toujours jamais dehors dedans souvent beaucoup trop velours jus printemps longtemps puits poids pois fois mois alors ailleurs moins plus sous dessous dessus vers très après près tabac cauchemar quand autant avant devant pendant maintenant comment dont tant volontiers parfois autrefois quelquefois sans gars remords hareng'.split(' ').forEach(m=>MUETTE_SANS[m]=1);
/* réponses mal écrites des exercices : on ne les cite jamais */
const MAL=new Set(MAL_TXT.split(' '));
/* « Pourquoi j'écris… ? » : la raison choisie est comparée à la lettre qui suit vraiment */
function raisonOrtho(x){
  const {w,r,ask}=x, P0=bas(net(x.p).trim()||cite(ask)), g=((ask||'').match(/j’écris (\S+) dans/)||[])[1], v=g?suite(x.p,g):null, S=v?q(v):'';
  const aprec=/^(?:Après|La lettre qui suit)/.test(w);
  if(/^On écrit toujours/.test(w)) return /^[gcçq]|^[mn]$/.test(g||'')?'Pas toujours : cela dépend de la lettre qui suit.':/^s/.test(g||'')?'Pas toujours : cela dépend des lettres autour.':'Pas toujours : d’autres mots s’écrivent autrement.';
  if(/^La lettre qui suit|^Après le [mn], il y a/.test(w)&&S) return petit(x)?`Regarde après le ${g} : c’est ${S}.`:`La lettre qui suit le ${g} est ${S}. Relis la règle.`;
  if(/ne change-t-il jamais/.test(ask)&&/^C’est un nom/.test(w)) return 'Ce mot n’est pas un nom : il ne dit pas une chose ou une personne.';
  if(/écrit avec œu/.test(w)) return 'Regarde le mot : il n’a pas de œ.';
  if(/^C’est un verbe/.test(w)&&/(er|ir|re)$/.test(P0)&&!/^(un|une|le|la|les|l’|des|du) ?/.test(P0)) return 'C’est vrai, mais cela n’explique pas la lettre. Regarde le mot de plus près.';
  if(/^C’est un nom\.$/.test(w)) return 'Cela n’explique pas la lettre. Regarde le mot de plus près.';
  if(/^(?:Après|Après le [cg]), il y a (?:un|une) /.test(w)&&g){ if(v===null) return ''; if(!v) return 'Regarde bien : le mot est fini, aucune lettre ne suit.';
    const doux=/un e|un i|un é/.test(w.split(':')[0]), dur=/un a|un o|un u/.test(w.split(':')[0]), cons=/consonne/.test(w.split(':')[0]); const vrai=doux&&DOUX(v)||dur&&DUR(v)||cons&&!V(v);
    if(/voyelle/.test(w)) return ''; if(vrai) return 'La lettre qui suit est bien là, mais ce n’est pas la raison ici.'; return petit(x)?`Regarde après « ${g} » : c’est ${S}.`:`Après « ${g} », la lettre est ${S}. Relis la raison choisie.`; }
  if(/^Le s est au début/.test(w)) return 'Regarde la place de la lettre : elle n’est pas au début du mot.';
  if(/^Le s est à côté d’une consonne/.test(w)) return g&&!g.includes('s')?'Regarde bien : cette lettre n’est pas un s.':'Regarde les deux lettres voisines : ce sont deux voyelles.';
  if(/^ss est entre/.test(w)) return 'Regarde bien le mot : il n’y a pas de ss.';
  if(/autre langue/.test(w)) return 'Non : ici, la lettre qui suit suffit pour expliquer.'.replace('Non : i','I');
  if(/mot fréquent|mot à mémoriser/.test(w)&&/^Après|Parce qu|C’est un|Un nom|J’entends/.test(r)) return 'Ici, il y a une règle : regarde le mot de plus près.';
  if(/^C’est une exception/.test(w)) return 'Non, ce mot suit la règle.'.replace('Non, ce','Ce');
  if(/^C’est un nom féminin/.test(w)) return /masculin/.test(r)?'Regarde le petit mot placé devant : il n’est pas féminin.':'C’est vrai, mais regarde aussi ce que dit le nom.';
  if(/^C’est un nom masculin/.test(w)) return 'Regarde le petit mot placé devant : il n’est pas masculin.';
  if(/^C’est une qualité/.test(w)) return 'Ce nom ne dit pas comment est quelqu’un ou quelque chose.'; if(/^C’est un contenu/.test(w)) return 'Ce nom ne dit ni ce qui est dedans, ni une action.';
  if(/^Le mot commence par (\S+)/.test(w)){ return 'Regarde le début du mot : il ne commence pas ainsi, ou la consonne reste seule.'; }
  if(/^Un mot de la même famille a/.test(w)) return /commence par|devient/.test(r)?'Ce n’est pas la famille qui l’explique. Regarde le début du mot.':'Cherche dans sa famille : tu ne trouveras pas de consonne doublée.';
  if(/^C’est un adjectif au féminin/.test(w)) return 'Ce mot n’est pas un adjectif : il ne dit pas comment est le nom.'; if(/écrit avec œu/.test(w)) return 'Regarde le mot : il n’a pas de œ.'; if(/^Un nom en « eur »/.test(w)) return 'Regarde la fin du mot : ce n’est pas -eur.';
  if(/^Le masculin finit par -eur/.test(w)) return 'Cherche le masculin : relis bien ses dernières lettres.'; if(/^Le masculin finit par -teur/.test(w)) return 'Regarde la fin du mot : ce n’est pas -trice.'; if(/^C’est un verbe/.test(w)) return 'Ce mot ne se conjugue pas : ce n’est pas un verbe.'; if(/^Il vient d’un verbe/.test(w)) return 'Aucun verbe de sa famille ne lui donne cette fin.';
  if(/^Après une consonne : ille/.test(w)) return 'Regarde la lettre juste avant : c’est une voyelle.'; if(/^Après une voyelle, au milieu/.test(w)) return 'Regarde la lettre juste avant et la place dans le mot.'; if(/^C’est la fin d’un nom masculin/.test(w)) return 'Regarde bien : ce n’est pas la fin d’un nom masculin.'; if(/^Le y vaut deux i/.test(w)) return 'Regarde bien : il n’y a pas de y dans ce mot.'; if(/^Il n’y a pas de voyelle juste après/.test(w)) return 'Regarde la lettre qui suit : c’est une voyelle.'; if(/^Après, il y a une voyelle : oy/.test(w)) return 'Regarde la lettre qui suit : ce n’est pas une voyelle.';
  if(/^Le féminin de l’adjectif/.test(w)) return 'Cherche l’adjectif : ici, on n’a pas ajouté un e pour le féminin.'; if(/^L’adjectif finit par une voyelle/.test(w)) return /déjà par e/.test(r)?'C’est presque cela : dis plus précisément sa dernière lettre.':/^(intens|immens|commod|aveugl)ément/.test(String(x.p||''))?'Avec cette règle, le e de l’adjectif ne changerait pas. Regarde l’accent devant -ment.':'Cherche l’adjectif au masculin : il finit par une consonne.'; if(/^L’adjectif finit déjà par e/.test(w)) return 'Cherche l’adjectif au masculin : il ne finit pas par e.';
  if(/un seul s se lit « z »/.test(w)) return 'Regarde la fin du mot : ce n’est pas -sion.'; if(/écriture la plus fréquente/.test(w)) return 'Regarde la fin du mot : ce n’est pas -tion.'; if(/^ss est|: -ssion/.test(w)) return 'Regarde la fin du mot : ce n’est pas -ssion.';
  if(/^Tous les mots/.test(w)) return /muette|un b|un d|un t|un p|un s/.test(ask+w)?'La lettre muette change d’un mot à l’autre.':'Pas tous : pense à d’autres mots qui finissent pareil.';
  return ''; }
function orthographe(x){
  const {ask,w,r,p}=x, P=bas(net(p)).trim(), W=q(w);
  if(/___/.test(p)){ const bon=m=>m&&m.length<=LONG[x.niv]&&!donne(m,r), m=[trouConnu,lettresFausses,trouLettres].map(f=>f(x)).find(bon); if(m) return m; }
  else { const m=questionsO(x)||raisonFausse(x); if(m) return m; }
  if(/le [gcs] se lit/.test(ask)){ const g=ask.match(/le ([gcs]) se lit/)[1], m=cite(ask)||P, z=bas(m).split(' ').filter(k=>k.includes(g)); if(z.length!==1||z[0].split(g).length!==2) return ''; const i=z[0].indexOf(g), a=z[0][i+1], b=z[0][i-1];
    if(g==='s') return i===0?'Le s est au début du mot.':V(a)&&V(b)?'Le s est seul entre deux voyelles.':'Le s n’est pas seul entre deux voyelles.'; return a?`Après le ${g}, il y a « ${a} ». Relis la règle.`:''; }
  if(/accent sur le e/.test(ask)) return {'l’accent aigu':'L’accent aigu monte, comme dans « bébé ».','l’accent grave':'L’accent grave descend, comme dans « mère ».','l’accent circonflexe':'L’accent circonflexe est un petit chapeau.'}[w]||'';
  if(/e qui a un accent se lit/.test(ask)) return /é/.test(w)?'Regarde bien le dessin de l’accent : il ne monte pas.':'Regarde bien le dessin de l’accent : il monte.';
  if(/^Pourquoi/.test(ask)) return raisonOrtho(x);
  if(/Quelle lettre est muette/.test(ask)) return 'Dis le mot lentement : cette lettre sert à le lire.';
  if(/Par quelle lettre commence/.test(ask)) return sansAcc(w)===sansAcc(r)?'Regarde bien l’accent.':`« ${w} » n’est pas la première lettre.`;
  if(/est bien écrit/.test(ask)||MAL.has(bas(w))) return ecriture(x);
  if(/adjectif (vient|de base)/.test(ask)) return /(té|esse|eur|ment|ance|ence)$/.test(w)?`${W} n’est pas un adjectif.`:/^(lire|sévir|appauvrir|resplendir)$/.test(w)?`${W} est un verbe, pas un adjectif.`:`${W} ne parle pas de la même chose.`;
  if(/est le mot de base/.test(ask)) return P.split(' ').pop()===bas(w)?'C’est le mot entier. Enlève le morceau ajouté.':w.length<5&&/^(ette|eur|re|ier|dé)/.test(w)?`${W} est le morceau ajouté.`:`${W} n’est pas le mot de départ.`;
  if(/Quel mot est invariable/.test(ask)) return `${W} peut changer.`;
  if(/morceau a-t-on ajouté|(fin|début) ajoutée?/.test(ask)) return bas(P).includes(bas(w.replace(/-/g,'')))?'Ces lettres sont déjà dans le mot de départ.':`Le morceau ${W} n’est pas dans ce mot.`;
  if(/^Quel verbe aide/.test(ask)) return `${W} n’est pas de la même famille.`;
  if(/petit mot m’aide/.test(ask)) return bas(P).includes(bas(w))?'':`${W} n’est pas dans ce mot : regarde bien les lettres.`;
  if(/nom de la personne/.test(ask)&&(FORMES[bas(w)]||[]).some(a=>a.p)) return `${W} est le verbe. On cherche le nom d’une personne.`;
  if(/^Quel mot va dans la phrase/.test(ask)&&!/encore|nouveau/.test(P)) return `Relis la phrase avec ${W} : ${petit(x)?'est-ce que cela va ?':'le sens va-t-il bien ?'}`;
  if(/finit avec les mêmes lettres/.test(ask)) return 'Compare la fin des deux mots : elle est différente.';
  if(/est épelé/.test(ask)){ const L=P.split(/,\s*/), i=[...bas(w)].findIndex((c,k)=>c!==L[k]); return i>=0&&L[i]?`Regarde la lettre numéro ${i+1} : ce n’est pas la même.`:'Compte les lettres du mot.'; }
  if(/peut-il changer/.test(ask)) return /^Oui/.test(w)?'Essaie au pluriel ou au féminin : il reste toujours pareil.':'Essaie au pluriel ou au féminin : il change.';
  if(/dit-il où, quand ou combien/.test(ask)) return {où:'« Où » demande un lieu. Ce mot ne dit pas un lieu.',quand:'« Quand » demande un moment. Ce mot ne dit pas un moment.',combien:'« Combien » demande une quantité. Ce mot n’en dit pas une.'}[w]||'';
  if(/Combien de lettres/.test(ask)) return /œ/.test(P+ask)?'Compte encore : o et e collés comptent pour une seule lettre.':'Compte encore les lettres, une par une.';
  if(/Combien y a-t-il de/.test(ask)) return 'Compte encore, en regardant lettre par lettre.';
  if(/De quel (verbe|mot) vient/.test(ask)) return RegExp.$1==='verbe'?`Celui qui fait cela ne va pas ${bas(w)} : ce n’est pas la même famille.`.slice(0,0)||`${W} ne parle pas de la même action.`:`${W} ressemble, mais il ne parle pas de la même chose.`;
  if(/mot de la même famille m’aide|quel verbe m’aide/i.test(ask)) return `${W} n’est pas de la même famille : le sens est différent.`;
  if(/nom de la personne/.test(ask)){ const a=FORMES[bas(w)]||[]; return a.some(z=>z.t==='I')||/(er|ir|re)$/.test(w)?`${W} est le verbe. On cherche le nom d’une personne.`:/e$/.test(w)?`${W} dit l’action. On cherche le nom d’une personne.`:''; }
  if(/« de nouveau »|encore une fois/.test(ask+P)&&/___/.test(p)){ return bas(r).endsWith(bas(w))?`Avec ${W}, on ne sait pas que c’est encore une fois.`:/^d[ée]/.test(w)&&/^r/.test(r)?`${W} dit le contraire, pas « encore une fois ».`:`${W} n’a pas le sens de « encore une fois ».`; }
  if(/dit le contraire/.test(ask)) return bas(r).endsWith(bas(w))?`${W}, c’est la même action. On cherche le contraire.`:/^r/.test(w)?`${W} veut dire « encore une fois ».`:`${W} n’est pas le contraire.`;
  if(/veut dire « petit »|mot va bien/.test(ask)&&/ette/.test(r)) return bas(w).endsWith('ette')?'Cette chose-là est un autre objet.':`${W} ne dit pas que c’est petit.`;
  if(/mot est caché/.test(ask)) return bas(P||cite(ask)).includes(bas(w))?'':`${W} n’est pas dans le mot : regarde bien les lettres.`;
  { const z=seLit(x); if(z) return z; }
  if(/n’entends? pas|lettre muette manque|^Que faut-il écrire à la fin/.test(ask)&&/___/.test(p)) return 'Ce mot est à mémoriser : cette lettre n’est pas la bonne.';
  if(/^Que faut-il écrire|quelle lettre manque/i.test(ask)&&/___/.test(p)) return petit(x)?'Dis le mot avec ces lettres : ce n’est pas le bon mot.':'Lis le mot avec ces lettres : on ne reconnaît pas le bon mot.';
  return ''; }
