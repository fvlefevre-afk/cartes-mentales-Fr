/* ---- compléments (25/12/2026) : questions « Pourquoi ? » et écrans particuliers. Appelés quand les règles précédentes ne disent rien. ---- */
const FIN_DE={'-e':'je, il, elle ou on','-es':'tu','-ons':'nous','-ez':'vous','-ent':'ils ou elles'};
const estConj=m=>(FORMES[bas(m)]||[]).some(a=>a.p);
const TROP=x=>x.niv==='CP'?(/jamais/.test(x.w)?'Si, parfois : pense à d’autres mots.':'Pas toujours : pense à d’autres mots.'):/jamais/.test(x.w)?'« Jamais » est trop fort : pense à d’autres mots.':'« Toujours » est trop fort : pense à d’autres mots.';
/* genre et nombre d'un groupe, lus sur son déterminant ('' = on ne sait pas) */
function gnDet(g){ const d=bas(g).split(/[ ’]/)[0]; return {n:/^(les|des|mes|tes|ses|nos|vos|leurs|ces|deux|trois|plusieurs)$/.test(d)?'p':/^(le|la|l|un|une|mon|ma|ton|ta|son|sa|ce|cet|cette|notre|votre|leur)$/.test(d)?'s':'', g:/^(la|une|ma|ta|sa|cette)$/.test(d)?'f':/^(le|un|ce)$/.test(d)?'m':''}; }
function pronomGroupe(p,w){ const P=bas(p), n=/^(ils|elles)$/.test(P)?'p':/^(il|elle)$/.test(P)?'s':'', g=/^elles?$/.test(P)?'f':'m', k=gnDet(w); if(!n||!k.n) return '';
  if(k.n!==n) return n==='p'?`${q(w)} : il n’y en a pas plusieurs. Relis le pronom.`:`${q(w)} : il y en a plusieurs. Relis le pronom.`;
  if(k.g&&k.g!==g) return `${q(w)} est ${k.g==='f'?'féminin':'masculin'}. Relis le pronom.`; return ''; }
const VRAIMAIS=s=>'C’est peut-être vrai, mais '+s;
/* « Pourquoi ? » en conjugaison */
function pourquoiC(x){
  const {w,r,id,titre}=x, P=net(x.p), M=cite(w), sujet=w.match(/^(.+), c’est (je|tu|il|elle|nous|vous|ils|elles)\.$/);
  if(sujet) return {je:'« Je », c’est moi qui parle.',tu:'« Tu », c’est la personne à qui je parle.',nous:'« Nous », c’est moi avec d’autres.',vous:'« Vous », c’est toi avec d’autres.',il:'« Il », c’est pour un seul.',elle:'« Elle », c’est pour une seule.',ils:'« Ils », c’est pour plusieurs.',elles:'« Elles », c’est pour plusieurs.'}[sujet[2]];
  if(/^C’est le verbe (être|avoir)\.$/.test(w)) return 'Essaie avec « nous » : dis-tu « nous sommes » ou « nous avons » ?';
  if(/^C’est le mot/.test(w)) return 'Ce n’est pas un petit mot : c’est un verbe.';
  if(/^« \S+ » va avec (tu|il)/.test(w)&&id==='C1-CP') return `Avec « ${RegExp.$1} », on dit autrement.`;
  if(titre==='Je trouve l’infinitif') return /est l’infinitif/.test(w)?`On ne met pas ${q(M)} après « il faut ».`:/finit par/.test(w)?`Relis les dernières lettres de ${q(M)}.`:/forme conjuguée/.test(w)?'L’infinitif, c’est le nom du verbe : il n’est pas conjugué.':'';
  if(titre==='Radical et terminaison'||titre==='Je trouve le radical') return /est la terminaison/.test(w)?'La terminaison est à la fin du verbe.':/vient de l’infinitif|est l’infinitif/.test(w)?'L’infinitif de ce verbe finit par -er.':/change avec/.test(w)?'Compare avec une autre personne : ce morceau ne change pas.':'';
  if(titre==='Quel temps ?'){ const t=(w.match(/terminaison -(\S+)/)||[])[1], v=(P.split(/[.!?]/)[0].split(' ').pop()||''); return !t?'':v.endsWith(t)?'Regarde aussi les lettres placées juste avant.':'Regarde la fin du verbe : cette terminaison n’y est pas.'; }
  if(titre==='Je trouve la terminaison'){ const t=(w.match(/est (-\S+?)\.?$/)||[])[1]; return FIN_DE[t]?`« ${t} », c’est avec ${FIN_DE[t]}.`:''; }
  if(titre==='Le groupe du verbe') return /finit par/.test(w)?'Relis les dernières lettres de l’infinitif.':/irrégulier/.test(w)?'Ce verbe garde le même radical : il est régulier.':/comme (chanter|parler|jouer|aller)/.test(w)?'Essaie avec « je » et « nous » : il ne suit pas ce modèle.':'';
  if(titre==='Conjugué ou à l’infinitif ?') return /va avec/.test(w)?`${q(M)} ne change pas avec la personne.`:/finit par/.test(w)?`Relis les dernières lettres de ${q(M)}.`:/est court/.test(w)?'La longueur du mot ne dit pas s’il est conjugué.':'La place du mot ne dit pas s’il est conjugué.';
  if(id==='C306'){ if(/^-iss-/.test(w)) return /personne/.test(w)?'La marque de personne est tout à la fin du verbe.':'On trouve -iss- à plusieurs temps : ce n’est pas une marque de temps.';
    if(/^On ajoute -iss-/.test(w)) return 'Pas à tous : pense à « partir » ou à « dormir ».'; if(/3e groupe/.test(w)) return 'Avec « nous », ce verbe prend -iss-. Quel est son groupe ?'; if(/1er groupe/.test(w)) return 'Son infinitif ne finit pas par -er.';
    if(/^Je vois la marque/.test(w)) return 'Relis le verbe : cette marque n’y est pas.'; if(/^-ir marque/.test(w)) return 'Les lettres -ir viennent de l’infinitif. Cherche la marque de temps.';
    if(titre==='Je trouve le temps') return 'Cette terminaison change avec la personne : elle ne dit pas le temps.';
    if(/radical/.test(w)) return 'Le radical est au début : c’est lui qui donne le sens du verbe.'; if(/marque de personne/.test(w)) return 'La marque de personne est tout à la fin du verbe.'; if(/marque de temps/.test(w)) return 'Ces lettres changent avec la personne, pas avec le temps.'; if(/futur/.test(w)) return 'Au futur, on voit la lettre r avant la fin du verbe.'; if(/imparfait/.test(w)) return 'Ce ne sont pas les lettres de l’imparfait.'; }
  if(/toujours|jamais|seulement/.test(w)) return /seulement/.test(w)?'Essaie avec d’autres personnes ou d’autres temps : ce n’est pas le seul cas.':/jamais/.test(w)?'« Jamais » est trop fort : pense aux autres formes du verbe.':'« Toujours » est trop fort : pense aux autres formes du verbe.';
  if(/marque (le|la|l’)/.test(w)) return 'Cette lettre ne marque ni le temps ni la personne. Regarde ce qui la suit.';
  if(/vient de (irriter|sauter|tendre|fermer)/.test(w)) return 'Ces deux verbes se ressemblent, mais n’ont pas le même sens.'; if(/^L’infinitif vient/.test(w)) return 'L’infinitif ne dépend pas de la personne.'; if(/faute de frappe/.test(w)) return 'Cette forme est bien écrite. Cherche d’où vient chaque lettre.';
  if(/1er groupe/.test(w)) return /^aller/.test(w)?'Il finit par -er, mais il ne se conjugue pas comme « chanter ».':'Son infinitif ne finit pas par -er.'; if(/2e groupe/.test(w)) return 'Avec « nous », on n’entend pas -iss- : ce verbe n’est pas du 2e groupe.'.replace('on n’entend pas -iss-','il n’y a pas -iss-');
  if(/on garde l’infinitif/.test(w)) return 'Regarde le début du verbe : tu n’y retrouves pas l’infinitif.'; if(/on part de/.test(w)) return 'Compare les débuts de ces deux formes : ils sont différents.';
  if(/^L’auxiliaire est/.test(w)) return 'Regarde bien l’auxiliaire : il n’est pas à ce temps.'; if(/^(Le participe|\S+ est à l’infinitif|(pris|vu|venues) est)/.test(w)) return 'Le participe passé ne donne pas le temps. Regarde l’auxiliaire.';
  const t=w.match(/^\S+ est (?:au|à l’)(présent|imparfait|futur)\.$/); if(t) return `Regarde la terminaison : ce n’est pas celle ${t[1]==='imparfait'?'de l’imparfait':'du '+t[1]}.`;
  if(/^À quel temps/.test(x.ask)) return 'Relis la fin du verbe et son sens : ce n’est pas ce temps.';
  return ''; }
