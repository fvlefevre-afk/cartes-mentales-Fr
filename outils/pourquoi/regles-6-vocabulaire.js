/* ---- vocabulaire ---- */
const LANGUE={familier:'Un mot familier se dit entre copains. Celui-ci peut se dire en classe.',courant:'Un mot courant se dit tous les jours, avec tout le monde. Celui-ci est plus particulier.',soutenu:'Un mot soutenu est rare et recherché. Celui-ci ne l’est pas.'};
const OUVRAGE={'bilingue':'Un dictionnaire bilingue sert à traduire dans une autre langue.','atlas':'Un atlas contient des cartes.','encyclopédie':'Une encyclopédie explique le monde : les animaux, l’histoire, les pays…','synonymes':'Un dictionnaire des synonymes donne des mots de même sens.','de la langue':'Un dictionnaire de la langue donne le sens et l’écriture d’un mot.','grammaire':'Un livre de grammaire donne les règles de la langue.','conjugaison':'Un livre de conjugaison donne les tableaux des verbes.','rimes':'Un dictionnaire de rimes donne des mots qui finissent pareil.'};
const FORMATION={'un mot simple':'Un mot simple ne se découpe pas. Celui-ci peut se découper.','un mot dérivé':'Un mot dérivé a un préfixe ou un suffixe. Cherche bien : ce n’est pas le cas ici.','un mot composé':'Un mot composé est fait de deux mots. Ce n’est pas le cas ici.'};
const LIENS={'des homonymes':'Des homonymes se prononcent pareil. Dis ces deux mots à voix haute.','des synonymes':'Des synonymes ont presque le même sens. Ce n’est pas le cas ici.','des contraires':'Des contraires ont un sens opposé. Ce n’est pas le cas ici.'};
const ORDINAL=['première','deuxième','troisième','quatrième','cinquième','sixième'];
const contenu=s=>(bas(sansAcc(bas(s))).match(/[a-z]{4,}/g)||[]).filter(m=>!/^(avoir|etre|dans|pour|avec|tres|quelqu|quelque|chose|faire|sont|tout|toute|plus|elle|leur|comme|cette|mots?|beaucoup|quand|sans|entre|sous|vers)$/.test(m));
const memeFamille=(a,b)=>{ const x=sansAcc(bas(a)).replace(/^(un|une|le|la|les|l’|s’|se) ?/,''), y=sansAcc(bas(b)).replace(/^(un|une|le|la|les|l’|s’|se) ?/,''); let i=0; while(x[i]&&x[i]===y[i]) i++; return i>=4; };
function vocabulaire(x){
  const {ask,w,r,titre,id}=x, P=net(x.p).trim(), A=ask||'', W=q(w), pt=petit(x), X=cite(A)||cite(P);
  /* ordre alphabétique */
  if(/vient en premier dans le dictionnaire/.test(A)){ let i=0; while(w[i]&&sansAcc(bas(w))[i]===sansAcc(bas(r))[i]) i++; return i===0?`${W} commence par « ${bas(w)[0]} ». ${pt?'Récite l’alphabet.':'Une autre première lettre vient avant dans l’alphabet.'}`:!w[i]?'':`Compare la ${ORDINAL[i]||'suivante'} lettre : dans ${W}, c’est « ${bas(w)[i]} ». Une autre vient avant.`; }
  const suit=A.match(/^Quelle lettre vient juste (après|avant) « (\w) »/); if(suit&&w.length===1){ const ap=w>suit[2]; return ap===(suit[1]==='après')?`« ${w} » est plus loin dans l’alphabet.`.replace('plus loin',ap?'plus loin':'bien plus tôt'):`« ${w} » vient ${ap?'après':'avant'} « ${suit[2]} ».`; }
  if(/première lettre du mot/.test(A)) return `« ${w} » n’est pas au début de ce mot.`;
  if(/^Range dans l’ordre du dictionnaire/.test(A)||/^Range du mot le plus général/.test(A)){ const s=/→/.test(w)?/\s*→\s*/:/,\s*/, a=w.split(s), b=r.split(s), k=a.findIndex((m,i)=>m!==b[i]); if(k<0) return ''; return /général/.test(A)?(pt?`${q(a[k])} est placé trop tôt : un autre mot en range plus.`:`${q(a[k])} est placé trop tôt : un autre mot est plus général.`):`${q(a[k])} est placé trop tôt.`+(pt?' Compare les lettres.':' Compare lettre par lettre.'); }
  if(/Ce mot est-il sur cette page/.test(A)) return /^Oui/.test(w)?'Compare lettre par lettre avec les deux mots repères : il n’est pas entre les deux.':/^Oui/.test(r)?'Compare lettre par lettre : ce mot est entre les deux mots repères.'.replace('ce mot est','où se place ce mot').replace(/ entre les deux mots repères\.$/,', avant, après ou entre les deux ?'):/avant/.test(w)?'Ce mot n’est pas avant le premier mot repère. Compare lettre par lettre.':'Ce mot n’est pas après le dernier mot repère. Compare lettre par lettre.';
  if(/Quel mot est sur cette page/.test(A)) { const m=[...A.matchAll(/« ([^»]+) »/g)].map(z=>z[1]); return m.length===2?(sansAcc(w)<sansAcc(m[0])?`${W} vient avant ${q(m[0])}.`:sansAcc(w)>sansAcc(m[1])?`${W} vient après ${q(m[1])}.`:''):''; }
  /* intrus, étiquettes, thèmes */
  if(/^Qu(el|i) est l’intrus/.test(A)) return `${W} va bien avec les autres mots.`;
  if(/^Intrus de la famille de/.test(A)) return `${W} est bien de la famille de ${q(X)}.`;
  if(/n’appartient pas au champ lexical/.test(A)) return `${W} va bien avec ce thème. Cherche un mot qui parle d’autre chose.`;
  if(/mot-étiquette \?|^Quel mot range|^Mot-étiquette|quel est le thème|étiquette convient/i.test(A)){ let m=(/·/.test(P)?P.split('·')[0]:/:/.test(A)&&/thème/.test(A)?A.split(/[,:]/)[0]:(A.split(':')[1]||'').split(',')[0]).replace(/\?$/,'').trim(); return m&&m.length<30?(/thème/.test(A)?`${q(m)} ne parle pas de ce thème : ${w}.`:pt?`${q(m)} ne va pas avec ${W}.`:`${q(m)} ne se range pas sous l’étiquette ${W}.`):''; }
  if(/va sous l’étiquette|vont sous l’étiquette/.test(A)) return / – /.test(w)?`Ces mots-là ne se rangent pas sous ${q(X)}.`:`${W} ne se range pas sous ${q(X)}.`;
  if(/appartient à cet univers/.test(A)) return `${W} ne fait pas penser à ce lieu ou à ce thème.`;
  if(/^Quel mot va avec « /.test(A)) return `${W} ne va pas avec ces mots.`;
  if(/est spécifique pour/.test(A)) return `Relis : un mot spécifique est plus précis que ${q(X)}. Est-ce le cas de ${W} ?`;
  if(/mot générique/.test(A)) return `${W} est un des exemples. Cherche le mot qui les regroupe.`;
  if(titre==='Éviter les répétitions'){ const m=bas(w).replace(/s$/,''); return bas(P).split('___')[0].includes(m)?`${W} est déjà dans la phrase : c’est une répétition.`:`${W} ne parle pas de la même chose. Quel mot faut-il remplacer ?`; }
  /* marques et abréviations du dictionnaire (questions sur la marque elle-même) */
  if(/Que veut dire (cette marque|« \S+\. »)/.test(A)) return `Pense au début du mot : l’abréviation ne donne pas ${W}.`;
  /* sens propre, sens figuré, expressions */
  if(/^(?:le )?sens propre$/i.test(w)) return pt?'Est-ce possible pour de vrai ?':'Au sens propre, ce serait pour de vrai. Est-ce possible ici ?';
  if(/^(?:le )?sens figuré$/i.test(w)) return pt?'Ici, ce n’est pas une image : c’est vrai.':'Au sens figuré, on emploie une image. Ici, le mot garde son sens premier.';
  if(titre==='Le mot précis'&&/^Que veut dire/.test(A)) return `${q(X)} ne veut pas dire cela.`;
  if(/marque|Contr\.|abrév/i.test(A+titre)) return '';
  if(/expression/.test(A)||/^Pour de faux|expressions/.test(titre)||/^Que veut dire « [^»]* [^»]*» \?$/.test(A)){ const e=contenu(X||P); if(/Que (?:fait|se passe)|Qui/.test(A)) return pt?`Relis ce qui se passe : est-ce que cela va avec cette expression ?`:''; return contenu(w).some(m=>e.some(k=>k.slice(0,4)===m.slice(0,4)))?(pt?'Ce n’est pas pour de vrai : c’est une image.':'Tu prends les mots au pied de la lettre. Cherche ce que dit l’image.'):pt?'Ce n’est pas ce que dit cette image.':''; }
  if(titre==='Sens figuré') return pt?'Relis la phrase avec ce sens : est-ce possible ?':'';
  if(/chose concrète ou une idée/.test(A)) return /idée/.test(w)?'Ici, on pourrait vraiment voir ou toucher cette chose.':'Ici, on ne peut ni la voir ni la toucher.';
  /* niveaux de langue */
  if(LANGUE[w]) return w==='courant'?(r==='familier'?'Dirais-tu cela à la directrice ou au directeur ? Un mot courant se dit à tout le monde.':'Un mot courant se dit tous les jours. Celui-ci se lit plutôt dans les livres.'):w==='familier'?LANGUE.familier:r==='familier'?'Un mot soutenu est recherché. Celui-ci se dit plutôt entre copains.':'Un mot soutenu est recherché. Celui-ci se dit tous les jours.';
  if(/^Quel mot dit-on avec les copains/.test(A)) return `${W} peut se dire à tout le monde.`;
  if(/^En classe, tu dis/.test(A)) return `${W} se dit entre copains, pas en classe.`;
  if(/^Quel mot est du langage familier/.test(A)) return `${W} peut se dire en classe : ce n’est pas familier.`;
  if(/^Quel mot est du langage (courant|soutenu)/.test(A)){ const f=FAMILIERS.has(bas(w)); return f?`${W} se dit entre copains : c’est familier.`:/courant/.test(A)?(SOUTENUS.has(bas(w))?`${W} est très soigné : on le lit dans les livres.`:''):COURANTS.has(bas(w))?`${W} se dit tous les jours : c’est courant.`:''; }
  if(/^Quel mot soutenu/.test(A)&&MAL.has(bas(w).replace(/^\S+ /,''))) return 'Ce mot se dit entre copains : il n’est pas soutenu.';
  if(/^Quel mot soutenu/.test(A)) return FAMILIERS.has(bas(w))||/^se |papoter|causer/.test(w)&&!SOUTENUS.has(w)?`${W} se dit entre copains : ce n’est pas soutenu.`:'';
  if(/^Quel mot courant veut dire/.test(A)) return `Remplace dans la phrase par ${W} : le sens change.`;
  /* dictionnaire */
  const sens=w.match(/^le sens (\d)/); if(sens){ const T=x.p+' '+A, m=T.match(new RegExp(sens[1]+'\\. ([^.()]+)')); return m?`Le sens ${sens[1]}, c’est « ${m[1].trim().replace(/^./,c=>c.toLowerCase())} ». Relis la phrase.`:''; }
  if(/ouvrage faut-il/.test(A)){ const k=Object.keys(OUVRAGE).find(z=>w.includes(z)); return k?OUVRAGE[k]+' Que cherche-t-on ici ?':''; }
  if(/genre du mot/.test(A)&&/^(masculin|féminin)$/.test(w)) return 'Regarde la lettre placée après « n. » : elle dit le genre.';
  if(/mot dois-je chercher/.test(A)){ const f=FORMES[bas(w)]||[]; if((FORMES[bas(r)]||[]).some(a=>a.t==='I')&&f.length) return f.some(a=>a.t==='I')?`${W} est un autre verbe.`:`${W} n’est pas à l’infinitif. Le dictionnaire donne les verbes à l’infinitif.`;
    if(MAL.has(bas(w))||/^(chevale|travau)$/.test(w)) return 'Ce n’est pas ainsi que ce mot s’écrit au singulier.';
    if(/[sx]$/.test(w)&&!/[sx]$/.test(r)) return `${W} est au pluriel. Le dictionnaire donne les mots au singulier.`; if(/e$/.test(w)&&masculins(bas(w)).includes(bas(r))) return `${W} est au féminin. Le dictionnaire donne les adjectifs au masculin.`; return memeFamille(w,r)?`${W} est un autre mot de la même famille.`:''; }
  /* formation des mots, familles */
  if(FORMATION[w]) return FORMATION[w]; if(LIENS[w]) return LIENS[w];
  if(/Dans la famille de « .+ », « .+ » est/.test(A)){ const m=[...A.matchAll(/« ([^»]+) »/g)][1][1]; return classe(x,m); }
  if(/se découpe ce mot|^Décompose/.test(A)){ const [a,b]=w.split(' + '), [c,d]=r.split(' + '); if(!b||!d) return ''; if(/-$/.test(a)) return bas(b)===bas(d)?`Le début n’est pas ${q(a)}. Relis le mot.`:`Le mot de départ n’est pas ${q(b)}. Relis la fin du mot.`; return `${q(a)} + ${q(b)} : ces morceaux ne sont pas les bons. Cherche un mot connu entier.`.replace(/^.*?morceaux/,'Ces morceaux'); }
  if(/mot connu est caché|petit mot est caché/.test(A)) return MAL.has(bas(w))||!FORMES[bas(w)]&&/^(geux|.{1,3})$/.test(w)?'Cherche un mot entier que tu connais.':`${W} : retrouves-tu ce mot entier, avec la même idée ?`;
  if(/quel mot connu reconnais-tu/.test(A)) return `Le mot ressemble à ${q(w.split(' · ')[0])}, mais il ne parle pas de la même chose.`;
  if(/quel est le mot de départ/.test(A)){ const mot=(A.match(/« ([^»]+) »/)||[])[1]||''; return mot.includes(W.replace(/[«»\s]/g,'')) ? `${W} est trop court : cherche un mot plus long, caché au même endroit.` : `${W} n’est pas caché dans ce mot.`; }
  if(/quel morceau a-t-on ajouté|Le morceau ajouté/.test(A)) { const k=w.replace(/, .*$/,'').replace(/-/g,''), m=bas(X||P); return !m.includes(bas(k))?`Le morceau ${q(w.replace(/, .*$/,''))} n’est pas dans ce mot.`:/au début/.test(w)?'Ces lettres font partie du mot de départ. Enlève-les : que reste-t-il ?':'Ces lettres sont déjà dans le mot de départ.'; }
  if(titre==='re- : à nouveau'&&/^Que veut dire ce mot/.test(A)||titre==='Encore une fois'&&/^Que veut dire ce mot/.test(A)) return !/encore|nouveau/.test(w)?'Il manque l’idée « encore une fois ».':`Ce n’est pas la même action que dans ${q(P)}.`;
  if(/^Que dit le début du mot/.test(A)) return w==='le contraire'?'« re- » dit que l’on recommence.':'Ce début ne dit pas que l’on recommence.';
  if(/^Qu’est-ce que c’est/.test(A)&&w==='un arbre') return 'Est-ce que cela pousse dans un jardin ?'; if(/^Qu’est-ce que c’est/.test(A)&&w==='une personne') return 'Est-ce que cela peut parler ?';
  if(titre==='Plus petit') return bas(P).includes(bas(w))?`${W} ne dit pas que c’est petit.`:`${W}, c’est autre chose.`;
  if(/^La personne qui/.test(A)&&P) return `${W} ne nomme pas cette personne.`;
  if(/^D’une manière/.test(A)) return /ment$/.test(w)?'':`${W} ne dit pas de quelle manière.`; if(/^Qu’on peut/.test(A)) return `${W} ne veut pas dire « qu’on peut ».`;
  if(/ressemble à « .+ » mais n’a pas/.test(A)) return `${W} parle bien de la même chose que ${q(X)}.`;
  if(/Fabrique le contraire/.test(A)||/^Quel est son contraire, avec un préfixe/.test(A)||titre==='Un préfixe pour le contraire'||titre==='Je change le mot'&&/contraire/.test(A)){ const m=X||P; if(bas(w)===bas(m)) return 'C’est le même mot : il faut ajouter un morceau devant.'; if(/^re|^ré|^r/.test(w)&&bas(sansAcc(w)).endsWith(sansAcc(bas(m)).slice(1))) return `${W} veut dire « encore une fois ».`; return `${W} ne dit pas le contraire de ${q(m)}.`; }
  if(/famille de « |même famille que « |est fabriqué avec ce mot/.test(A)&&!/Intrus/.test(A)){ const m=X||P; return /^Quel verbe est/.test(A)?`${W} ne parle pas de la même chose que ${q(m)}.`:sansAcc(bas(w)).slice(0,2)===sansAcc(bas(m)).slice(0,2)?`${W} ressemble à ${q(m)}, mais ne parle pas de la même chose.`:`${W} ne parle pas de la même chose que ${q(m)}.`; }
  if(/finit par \w+, car on dit/.test(A)) return `${W} n’est pas de la famille de ${q(X)}.`;
  /* même sens, contraire, homonymes */
  if(/^Le contraire de l’adjectif/.test(A)) return estInf(w.replace(/^s’|^se /,''))?`${W} est un verbe. On cherche un adjectif.`:/^(un|une|le|la|l’|les) ?/.test(w)?`${W} est un nom. On cherche un adjectif.`:'';
  if(/^Le contraire du verbe/.test(A)) return /^(un|une|le|la|l’|les) ?/.test(w)?`${W} est un nom. On cherche un verbe.`:estInf(w.replace(/^s’|^se /,''))?`${W} n’est pas l’inverse de ${q(X)}.`:`${W} n’est pas un verbe à l’infinitif.`;
  if(/^Le contraire du nom/.test(A)) return !/^(un|une|le|la|l’|les) ?/.test(w)?`${W} n’est pas un nom : il n’a pas de petit mot devant.`:'';
  if(/contraire de « /.test(A)){ if(titre==='Avec une famille de mots'){ const N=/^(un|une|le|la|l’|les)( |(?=\S))/, V=m=>estInf(m), a=N.test(X)&&/^(le |la |les |l’|un )/.test(X)?'n':V(X)?'v':'', b=/^(le |la |les |l’|un |une )/.test(w)?'n':V(w)?'v':'a'; if(a==='n'&&b!=='n') return `${q(X)} est un nom. ${W} n’en est pas un.`; if(a==='v'&&b!=='v') return `${q(X)} est un verbe. ${W} n’en est pas un.`; if(a===''&&b==='n') return `${W} est un nom, mais ${q(X)} n’en est pas un.`; if(a===''&&b==='v') return `${W} est un verbe, mais ${q(X)} n’en est pas un.`; }
    if(bas(w)===bas(X)) return 'C’est le même mot : il ne peut pas dire le contraire.';
    if(proches(X,w)) return `${W} a presque le même sens que ${q(X)}.`; return `${W} n’est pas l’inverse de ${q(X)}.`; }
  if(/synonyme de « |presque la même chose que « |presque le même sens que « |peut remplacer « /.test(A)) return opposes(X,w)?`${W} dit le contraire de ${q(X)}.`:pt?`${W} ne veut pas dire la même chose.`:`${W} n’a pas le même sens que ${q(X)}.`;
  if(/homonyme de « /.test(A)) return `Dis ${W} et ${q(X)} à voix haute : ce n’est pas pareil.`;
  if(/^Lequel (a|est) l[ea] (plus|meilleur)/.test(A)) return `${W} est moins fort qu’un autre mot de la liste.`;
  if(/emploie le mot avec ce sens/.test(A)) return 'Dans cette phrase, le mot a un autre sens.';
  if(/a-t-il le même sens dans les deux phrases/.test(A)) return /^Oui/.test(w)?'Cherche le sens dans chaque phrase : on ne parle pas de la même chose.':'Cherche le sens dans chaque phrase : on parle de la même chose.';
  if(/^Quel mot va dans les deux phrases/.test(A)) return `Essaie ${W} dans les deux phrases : il ne va pas partout.`;
  if(/m’aide à comprendre/.test(A)) return `${W} n’explique pas ${q(X)}.`;
  if(/suffit-elle/.test(A)) return /^oui/i.test(w)?'Relis la phrase : elle ne dit pas ce que c’est.':'Relis la phrase : elle donne des indices.';
  if(/^(?:Ce mot a-t-il un préfixe)/.test(A)){ const m=(w.match(/, (\S+)-$/)||[])[1]; return m?`Enlève « ${m}- » : le mot qui reste n’a pas la même idée.`:'Enlève le début du mot : il reste un mot de la même idée.'; }
  if(/^(?:Ici|Dans cette phrase), .*(veut dire|que veut dire)/.test(A)) return HOMOSENS(titre)?'Ce mot peut avoir ce sens, mais pas dans cette phrase.':'Relis la phrase avec ce sens : va-t-il bien ici ?';
  if(HOMO[bas(w)]&&/___/.test(x.p)) return HOMO[bas(w)]; 
  if(/^Qui suis-je/.test(A)) return `Relis la devinette : est-ce que tout va avec ${W} ?`;
  if(/^Quelle phrase va bien/.test(A)) return 'Est-ce possible pour de vrai ?';
  if(/^Que ressent/.test(A)) return pt?'':'Mets-toi à sa place : ressentirais-tu cela ?';
  if(/___/.test(x.p)) return `Relis la phrase avec ${W} : ${pt?'est-ce que cela va ?':'le sens va-t-il bien ?'}`;
  if(/peut remplacer le mot en gras/.test(A)) return `Relis la phrase avec ${W} : le sens reste-t-il le même ?`;
  if(/veut dire/.test(A)&&(/ — /.test(A)||P)&&/^(L’histoire|Je vérifie|Plusieurs sens|La phrase m|Je comprends|Ma méthode|Les autres mots)/.test(titre)) return 'Relis la phrase avec ce sens : va-t-il bien ici ?';
  return ''; }
