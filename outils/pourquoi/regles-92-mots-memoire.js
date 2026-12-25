/* ---- mots fréquents, irréguliers, invariables, mots de la même famille (O305, O404, O405, O406, O505 ; 25/12/2026) : trous de lettres et vrais mots à la place des mots mal écrits ---- */
const MEMO_ID=/^O(305|404|405|406|505)/;
/* vrai mot choisi : ce qu'il veut dire */
const MEMO_SENS={}; `doit|vient du verbe devoir.
dois|vient du verbe devoir.
cette|montre une chose : ce n’est pas un nombre.
cet|montre une chose : ce n’est pas un nombre.
fil|est ce qui sert à coudre.
fille|est un nom féminin. Ici, il faut un nom masculin.
pie|est un oiseau noir et blanc.
pieu|est un bâton planté dans le sol.
do|est une note de musique.
dot|est un mot ancien : ce que l’on donnait pour un mariage.
tout|n’est pas dans ce mot : il y a une lettre en trop.
tous|n’est pas dans ce mot : il y a une lettre en trop.
coût|est le prix d’une chose.
lent|est le contraire de « rapide ».
loin|est le contraire de « près ».
tend|vient du verbe tendre.
messieurs|est au pluriel. Ici, on parle à une seule personne.
mon|ne suffit pas : le mot continue.
œuf|est ce que pond la poule.
yeux|est au pluriel. Devant le trou, il y a « un ».
rêne|est la courroie qui guide un cheval.
renne|est un animal des pays froids.
peint|vient du verbe peindre.
sommeil|est l’envie de dormir.
réveil|est l’objet qui sonne le matin.
chaude|est au féminin. Avec « il fait », on reste au masculin.
chaudes|est au féminin pluriel. Avec « il fait », on reste au masculin.
miroir|est l’objet où l’on se regarde.
tirer|est un verbe. Après « le », on cherche un nom.
trait|est une ligne.
baguette|est un pain long et fin.
serviette|est ce qui sert à s’essuyer.
voisine|est au féminin. Ici, il faut un masculin.
chemin|est une petite route.
marin|est une personne qui travaille sur la mer.
malin|veut dire « rusé ».
dans|dit où est une chose.
chemise|est un vêtement.
cheminée|est l’endroit où l’on fait du feu.
travaille|est un verbe conjugué. Ici, on cherche un nom.
travailler|est un verbe à l’infinitif. Ici, on cherche un nom.
faite|vient du verbe faire.
tête|est une partie du corps.
peu|est le contraire de « beaucoup ».
peux|va avec « je » ou « tu ».
dent|est ce qui sert à mâcher.
danse|vient du verbe danser.
puits|est un trou profond où l’on prend de l’eau.
don|est un cadeau.
dont|ne dit pas la conséquence. Relis la phrase.
huit|est un nombre.
oui|est le contraire de « non ».
devant|dit où, pas quand.
avance|vient du verbe avancer.
prédire|veut dire « annoncer ce qui va arriver ».
prévenir|veut dire « avertir ».
détourner|veut dire « faire changer de chemin ».
relier|veut dire « attacher ensemble ».
répartir|veut dire « partager entre plusieurs ».
déjouer|veut dire « faire échouer un plan ».
fermière|nomme une femme. Devant le trou, il y a « le ».
laitière|nomme une femme. Devant le trou, il y a « le ».
jardinière|nomme une femme. Devant le trou, il y a « le ».
joueuse|nomme une femme. Devant le trou, il y a « un ».
fermeture|vient du verbe fermer. On cherche une personne.
jardinage|est l’activité. On cherche la personne.
laitage|est un aliment fait avec du lait. On cherche la personne.
jouer|est le verbe. On cherche la personne.
salle|est une grande pièce.
saler|veut dire « mettre du sel ».
poireau|est un légume.
poire|est le fruit. On cherche l’arbre.
bonne|est un adjectif. Après « la », on cherche ici un nom.
bonbon|est une sucrerie.
avantage|est un nom. Ici, il faut un mot invariable.
d’avantages|s’écrit avec une apostrophe. Ici, il faut un seul mot.
quelques-uns|parle de plusieurs personnes. Ici, on parle d’une seule.
quelque|est toujours suivi d’un nom.
se|va devant un verbe, comme dans « se laver ».
sa|va devant un nom féminin.
moi|est la personne qui parle.
mois|est une partie de l’année.
né en|se dit pour une date de naissance.`.split('\n').forEach(l=>{ const [m,s]=l.split('|'); MEMO_SENS[m]=q(m)+(/^est (un|une|le|la|l’|ce) ?/.test(s)&&!/^est (un verbe|un nom)/.test(s)?', c’'+s:' '+s); });
/* réponse à une question sur le mot */
const MEMO_REP={}; `Oui : il prend un s au pluriel.|Regarde bien : il a déjà un s, même avec un seul.
Oui : il change avec la personne.|Ce mot n’est pas un verbe : il ne se conjugue pas.
Oui : il perd son s au singulier.|Ce mot n’a pas de singulier ni de pluriel.
Oui : il prend un x.|Regarde bien : la dernière lettre reste toujours la même.
Devant b, on écrit n.|Regarde la lettre écrite devant le b.
ien se lit « an ».|Lis le mot « chien » : tu ne dis pas « an ».
Le m ne s’écrit qu’une fois.|Regarde bien le mot et compte les m.
Il prend seulement un s.|Dis-le avec « des » : le mot n’est plus le même.
Il ne change pas.|Dis-le avec « des » : le mot n’est plus le même.
J’ajoute un s.|Les noms en -eu prennent une autre lettre au pluriel.
Je n’ajoute rien.|Au pluriel, il faut une marque à la fin.
Il vient de « bateau ».|Le sens est différent : cela ne parle pas d’un bateau.
Il vient de « jarre ».|Une jarre est un grand vase : le sens est différent.
dés- veut dire « deux ».|Non, « dés- » dit le contraire.
le contraire|Le contraire se dit avec « dé- » ou « dés- ».
avant|« Avant » se dit avec « pré- », comme dans « prévoir ».
Le g se lit comme dans « gare ».|Dis le mot : g et n se lisent ensemble.
Le s marque le féminin.|Le mot est masculin : on dit « un poids ».
Il est déjà au pluriel.|Ce mot n’a pas de pluriel : son s est toujours là.
Il remplace un nom.|C’est le pronom qui remplace un nom.
Il dit combien.|Ce mot ne donne pas de quantité.
des poêle|Après « des », il manque la marque du pluriel.
des poêlent|« -ent » est la marque du pluriel des verbes. Ici, c’est un nom.
un verbe|Regarde l’indice : après ce mot, il n’y a pas de verbe.
un seul nom|Ce mot parle de plusieurs personnes ou de plusieurs choses.
Oui : devant un pluriel.|Ce mot est invariable : le pluriel ne le change pas.
Oui : toujours.|Regarde la fin du mot : elle n’a pas de s.
Trois mots séparés.|Regarde le mot : il n’y a pas d’espace.
Un verbe et un nom.|Aucun morceau de ce mot ne se conjugue.
parce que|« parce que » dit la cause, pas le moment.
puisque|« puisque » dit la cause, pas le moment.
moins|« moins », c’est le contraire.
autant|« autant » veut dire « la même quantité ».
autrefois|« autrefois » parle du passé.
jamais|« jamais » veut dire « à aucun moment ».
l’organe qui bat|C’est « cœur », sans h, qui bat dans la poitrine.
un gâteau|On ne le mange pas : relis bien l’indice.
nage|« nage » est conjugué. On cherche l’infinitif.
nageur|C’est le mot entier. Enlève le morceau ajouté.
Tous les animaux ont un c.|Pas tous : pense à « chien » ou à « lapin ».
La lettre e se lit toujours « a ».|Pas toujours : pense à « petit ».`.split('\n').forEach(l=>{ const i=l.indexOf('|'); MEMO_REP[l.slice(0,i)]=l.slice(i+1); });
const MEMO_PAREIL='On lirait pareil, mais ce mot s’écrit autrement. Il est à mémoriser.';
const memoDans=(a,b)=>{ let i=0; for(const c of b) if(c===a[i]) i++; return i===a.length; };   /* les lettres de a sont dans b, dans l'ordre */
function memoire(x){ const m=memoire0(x); return /^O406/.test(x.id)?m.replace('Il est à mémoriser.','Garde les lettres du mot de base.'):m; }   /* O406 : le mot de base donne les lettres */
function memoire0(x){
  const {w,r,ask}=x, p=net(x.p), P=bas(p).trim(), v=/___/.test(p)?voisines(p):null, W=q(w); if(!MEMO_ID.test(x.id)) return '';
  if(!v){
    if(MEMO_REP[w]&&!/^Quel est le (mot|début)/.test(ask)) return MEMO_REP[w];
    if(/^Le . se prononce/.test(w)) return 'Dis le mot : cette lettre ne se prononce pas.';
    if(/^Combien de lettres sont muettes/.test(ask)) return 'Compte encore : quelles lettres ne se prononcent pas ?';
    if(/adjectif de base/.test(ask)&&bas(r)===w+'e') return 'C’est l’adjectif au masculin. Regarde les lettres placées avant -ment.';
    if(/lettres sont muettes/.test(ask)) return 'Relis le mot : au moins une de ces lettres sert à le lire.';
    if(w==='l'&&/fils/.test(P)) return 'Dis le mot : cette lettre ne se prononce pas.';
    if(w==='aucune') return 'Dis le mot : une lettre de la fin se prononce.';
    if(/lettre est au début/.test(ask)) return 'Regarde bien le début : ce sont deux voyelles collées.';
    if(/au début/.test(ask)&&w==='an') return 'Ces lettres sont à la fin du mot. On cherche le début.';
    if(/lettres se lisent/.test(ask)){ const L=w.replace(/ et /,''), R=r.replace(/ et /,''); return !P.includes(L)?(L.length>1?'Ces lettres ne se suivent pas dans le mot.':'Cette lettre n’est pas dans le mot.'):R.includes(L)?'Il manque une lettre.':L.length>1?'Lis le mot lentement : ces lettres se lisent autrement.':'Lis le mot lentement : cette lettre se lit autrement.'; }
    if(/^Combien de syllabes/.test(ask)) return 'Dis le mot lentement, morceau par morceau, et compte encore.';
    if(/^Combien de [mt]\b/.test(ask)) return 'Compte encore, en regardant lettre par lettre.';
    if(/^Comment se lit/.test(ask)) return 'Dis le mot à voix haute : il ne se lit pas ainsi.';
    if(/^Quels? signes?/.test(ask)) return /union/.test(r)&&/accent/.test(r)?'Regarde encore : il y a deux signes à trouver.':'Regarde bien le mot : ce signe n’y est pas.';
    if(/famille montre le/.test(ask)) return `${W} n’est pas de la même famille : le sens est différent.`;
    if(/mot s’y cache/.test(ask)) return `${W} n’est pas dans le mot : regarde bien les lettres.`;
    if(/est la fin de ce mot/.test(ask)) return 'Regarde bien les dernières lettres du mot.';
    if(/^Quel accent porte/.test(ask)) return {'un accent aigu':'L’accent aigu monte, comme dans « bébé ».','un accent grave':'L’accent grave descend, comme dans « mère ».'}[w]||'';
    if(/est invariable/.test(ask)) return `${W} peut changer.`;
    return ''; }
  const {av,ap}=v, fini=!ap;
  if(/muette/.test(ask)) return /^[a-z]$/.test(w)&&!/^O406/.test(x.id)?'Ce mot est à mémoriser : cette lettre n’est pas la bonne.':'';
  if(/lettre manque/.test(ask)) return /^O305/.test(x.id)?'Ce mot est à mémoriser : cette lettre n’est pas la bonne.':'';
  /* début ajouté */
  const en=P.match(/^(\S+) encore :/), co=/^le contraire de/.test(P);
  if(en&&w===en[1]) return `${W} est le mot de base : il manque le début ajouté.`;
  if((en||co)&&!av&&!ap&&!MEMO_SENS[w]) return /^d/.test(w)?`${W} dit le contraire, pas « encore ».`:/^re/.test(w)?`${W} veut dire « encore une fois ».`:`${W} est le mot de base : il manque le début ajouté.`;
  if(/^d[eé]s?$/.test(r)&&/^(d[eé]s?|re)$/.test(w)&&!av){ if(w==='re') return '« re- » veut dire « encore une fois », pas le contraire.'; if(w==='des') return 'Il manque l’accent : « des » est un petit mot.'; return w==='dés'?'Le s s’ajoute seulement devant une voyelle ou un h.':'Devant une voyelle ou un h, il manque une lettre au début ajouté.'; }
  /* vrais mots */
  if(MEMO_SENS[w]&&!(av&&ap)) return MEMO_SENS[w]; if(HOMO[w]&&r.length>2) return HOMO[w];
  /* fins et groupes de lettres */
  const c=r+'|'+w, T={
    'mont|mond':'On lirait pareil, mais je garde les lettres du verbe de base.','mont|mon':'Il manque une lettre : garde toutes les lettres du verbe.',
    'eil|eille':'« eille » finit un nom féminin, comme « abeille ». Ce nom est masculin.','ail|aille':'« aille » finit un nom féminin, comme « médaille ». Ce nom est masculin.','eil|ail':'Avec « ail », on lirait comme dans « médaille ».','ail|eil':'Avec « eil », on lirait comme dans « abeille ».',
    'oir|oire':'« oire » finit surtout des noms féminins. Ce nom est masculin.','oire|oir':'Ce nom est féminin : il manque une lettre à la fin.','êt|ait':MEMO_PAREIL,'êt|et':'Il manque l’accent.','â|a':'Il manque l’accent : il est à mémoriser.','ê|e':'Il manque l’accent.','e|a':MEMO_PAREIL,
    'ai|é':'Je garde les lettres du mot « vrai ».','ai|è':MEMO_PAREIL,'vrai|vraie':'L’adjectif finit déjà par une voyelle : on n’ajoute pas de e.','vrai|vré':'Je garde toutes les lettres de l’adjectif.',
    'que|ke':'La lettre k est rare : pense au petit mot de trois lettres.','que|qu':'« qu » ne finit jamais un mot : il manque une lettre.','que|ques':'Le mot « fois » est au singulier dans ce mot : pas de s ici.','d’|d':'Il manque un petit signe après le d.','d’|t’':'Lis bien le mot : ce n’est pas un t.',
    'té|ter':'« -er » finit surtout des verbes. Ici, on cherche un nom.','té|tée':'« -tée » dit une action ou un contenu, comme « dictée ». Ici, c’est une qualité.','ment|men':'Il manque une lettre muette à la fin.','ment|mant':'Tous les adverbes de cette famille finissent pareil, comme « lentement ».',
    'g|j':'Je garde la lettre du verbe de base.','ff|ph':'« ph » se lit « f », mais ce mot s’écrit avec d’autres lettres.','œu|eux':'Ce nom est au singulier, et il manque deux voyelles collées.','is|i':'Il manque une lettre muette à la fin.','i|is':'Ce mot est invariable : on n’ajoute aucune lettre à la fin.','i|it':'Ce mot est invariable : on n’ajoute aucune lettre à la fin.',
    'pt|tt':'Devant le t, il y a une autre lettre, muette.','de|te':'Je garde les lettres de l’adjectif.','de|d':'L’adjectif est au féminin : il manque une lettre.','iers|iés':'La fin s’écrit comme dans « premier », avec une lettre muette.','ien|ein':'Avec « ein », on lirait comme dans « plein ».','ien|ain':'Avec « ain », on lirait comme dans « main ».','œuv|ouv':'Avec « ou », on lirait comme dans « loup ».','on|e':MEMO_PAREIL,'on|es':'Au pluriel, ce mot commence ainsi. Ici, il est au singulier.',
    'gt|t':'Il manque une lettre muette avant le t.','gt|g':'Il manque une lettre muette à la fin.','c|g':'On lit bien « g », mais on écrit une autre lettre : c’est irrégulier.','c|gu':'On lit bien « g », mais on écrit une autre lettre : c’est irrégulier.','cœ|qu':'On lirait bien le début, mais il manque les lettres collées.','cœu|queu':'On lirait bien le début, mais il manque les lettres collées.','cœu|cheu':'Avec « ch », on lirait comme dans « cheval ».','oû|ou':'Il manque un accent : il est à mémoriser.','oû|où':'Cet accent est celui du petit mot « où ». Ici, il en faut un autre.','oi|oua':'On lirait pareil, mais on écrit rarement ces trois lettres.','oi|oy':'Le y vaut deux i, comme dans « crayon ». Ici, on n’en lit pas deux.','avant|avent':'Le contraire de « après » est caché dans ce mot. Regarde sa deuxième voyelle.','avant|avants':'Ce mot est invariable : il n’a pas de s.','s|ce':'Devant q, on n’écrit pas « ce » : on lirait un morceau de trop.','elette|ellette':'Il y a une lettre en trop.','ett|èt':MEMO_PAREIL,'ô|o':'Il manque l’accent.','ô|au':MEMO_PAREIL,'ard|art':'La lettre muette de la fin est à mémoriser.','ours|oure':'La lettre muette de la fin n’est pas un e.','em|am':MEMO_PAREIL,'am|em':MEMO_PAREIL,'amp|emp':MEMO_PAREIL,'amp|anp':'Devant p, on n’écrit pas n.','a|e':MEMO_PAREIL,'ours|ourt':'La lettre muette de la fin est à mémoriser.','uit|uie':'La lettre muette de la fin n’est pas un e.','os|ot':'Pense au féminin « grosse » : quelle lettre y trouves-tu ?','as|at':'La lettre muette de la fin est à mémoriser.','ais|ait':'La lettre muette de la fin est à mémoriser.','uis|uit':'La lettre muette de la fin est à mémoriser.','néan|néant':'Dans ce mot, le t a disparu : il y a une lettre en trop.','ors|ords':'Il y a une lettre en trop.','tourn|tournn':'Il y a une lettre en trop.'};
  if(T[c]&&!(c==='em|am'&&av==='f')) return T[c];
  if(/^(mm|tt|ll|ff|nn)$/.test(r)&&w===r[0]) return /^O406/.test(x.id)?(r==='nn'?'Une seule consonne ne suffit pas : devant -ette, cette lettre se double.':'Une seule consonne ne suffit pas. Relis bien le mot de base.'):'Une seule consonne ne suffit pas : ce mot est à mémoriser.';
  if(/^(oar|ouar)$/.test(w)) return 'On lirait pareil, mais en français on n’écrit pas la fin d’un nom ainsi.';
  if(/^(ète|aite)$/.test(w)&&r==='ette') return 'On lirait pareil, mais ce nom ne finit pas ainsi. Pense à « fourchette ».'.replace('fourchette',/fourch|chau/.test(P)?'omelette':'fourchette');
  if(r==='œu'||r==='œ'||r==='œuv'||r==='œuf'||r==='œur'||r==='œud'){ return /^ou/.test(w)?'Avec « ou », on lirait comme dans « loup ».':/^(o|e|eu|euv|euf|eur|eud|oe|oeu|oeur)$/.test(w)?'Il manque deux voyelles collées : ce mot est à mémoriser.':w==='ueur'?'Il manque deux voyelles collées : ce mot est à mémoriser.':w==='eure'?'Ce mot n’a pas de e à la fin. Pense aux voyelles collées.':''; }
  if(/^[aei]m$/.test(w)&&/^[aei]n$/.test(r)) return `« m » va devant m, b ou p. Ici, la lettre qui suit est « ${ap[0]||''} ».`;
  if(/^[ae]n$/.test(w)&&/^[ae]m$/.test(r)&&/^[mbp]/.test(ap)) return `La lettre qui suit est « ${ap[0]} » : devant elle, on n’écrit pas n.`;
  if(av==='f'&&/^am?m?e?$/.test(w)) return 'On lirait bien le mot, mais ici le « a » s’écrit avec une autre lettre.';
  if(/^(eau|au|o)$/.test(w)&&/^(eau|au|o)$/.test(r)) return fini&&r==='eau'?'On lit bien « o », mais ce nom finit par d’autres lettres.':'On lit bien « o », mais ce mot s’écrit avec d’autres lettres. Il est à mémoriser.';
  if(/^(ê|è|é|e)$/.test(r)||/^(ê|è|é)$/.test(w)&&r.length===1) return '';
  if(/^(in|ain|ein|aim|im|din|dain|dein|an|en|ant|ent|ens|ans|ai|ei|è|ête|aite)$/.test(w)&&/^(in|ain|ein|aim|din|an|en|em|ant|ent|ans|ai|ei|è|ête)$/.test(r)) return memoDans(w,r)&&/t$|s$/.test(r)&&!/[ts]$/.test(w)?'Il manque une lettre muette à la fin.':MEMO_PAREIL;
  if(fini&&/^[a-z]$/.test(w)&&/^[a-z]$/.test(r)) return 'Ce mot est à mémoriser : cette lettre n’est pas la bonne.';
  if(r.length>1&&w.length>1&&memoDans(w,r)) return r.length-w.length>1?'Il manque des lettres.':/[a-zà-ÿ]$/.test(r)&&r.startsWith(w)&&fini?'Il manque une lettre à la fin.':'Il manque une lettre.';
  if(r.length>1&&w.length===1&&memoDans(w,r)&&r[0]!==r[1]) return r.length-w.length>1?'Il manque des lettres.':'Il manque une lettre.';
  if(r.length>1&&memoDans(r,w)&&!/^(.)\1$/.test(w)) return w.length-r.length>1?'Il y a des lettres en trop.':'Il y a une lettre en trop.';
  return ''; }