function complementsC(x){
  const {w,r,id,titre,ask}=x, W=q(w); if(/^Pourquoi/.test(ask)||/^À quel temps/.test(ask)) return pourquoiC(x);
  if(w==='le passé simple'&&r==='l’imparfait') return 'Regarde la fin du verbe : ce n’est pas une terminaison du passé simple.';
  if(titre==='Conjugué ou à l’infinitif ?') return w==='conjugué'?`${q(cite(ask))} ne change pas avec la personne.`:w==='à l’infinitif'?`${q(cite(ask))} change avec la personne.`:'';
  if(/terminaison du verbe/.test(ask)&&FIN_DE[w]) return `« ${w} », c’est avec ${FIN_DE[w]}.`;
  if(/marque de quelle personne/.test(ask)) return `Conjugue un verbe avec ${W} : il ne finit pas ainsi.`;
  if(/porte la marque du futur/.test(ask)) return 'Au futur, on voit la lettre r avant la fin du verbe. Ici, elle manque.'.replace(' Ici, elle manque.',/r(ons|ez|a|as|ai|ont)$/.test(w)?'':' Ici, elle manque.');
  if(titre==='Les verbes en -cer et en -ger') return 'Regarde la lettre qui suit le c ou le g : la prononciation doit rester la même.';
  if(titre==='Les verbes en -eler et en -eter'||/^Des radicaux qui changent/.test(titre)&&/tt|ll|[èeé][tl]/.test(w)) return 'Regarde la fin du verbe : y a-t-il un e muet juste après la consonne ?';
  if(titre==='Les verbes en -yer') return /^env/.test(r)?'Au futur, ce verbe change de radical : il est irrégulier.':'Regarde la lettre qui suit : le y change devant un e muet.';
  if(titre==='Passé composé et plus-que-parfait'){ const [a,...b]=w.split(' '), [c,...d]=r.split(' '), av=/^(ai|as|a|avons|avez|ont|avais|avait|avions|aviez|avaient)$/, et=/^(suis|es|est|sommes|êtes|sont|étais|était|étions|étiez|étaient)$/; if(av.test(a)&&et.test(c)) return 'Ce verbe se conjugue avec l’autre auxiliaire : dis-le avec « je ».'; if(et.test(a)&&av.test(c)) return 'Ce verbe ne se conjugue pas avec « être ».'; if(a===c&&b.join()!==d.join()) return 'L’auxiliaire est juste. Regarde bien la fin du participe passé.'; if(b.join()===d.join()) return 'Le participe passé est juste. Regarde le temps de l’auxiliaire.'; return ''; }
  if(/passé simple/i.test(titre+ask)){ if(/^e[uû]/.test(w)&&/^f/.test(r)) return `${W} vient du verbe avoir.`; if(/^f[uû]/.test(w)&&!/^f[uû]/.test(r)) return `${W} vient du verbe être.`; }
  return ''; }