const HOMOSENS=t=>/^(Écrits pareil|Un mot, plusieurs sens|La polysémie)$/.test(t);
/* paires de sens proches ou opposés (sûres) : chaque ligne = mots proches, puis | mots opposés */
const SENS=`grand,immense|petit,minuscule
haut|bas
rapide,vif,pressé|lent
content,heureux,joyeux|triste,malheureux
vieux,âgé,ancien|jeune,neuf,récent
chaud,brûlant,bouillant|froid,glacé,gelé
beau,joli,magnifique,splendide|laid,affreux,moche
facile,simple|difficile,dur,compliqué
gentil,aimable|méchant,désagréable
propre|sale
sombre,obscur|clair,lumineux
fort,puissant,costaud|faible
gros,épais|mince,maigre,fin
plein,rempli|vide
courageux,brave|peureux,lâche
calme,tranquille,paisible|agité,bruyant
commencer,débuter|finir,terminer,arrêter
monter,grimper|descendre
ouvrir|fermer
parler,bavarder,discuter|se taire
casser,briser,détruire|réparer,construire
trouver,découvrir|perdre
aimer,adorer|détester
rire,rigoler|pleurer
gagner|perdre
entrer|sortir
riche|pauvre
mouillé,humide,trempé|sec
bon,délicieux|mauvais
nouveau,neuf|ancien,usé
drôle,amusant,comique|triste,ennuyeux,sérieux
allumer|éteindre
acheter|vendre
donner,offrir|recevoir,prendre
cacher|montrer
se dépêcher|traîner,ralentir
avare,radin|généreux
poli|impoli,grossier
vrai,exact|faux
léger|lourd`.split('\n').map(l=>l.split('|').map(k=>k.split(',')));
const nu=m=>bas(m).replace(/^(un|une|le|la|les|l’) ?/,'');
const proches=(a,b)=>SENS.some(l=>l.some(c=>c.includes(nu(a))&&c.includes(nu(b)))), opposes=(a,b)=>SENS.some(([c,d])=>c.includes(nu(a))&&d.includes(nu(b))||d.includes(nu(a))&&c.includes(nu(b)));