/* ---- grammaire ---- */
function pourquoiG(x){
  const {w,r,id,titre}=x, M=cite(w), m=q(M);
  if(id==='G207-CM2') return /infinitif/.test(w)?'Un infinitif ne compte pas : on compte seulement les verbes conjugués.':/deux verbes\.$/.test(w)?'Regarde bien ces deux verbes : l’un des deux est à l’infinitif.':'On ne compte ni les mots, ni les noms, ni les virgules : on compte les verbes conjugués.';
  const g=w.match(/(masculin|féminin)/), gr=r.match(/(masculin|féminin)/), n=/plusieurs|pluriel/.test(w), nr=/plusieurs|pluriel/.test(r);
  if(/^(masculin|féminin), |^plusieurs$/.test(w)){ if(/voyelle/.test(r)) return ''; if(n!==nr) return nr?'Regarde le petit mot : il n’y en a pas un seul.'.replace('un seul',/féminin/.test(w)?'une seule':'un seul'):'Regarde le petit mot : il n’y en a pas plusieurs.'; return g&&gr&&g[1]!==gr[1]?(/ et /.test(x.p)?'Dans ce groupe, il y a aussi un masculin.':'Cherche si le nom va avec « un » ou avec « une ».'):''; }
  if(/^Parce que/.test(w)){ const N=cite(r); if(/est un adjectif/.test(w)) return `${m} est un déterminant, pas un adjectif.`; if(M!==N) return `L’adjectif ne s’accorde pas avec ${m}.`; if(n!==nr) return `Relis le groupe : ${m} n’est pas au ${n?'pluriel':'singulier'}.`; return `Essaie « un » ou « une » devant ${m} : ce nom n’est pas ${g?g[1]:''}.`; }
  if(/^Le verbe commence par/.test(w)) return 'Regarde bien la première lettre du verbe.';
  if(/^parce qu’il y a/.test(w)) return 'Relis la phrase : compte bien de qui on parle.'; if(/^pour (parler|dire)/.test(w)) return 'Le pronom ne parle pas de cela. Cherche qui il remplace.';
  if(id==='G304-CE1'&&!M) return /verbe/.test(w)?'Aucun mot de ce groupe ne dit une action.':'Ce mot dit une action.';
  if(id==='G304-CE1') return /est un nom/.test(w)?`${m} dit une action : ce n’est pas un nom.`:/est un adjectif/.test(w)?`${m} ne dit pas comment est le nom.`:/Il y a un verbe/.test(w)?'Aucun mot de ce groupe ne dit une action.':'Ce mot dit une action.';
  if(titre==='Sujet ou complément ?'||titre==='COD ou COI ?'){ if(/s’accorde avec/.test(w)) return `Regarde la terminaison du verbe : ce n’est pas ${m} qui le commande.`; if(/déterminant|article/.test(w)) return `Ici, ${m} remplace un groupe : c’est un pronom.`; return VRAIMAIS(titre==='COD ou COI ?'?'cela ne dit pas s’il y a « à » devant le complément.':'cela ne dit pas qui fait l’action.'); }
  if(/COD|COI|sujet|complément/.test(w)&&/^G(406|506)/.test(id)){ if(/pronom sujet/.test(w)) return 'Ce pronom ne commande pas le verbe : ce n’est pas le sujet.'; const quoi=m&&M?m:'Ce groupe'; if(/sujet/.test(r)&&(!M||r.includes(M))) return `${quoi} commande le verbe : ce n’est pas un complément.`; if(/sujet/.test(w)) return `${quoi} ne commande pas le verbe.`; if(/COD/.test(w)) return 'Relis la phrase de départ : « à », « au » ou « aux » est placé avant ce groupe.'; if(/COI/.test(w)) return 'Relis la phrase de départ : il n’y a pas « à » avant ce groupe.'; if(/est complément/.test(w)) return `${quoi} commande le verbe : ce n’est pas un complément.`; }
  if(/ est (au pluriel|féminin)$/.test(w)) return 'Regarde le petit mot placé devant ce nom : ce n’est pas cela.';
  return ''; }
function complementsG(x){
  const {w,r,id,titre,ask}=x, W=q(w), P=net(x.p), pt=petit(x), B=bas(w);
  if(/^Pourquoi/.test(ask)||/^(masculin|féminin), /.test(w)) return pourquoiG(x);
  if(/^(J’enrichis le GN|J’ajoute un adjectif)$/.test(titre)&&/djectif/.test(ask)) return B.slice(0,4)===bas(r).slice(0,4)?'':/ment$/.test(B)?`${W} dit comment on fait une action, pas comment est le nom.`:`${W} ne dit pas comment est le nom.`;
  if(/remplace les (deux )?groupes/.test(ask)){ const a=w.replace(/[.!]$/,'').split(/[ ’]/), b=r.replace(/[.!]$/,'').split(/[ ’]/); return a[0]!==b[0]?`« ${a[0]} » ne va pas avec le sujet. Est-il masculin, féminin, singulier ou pluriel ?`:a.length===b.length&&a[1]!==b[1]&&a[1]!=='l'?`« ${a[1]} » ne remplace pas bien le complément. Relis le groupe remplacé.`:'Relis le complément : ce n’est pas le bon pronom, ou il est mal placé.'; }
  if(titre==='Je remplace le pronom par un groupe') return pronomGroupe(P.split(/[ ’]/)[0],w)||(/peut remplacer/.test(ask)?`Regarde si ${W} est masculin ou féminin.`:'');
  if(id==='G11-CE1'&&/, c’est…$/.test(ask)) return pronomGroupe(cite(ask),w)||`Relis la phrase avec ${W} : est-ce que cela va ?`;
  if(titre==='Je retrouve qui c’est') return `Relis la phrase avec ${W} à la place du pronom : cela ne va pas.`;
  if(/^Lequel est du 2e groupe/.test(ask)) return `Essaie avec « nous » : ${W} ne prend pas -iss-.`; if(/n’est PAS du 2e/.test(ask)) return `Essaie avec « nous » : ${W} prend bien -iss-.`; if(titre==='Pas tous les verbes en -ir'&&/^Avec/.test(ask)) return /iss/.test(w)&&!/iss/.test(r)?'Ce verbe n’est pas du 2e groupe : il ne prend pas -iss-.':/iss/.test(r)&&!/iss/.test(w)?'Ce verbe est du 2e groupe : il manque -iss-.':'';
  if(/^Le radical de/.test(ask)) return w.startsWith(r)?'Il reste un morceau de la terminaison. Enlève tout ce qui change.':r.startsWith(w)?'Tu as trop enlevé : garde tout ce qui ne change pas.':'';
  if(/ne change pas au (pluriel|féminin)/.test(ask)) return `${W} change au ${RegExp.$1}.`;
  if(/bon signe/.test(ask)){ if(w==='.') return 'Le point termine une phrase. Ici, la phrase continue.'; if(w===','&&r===':') return 'La virgule fait une petite pause. Elle n’annonce pas les paroles.'; if(w===':'&&/:\s*___/.test(P)) return 'Les deux-points sont déjà là. Il manque un autre signe.'; return ''; }
  if(/^Qui parle/.test(ask)) return w==='personne'?'Quelqu’un dit ces paroles : cherche qui.':`${W} ne dit pas ces paroles.`;
  if(/^Quel est le groupe sujet/.test(ask)) return estConj(w)?`${W} est le verbe. On cherche qui fait l’action.`:w.includes(r)?'Ce groupe est trop long : il contient aussi le verbe.':bas(r).includes(B)?'Il manque un morceau du groupe.':`Ce n’est pas ${W} qui fait l’action.`;
  if(/^Qui suis-je/.test(ask)){ const a=(P.match(/(\S+?)\.?$/)||[])[1]; return a?`Regarde la fin de ${q(a)} : ${W} ne va pas avec ce mot.`:''; }
  if(/^Quel (nom|mot) va dans le groupe/.test(ask)) return `${W} ne va pas avec les autres mots du groupe.`;
  if(/^Je forme l’adverbe/.test(ask)) return /ment$/.test(w)?'':estAdjProche(w,P)?`${W} est un adjectif. Il manque la fin de l’adverbe.`:'';
  if(/dit que c’est (féminin|masculin)/.test(ask)) return `Ce n’est pas ${W} qui le dit. Regarde le mot placé devant le nom.`;
  if(/^Quel groupe est au (féminin|masculin)/.test(ask)){ const k=gnDet(w); return k.g?`« ${bas(w).split(' ')[0]} » va avec un nom ${k.g==='f'?'féminin':'masculin'}.`:''; }
  if(/^Combien y en a-t-il|^Que dit le petit mot/.test(ask)) return 'Regarde bien le petit mot placé devant le nom.';
  if(/^Quel mot est le nom/.test(ask)) return gnDet(w).n?`${W} est un petit mot placé devant.`:`${W} dit comment est la chose ou l’animal.`; if(/^Quel mot est le petit mot/.test(ask)) return `${W} n’est pas le petit mot placé devant.`;
  if(/^Complète la question/.test(ask)) return w==='-t-'?'On ajoute un t seulement entre deux voyelles.':w==='-'?'Il y a une voyelle de chaque côté : relis la règle.':'';
  if(/que des mots invariables/.test(ask)) return 'Dans cette liste, un mot peut changer au pluriel.'; if(/ne prend jamais de s/.test(ask)) return `${W} peut prendre un s au pluriel.`;
  if(/^Que manque-t-il/.test(ask)) return w==='rien'?'Regarde bien le début et la fin de la phrase.':/majuscule/.test(w)?'Regarde la première lettre : la majuscule est là.':/point/.test(w)?'Regarde la fin de la phrase : le point est là.':'';
  if(/^Comment se forme ce féminin/.test(ask)){ if(/se double/.test(w)) return 'Compare les deux mots : la consonne n’est pas doublée.'; const z=w.match(/^(-\S+) devient/); return z?`Regarde la fin du masculin : ce n’est pas ${z[1]}.`:''; }
  if(/fin de verbe va avec/.test(ask)&&FIN_DE[w]) return `« ${w} », c’est avec ${FIN_DE[w]}.`;
  if(/est un nom propre/.test(ask)) return `${W} n’a pas de majuscule : ce n’est pas un nom propre.`; if(/est un nom commun/.test(ask)) return `${W} a une majuscule : ce n’est pas un nom commun.`;
  if(/Combien y a-t-il de groupes nominaux/.test(ask)) return 'Compte les noms qui ont un déterminant.'; if(/^Par quoi commence/.test(ask)) return 'Regarde bien le premier mot du groupe.'; if(/^Que contient ce groupe/.test(ask)) return 'Nomme les mots un par un, dans l’ordre du groupe.';
  if(titre==='Le rôle de chaque mot'&&w==='un déterminant') return `${q(cite(ask))} n’est pas le petit mot placé devant.`;
  if(/^Quelle phrase est négative/.test(ask)) return 'Cherche les deux mots de la négation : ils ne sont pas dans cette phrase.'; if(/^Quelle phrase est affirmative/.test(ask)) return 'Cette phrase dit non : regarde autour du verbe.';
  if(/mot au féminin/.test(ask)&&!/e$/.test(w)) return `${W} est au masculin.`;
  if(/avec la bonne lettre/.test(ask)&&w===bas(r)&&w!==r) return 'C’est le début de la phrase : que faut-il ?';
  if(titre==='Verbe ou nom ?') return /(^|\s)(un|une|le|la|les|ce|cet|cette|mon|ton|son|des|l’)\s?___/i.test(P)?'Devant, il y a un déterminant : on ne cherche pas un verbe.':estConj(w)&&estConj(r)?'':`Ici, il faut un verbe. ${W} est un nom.`;
  if(titre==='Le sujet est après le verbe') return `${W} va avec un sujet au ${/ent$/.test(w)?'pluriel':'singulier'}. Le sujet est placé après le verbe.`;
  if(/peut-on supprimer/.test(ask)) return `Sans ${W}, la phrase n’est plus complète.`;
  if(/dit à qui est la chose/.test(ask)&&/^c(e|es|et|ette)$/.test(w)) return `${W} montre une chose. On cherche le mot qui dit à qui elle est.`;
  if(/est un complément circonstanciel/.test(ask)) return estConj(w)?`${W} est le verbe.`:`${W} ne dit ni où, ni quand, ni comment.`;
  return ''; }
const estAdjProche=(w,p)=>bas(w).slice(0,2)===bas(p).slice(0,2);
/* ---- orthographe ---- */
function suiteSure(p,g){ return suite(bas(net(p)).replace(/^(un|une|des|le|la|les|il|elle|ils|elles|mon|ma|je|tu) /,''),g); }
function pourquoiO(x){
  const {w,r,ask,id}=x, pt=petit(x), P=bas(net(x.p))||bas(cite(ask));
  if(/^(On n’écrit jamais|On met toujours|On écrit toujours|Le . (?:n’a|fait) (?:jamais|toujours)|Tous les)|toujours|jamais/.test(w)&&!/^Ce mot s’écrit/.test(w)) return TROP(x);
  if(/^Le . se prononce à la fin/.test(w)) return 'Dis le mot : cette lettre ne se prononce pas.';
  if(/on entend le . (dans|à la fin)/i.test(w)) return 'Dis le mot : cette lettre ne se prononce pas.'; if(/^J’entends/.test(w)) return 'Dis le mot à voix haute : ce n’est pas ce que tu entends.';
  const g=((ask||'').match(/j’écris ([mn]) |écrit-il avec ([mn])/)||[]).slice(1).find(Boolean);
  if(/^(La lettre qui suit|Après le [mn], il y a)/.test(w)){ const s=g&&suiteSure(P,g); return s&&!w.includes(' '+s)?(pt?`Regarde après le ${g} : c’est « ${s} ».`:`La lettre qui suit le ${g} est « ${s} ». Relis la règle.`):'Regarde bien quelle lettre vient juste après.'; }
  if(/^Après, il y a une voyelle/.test(w)) return 'Regarde la lettre qui suit : ce n’est pas une voyelle.'; if(/^Après/.test(w)) return 'Regarde bien quelle lettre vient juste après.'; if(/à la fin du mot/.test(w)) return 'Regarde la place de cette lettre dans le mot.';
  if(/accent aigu/.test(w)) return 'Regarde la lettre : elle n’a pas d’accent aigu.'; if(/deux consonnes|une consonne/.test(w)) return 'Regarde les lettres qui suivent : ce n’est pas la bonne raison.';
  if(/^L’adjectif finit par -(ant|ent)/.test(w)) return 'Cherche l’adjectif et regarde comment il finit.';
  if(/est là deux fois/.test(w)) return '';
  if(/^O11/.test(id)) return 'Cela n’explique pas les lettres. Pense au verbe.';
  if(/^O2/.test(id)) return pt?'Cela n’explique pas cette lettre. Cherche dans sa famille.':'Cela n’explique pas la lettre muette. Cherche le féminin ou un mot de la famille.';
  if(/^(C’est|Il y a|Le mot|Parce)/.test(w)) return 'Cela n’explique pas la lettre. Regarde le mot de plus près.';
  return ''; }
function complementsO(x){
  const {w,r,ask,id,titre}=x, W=q(w), pt=petit(x), P=bas(net(x.p)).trim(), v=voisines(x.p);
  if(/^Pourquoi/.test(ask)) return pourquoiO(x);
  if(v){ if(w==='n'&&r==='m') return 'Regarde la lettre qui suit et relis la règle.'; if(w==='m'&&r==='n') return v.s?'Regarde la lettre qui suit et relis la règle.':'« m » va devant b ou p. Ici, le mot est fini.';
    if(w==='eure'&&r==='eur') return 'Le e à la fin est rare dans ces mots.'; if(w==='ill'&&r==='oi') return 'Lis le mot avec ces lettres : on ne le reconnaît pas.';
    if(w==='ss'&&r==='s') return V(v.l)&&V(v.s)?'Avec ss, on ne lit plus « z ».':'« ss » s’écrit seulement entre deux voyelles.'; if(/^[cç]$/.test(w)&&/^ss?$/.test(r)) return pt?'Ce mot s’écrit avec une autre lettre.':'Ce mot s’écrit avec une autre lettre. Pense à sa famille.';
    if(r==='e'&&/^[éèê]$/.test(w)&&v.ap.length===1&&!V(v.ap)) return 'Regarde après le e : une consonne termine le mot.';
    if(/je pense au verbe/.test(ask)) return 'Écris d’abord le verbe : garde les mêmes lettres.'; }
  if(titre==='Je mémorise'&&/^Pour écrire la fin/.test(ask)) return 'Ici, cette aide ne fait pas trouver la lettre.';
  if(/ne s’entend pas|lettre est muette|muette ont-ils/.test(ask)&&/^[a-zà-ÿ]$/.test(w)) return P.includes(w)?'Dis le mot lentement : cette lettre sert à le lire.':'Cette lettre n’est pas dans le mot.';
  if(/se lit|font? le son/.test(ask)&&/^[a-zà-ÿœ]{1,4}$|^[a-z] et [a-z]$|^[a-z](, [a-z])+$/.test(w)){ const L=w.replace(/,? et |, /g,''), R=r.replace(/,? et |, /g,''); return !P.includes(L)?(L.length>1?'Ces lettres ne se suivent pas dans le mot.':'Cette lettre n’est pas dans le mot.'):R.includes(L)?'Il manque une lettre.':L.length>1?'Lis le mot lentement : ces lettres se lisent autrement.':'Lis le mot lentement : cette lettre se lit autrement.'; }
  if(/^Quel accent y a-t-il/.test(ask)) return {'un accent aigu':'L’accent aigu monte, comme dans « bébé ».','un accent grave':'L’accent grave descend, comme dans « mère ».','un accent circonflexe':'L’accent circonflexe est un petit chapeau.'}[w]||'';
  if(/lettres sont collées/.test(ask)) return 'Regarde bien le dessin des lettres collées.';
  if(/^(O11-CE1|O206-CP)$/.test(id)&&/^Que veut dire/.test(ask)) return 'Cherche le mot caché dedans, puis le morceau ajouté.';
  if(/finit par è devant s/.test(ask)) return 'Relis la fin de ce mot : ce n’est pas cela.';
  if(/^Quel mot dit (quand|où|combien)/.test(ask)) return `${W} ne dit pas ${RegExp.$1}.`;
  if(/est là deux fois/.test(ask)) return `${W} est là une seule fois.`; if(/est la dernière lettre/.test(ask)) return `${W} n’est pas à la fin du mot.`; if(/ont-ils à la fin/.test(ask)) return 'Relis la dernière lettre de chaque mot.'; if(/^Quelles? lettres? (sont pareilles|change|est pareille)/.test(ask)) return 'Compare les deux mots lettre par lettre.';
  if(/^Dans ce mot, le s se lit/.test(ask)&&/ss/.test(P)&&(P.match(/s/g)||[]).length===2) return 'Regarde le mot : il y a deux s côte à côte.';
  if(/qu’est-ce que j’ajoute/i.test(ask)) return /début/.test(w)&&/fin/.test(r)||/fin/.test(w)&&/début/.test(r)?'Compare les deux mots : regarde où est le morceau ajouté.':'Compare les deux mots : ce n’est pas ce morceau.'; if(/Quelles lettres a-t-on ajoutées/.test(ask)) return 'Ces lettres sont déjà dans le mot de départ.';
  return ''; }
/* ---- vocabulaire ---- */
const AFFIXES=[[/à nouveau|encore/,'« à nouveau », c’est le sens de re-.'],[/petit/,'« petit », c’est le sens de -ette, comme dans « fillette ».'],[/contraire/,'Le contraire se dit avec in-, im-, dé- ou mal-.'],[/manière/,'La manière se dit avec -ment, comme dans « doucement ».'],[/personne|métier/,'Une personne se dit avec -eur, -ier ou -iste.'],[/qu’on peut|possible/,'Ce qu’on peut faire se dit avec -able ou -ible.']];
const PHRASE_SENS='Relis la phrase avec ce sens : va-t-il bien ici ?';
function pourquoiV(x){
  const {w,r,id,titre,ask}=x, M=cite(w), m=q(M);
  if(titre==='Le lien entre les deux sens') return /sens propre/.test(r)?'':'Cette raison ne dit pas en quoi les deux choses se ressemblent.';
  if(/^on écrit toujours/.test(w)) return 'Pas toujours : regarde la première lettre du mot de départ.'; if(/^le mot est (long|court)/.test(w)) return 'La longueur du mot ne change rien.';
  if(titre==='Les mots repères'||titre==='L’ordre alphabétique') return 'Cela ne suffit pas pour ranger le mot. Compare lettre par lettre.';
  if(titre==='Quel dictionnaire ?') return 'Ce n’est pas à cela que sert cet ouvrage.';
  if(titre==='Le mot à chercher'){ if(/donne (l’imparfait|le pluriel|le féminin)/.test(w)) return 'Le dictionnaire ne range pas les mots sous cette forme.'; if(/vient de « (irriter|fumer)/.test(w)) return 'Ces deux mots se ressemblent, mais ils n’ont pas le même sens.'; if(/est un verbe/.test(w)) return `${m} ne se conjugue pas : ce n’est pas un verbe.`; if(/est un nom/.test(w)) return /^(irons|eurent|fûmes)$/.test(M)?`${m} se conjugue : ce n’est pas un nom.`:`Ici, ${m} dit comment est quelque chose : ce n’est pas un nom.`; if(/est au singulier/.test(w)) return `On dit « des » devant ${m}.`; if(/est un adjectif/.test(w)) return `${m} nomme une chose : ce n’est pas un adjectif.`; return ''; }
  if(titre==='Concret ou abstrait ?') return /abstrait/.test(x.p)?'Ici, ce mot est une image : on parle d’une idée.':'Ici, c’est un vrai objet.';
  if(titre==='Le bon niveau pour la situation') return 'Relis à qui l’on parle : cette raison ne va pas.';
  if(titre==='Familier, courant ou soutenu ?'||titre==='Je trouve le mot soutenu') return /inventé/.test(w)?'Ce mot existe bien : il est dans le dictionnaire.':'Cette raison va avec un autre niveau de langue.';
  if(titre==='Je le dis en langage courant') return /soutenu/.test(w)?`Un mot soutenu se lit dans les livres. ${m} se dit entre copains.`:/mal écrit/.test(w)?`${m} est bien écrit. Demande-toi avec qui on le dit.`:`Ce n’est pas le sens de ${m}.`;
  if(titre==='Le synonyme qui convient') return /est un (nom|verbe)/.test(w)?`${m} dit comment est quelqu’un ou quelque chose : ce n’est pas ${/un nom/.test(w)?'un nom':'un verbe'}.`:`Ce n’est pas le sens de ${m}.`;
  if(titre==='Propre ou figuré ?') return /sens propre/.test(x.p)?'Relis la phrase : tout est possible pour de vrai.':'Demande-toi si la phrase est possible pour de vrai.';
  if(titre==='Ce que veut dire l’expression') return 'Tu prends les mots au pied de la lettre. Cherche ce que dit l’image.';
  if(titre==='Même sens ou pas ?') return 'Vérifie cette raison dans chaque phrase : elle ne va pas.';
  if(/^(Quel sens ici|J’emploie le bon sens|Je choisis le bon sens|Le bon sens|Le sens qui convient|Le même mot, un autre sens)/.test(titre)) return 'Relis la phrase : ce n’est pas de cela qu’elle parle.';
  if(/^(Le mot juste dans la phrase|Les mots des émotions|Les nuances|Le verbe précis)$/.test(titre)) return /C’est un verbe/.test(w)?'':'Ce n’est pas ce que dit ce mot. Relis la phrase.';
  if(titre==='Les mots d’un même univers') return 'Relis cette raison : ce n’est pas vrai.';
  return ''; }
function complementsV(x){
  const {w,r,id,titre,ask}=x, W=q(w), pt=petit(x), P=net(x.p), X=cite(ask), CE=pt?'Relis la phrase avec ce mot : est-ce que cela va ?':'';
  if(/^Pourquoi/.test(ask)||/^(Pourquoi|Relis)/.test(titre)) return pourquoiV(x);
  if(/échelle va du plus/.test(ask)){ const a=w.split(' → '), b=r.split(' → '); return a[0]!==b[0]?`${q(a[0])} ne range pas tous les autres mots.`:'Le premier mot est juste. Regarde l’ordre des deux autres.'; }
  if(/est le plus général/.test(ask)) return `${W} est plus précis qu’un autre mot.`; if(/est le plus précis/.test(ask)) return `${W} peut ranger un autre mot : il est plus général.`;
  if(/à la fois spécifique et générique/.test(ask)){ const k=X.split(' → '); return w===k[0]?`${W} est le plus général : il n’est rangé sous aucun autre.`:w===k[k.length-1]?`${W} est le plus précis : il ne range aucun autre mot.`:''; }
  if(/^Range ces mots dans l’ordre/.test(ask)){ const a=w.split(/,\s*/), b=r.split(/,\s*/), k=a.findIndex((m,i)=>m!==b[i]); return k<0?'':`${q(a[k])} est placé trop tôt. Compare lettre par lettre.`; }
  if(/« \S+ » veut dire…$/.test(ask)&&/latines/.test(titre)) return `${q([...ask.matchAll(/« ([^»]+) »/g)].pop()[1])} ne veut pas dire cela. Pense à un autre mot qui contient ce morceau.`; if(/contient une racine/.test(ask)) return `${W} ne contient pas cette racine.`;
  if(/suffixe exprime|le morceau ajouté « /.test(ask)){ const a=AFFIXES.find(z=>z[0].test(w)); return a&&!a[0].test(r)&&!(/able|ible/.test(a[1])&&/[ai]ble »/.test(ask+q(P)))?a[1]:''; }
  if(/^Dans quel domaine/.test(ask)) return 'On emploie surtout ce mot dans un autre domaine.';
  if(/^De quelle langue|^D’où vient ce mot/.test(ask)) return 'Relis la parenthèse : ce n’est pas cela qui est écrit.'; if(titre==='L’origine du mot'&&/^Que veut dire/.test(ask)) return X?`Relis la parenthèse : cherche ce qui est écrit après ${q(X)}.`:'Relis la parenthèse : la réponse y est écrite.';
  if(/abréviation|cette marque|« \S+\. » veut dire|^Que nous apprend|^Que veut dire « \S+\. »/.test(ask)) return 'Pense à ce que le dictionnaire dit d’un mot : sa nature, son genre, son sens…';
  if(/n’appartient pas à cet univers/.test(ask)) return `${W} va bien avec les autres mots. Cherche celui qui n’y va pas.`; if(/appartient au champ lexical/.test(ask)) return `${W} ne fait pas penser à ce thème.`; if(/quel champ lexical/.test(ask)) return `${q(X.split(',')[0])} ne fait pas penser à ce thème.`;
  if(/plus précis remplace le verbe/.test(ask)) return `Relis la phrase avec ${W} : le sens change.`;
  if(/dit exactement la même chose/.test(ask)) return `Relis la phrase : ${q(w.replace(/\.$/,''))}, ce n’est pas pareil.`;
  if(/^Quelle phrase convient|que dis-tu|que dit-il|que dit-elle|que réponds-tu/i.test(ask)) return pt?'Pense à la personne à qui l’on parle : cette phrase ne va pas.':'Pense à la personne à qui tu parles : cette phrase est trop familière ou trop soignée.';
  if(/Sous quel mot|mot dois-je chercher/.test(ask)) return bas(w).slice(0,3)===bas(r).slice(0,3)||estConj(w)?'Le dictionnaire ne range pas ce mot sous cette forme.':'';
  if(/dans quelle boîte/.test(ask)) return `${q(X)} ne va pas dans la boîte ${W}.`; if(/dans quel thème/.test(ask)) return `Le thème ${W} ne va pas avec ${q(X)}.`; if(/^Quel mot va avec/.test(ask)) return `${W} ne va pas avec ces mots.`;
  if(/homonymes|polysémique/.test(w)&&/homonymes|polysémique/.test(r)) return /polysémique/.test(w)&&/homonymes/.test(r)?'Un mot polysémique est un seul mot avec plusieurs sens proches. Ici, il y a deux mots.':/homonymes/.test(w)&&/polysémique/.test(r)?'Des homonymes sont deux mots différents. Ici, c’est un seul mot.':'';
  if(/nature du mot|» est…$/.test(ask)) return 'Regarde l’abréviation placée après le mot : elle dit sa nature.'; if(/^Combien de sens/.test(ask)) return 'Compte les numéros dans l’article.'; if(/contraire donné/.test(ask)) return 'Cherche le mot écrit après « Contr. ».'; if(/synonyme donné/.test(ask)) return 'Cherche le mot écrit après « Syn. ».';
  if(titre==='Je lis l’article'&&/^Que veut dire ce mot/.test(ask)) return 'Relis l’article : ce n’est pas ce qu’il dit.';
  if(titre==='Un mot caché dans le mot'&&/^Que veut dire/.test(ask)) return 'Cherche le mot caché dedans, puis le sens du morceau ajouté.';
  if(/^Une? petite? .+ :$/.test(ask)) return `${W} ne dit pas que c’est petit.`;
  if(/Où est le morceau ajouté/.test(ask)) return 'Cherche d’abord le mot de départ : le morceau ajouté est de l’autre côté.'; if(/mot de base/.test(ask)) return `${W} n’est pas le mot de départ.`;
  if(/ de nouveau|encore une fois »/.test(ask)) return /^d[ée]/.test(w)&&/^r/.test(r)&&bas(w).slice(2)===bas(r).slice(2)?`${W} dit le contraire, pas « encore une fois ».`:`${W} ne veut pas dire « encore une fois ».`;
  if(/^Quel mot soutenu/.test(ask)) return `${W} ne convient pas : cherche un mot recherché, de même sens.`; if(/est du langage courant/.test(ask)) return `${W} est moins employé tous les jours.`; if(/est du langage soutenu/.test(ask)) return `${W} se dit tous les jours : c’est courant.`;
  if(/^Que veut dire cette expression/.test(ask)) return 'Ce n’est pas ce que dit cette image.';
  if(/^Quelle phrase utilise bien/.test(ask)) return `Dans cette phrase, ${q(X)} ne va pas.`;
  if(/^Quel arbre/.test(ask)) return `${W} ne donne pas ces fruits.`; if(titre==='Une personne ou un arbre ?'&&/^Qui/.test(ask)) return `${W} : ce n’est pas son métier.`;
  if(/point commun/.test(ask)) return 'Cette idée ne va pas avec les deux choses.';
  if(/^Quelle devinette va avec/.test(ask)) return `Cette devinette ne va pas avec ${q(X)}.`;
  if(/^Quelle phrase a les deux mots/.test(ask)){ const m=P.split(' et ').find(z=>!bas(w).includes(bas(z).replace(/s$/,''))); return m?`Il manque le mot ${q(m)}.`:''; }
  if(/^Le contraire de l’adjectif/.test(ask)) return /ment$/.test(w)?`${W} est un adverbe. On cherche un adjectif.`:/^s’|^se /.test(w)?`${W} est un verbe. On cherche un adjectif.`:'';
  if(/^(Lequel|Laquelle) (est|va|a) l[ea] plus/.test(ask)) return `${W} est moins fort qu’un autre mot de la liste.`; if(/^Lequel va le plus/.test(ask)) return `${W} est moins fort qu’un autre mot de la liste.`;
  if(/^Quelle lettre décide/.test(ask)){ const O=['première','deuxième','troisième','quatrième','cinquième'], a=O.findIndex(z=>w.includes(z)), b=O.findIndex(z=>r.includes(z)); return a>=0&&a<b?'À cette place, les trois mots ont encore la même lettre.'.replace('les trois mots','les mots'):''; }
  if(/^Quel mot veut dire presque/.test(ask)) return `${W} n’a pas le même sens.`;
  if(titre==='L’article'&&X) return `Ce n’est pas ce que veut dire ${q(X)}.`;
  if(/veut dire|^Quel sens a|bon sens du mot/.test(ask)&&(P||/ — /.test(ask))&&titre!=='Je définis le mot') return PHRASE_SENS;
  if(/bonne définition/.test(ask)) return `Ce n’est pas la définition de ${q(P)}.`;
  if(titre==='Je choisis le mot') return pt?'Relis la phrase avec cette réponse : est-ce que cela va ?':'';
  return ''; }
const COMPLEMENTS={C:complementsC,G:complementsG,O:complementsO,V:complementsV};
