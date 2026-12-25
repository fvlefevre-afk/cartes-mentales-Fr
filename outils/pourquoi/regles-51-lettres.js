/* ---- trous de lettres dans un mot (25/12/2026) : ce qui ne va pas dans les lettres choisies ; on part de la lettre, de la famille du mot, ou on dit que le mot est à mémoriser ----
   Une ligne : mots | lettres attendues | lettres choisies | raison   (* = toutes les autres ; {w} = lettres choisies ; {0} = la première d'entre elles) */
const TROUS={}; `doigt|gt|t|Ce mot a deux lettres muettes à la fin : il en manque une.
doigt|gt|s|Ce mot a deux lettres muettes à la fin, et aucune n’est un s.
doigt|g|*|Pense à « digital », de la même famille : avant le t, ce n’est pas un {w}.
doigt|oi|oe|Avec « oe », on ne lirait pas ce mot.
doigt|oi|oua|Il y a une lettre de trop : regarde si on écrit vraiment un a.
nuit|t|e|Ce nom est féminin, mais il ne finit pas par un e.
nuit|t|*|Pense à « nocturne », de la même famille : on n’y trouve pas de {w}.
nuit|ui|uie|Il y a une lettre en trop : ce mot n’a pas de e.
nuit|ui|oui|Il y a une lettre en trop : relis le début du mot.
tard|d|*|Pense au verbe « tarder » : après le r, ce n’est pas un {w}.
tard|ard|ar|Il manque la lettre muette de la fin. Pense au verbe « tarder ».
tard|ard|art|Pense au verbe « tarder » : la lettre muette n’est pas un t.
pied|d|*|Pense à « pédale », de la même famille : on n’y trouve pas de {w}.
pied|ed|er|Pense à « pédale », de la même famille : on n’y trouve pas de r.
pied|ed|é|Ce mot n’a pas d’accent : il finit par une lettre muette.
gros|s|*|Le féminin est « grosse » : on n’y trouve pas de {w}.
gros|os|o|Il manque la lettre muette de la fin. Pense au féminin « grosse ».
gros|os|ot|Le féminin est « grosse » : on n’y trouve pas de t.
dos|s|*|Pense à « dossard », de la même famille : on n’y trouve pas de {w}.
dos|os|o|Il manque la lettre muette de la fin. Pense à « dossard ».
dos|os|ot|Pense à « dossard », de la même famille : on n’y trouve pas de t.
bras|s|*|Pense à « brassard », de la même famille : on n’y trouve pas de {w}.
bras|as|a|Il manque la lettre muette de la fin. Pense à « brassard ».
bras|as|at|Pense à « brassard », de la même famille : on n’y trouve pas de t.
temps|p|*|Pense à « temporaire », de la même famille : après le m, ce n’est pas un {w}.
longtemps|p|*|Ce mot contient « temps », comme « temporaire » : après le m, ce n’est pas un {w}.
temps|em|am|« am » se lirait pareil. Ce mot est à mémoriser : ici, ce n’est pas un a.
longtemps|g|c|Ce mot commence comme « longue » : ce n’est pas un c.
longtemps|g|gue|Il y a des lettres en trop : le début de ce mot est un adjectif au masculin.
longtemps|s|*|Ce mot finit comme « printemps » : pas par un {w}.
longtemps|emps|ant|Ce mot parle de la durée : sa fin est un nom que tu connais.
longtemps|emps|emp|Il manque la lettre muette de la fin.
fils|s|*|La dernière lettre de ce mot se lit : ce n’est pas un {w}.
fils|ls|s|Il manque une lettre muette, juste avant la dernière.
fils|ls|sse|Ce nom est masculin : il ne finit pas par un e.
beaucoup|p|*|Ce mot vient de « beau » et d’un mot qui veut dire « choc ». Il ne finit pas par un {w}.
beaucoup|eau|*|Le début de ce mot est un adjectif, le contraire de « laid » : écris-le en entier.
beauté|eau|au|Regarde le mot de départ : il manque une lettre.
beaucoup|coup|cou|Il manque la lettre muette de la fin.
beaucoup|coup|cout|Le début est juste, mais la lettre muette n’est pas un t.
femme|mm|m|Une seule consonne ne suffit pas : ce mot est à mémoriser.
femme|emm|am|Ce mot est à mémoriser : on croit lire un a, mais on ne l’écrit pas. Il manque aussi une consonne.
femme|emm|amm|Ce mot est à mémoriser : on croit lire un a, mais on ne l’écrit pas.
sept|p|*|Pense à « septembre », de la même famille : après le e, ce n’est pas un {w}.
sept|ep|et|Il manque une lettre muette au milieu. Pense à « septembre ».
sept|ep|è|Ce mot n’a pas d’accent, et il manque une lettre muette. Pense à « septembre ».
monsieur|on|e|Ce mot est à mémoriser : on croit lire un e, mais on ne l’écrit pas.
monsieur|on|o|Il manque une lettre : elle ne se lit pas.
monsieur|eur|eu|Il manque la lettre muette de la fin.
monsieur|eur|eure|Ce nom est masculin : il ne finit pas par un e.
toujours|s|e|Ce mot vient de « tous les jours » : il ne finit pas par un e.
toujours|s|*|Ce mot vient de « tous les jours » : il ne finit pas par un {w}.
toujours|urs|ure|Ce mot vient de « tous les jours » : il ne finit pas par un e.
presque lorsque|que|ke|La lettre k est rare : on la trouve dans quelques mots venus d’ailleurs.
presque lorsque|que|qe|Dans un mot, la lettre q ne va pas toute seule devant un e : il manque une lettre.
lorsque|sque|ske|La lettre k est rare : on la trouve dans quelques mots venus d’ailleurs.
lorsque|sque|squ|Il manque la dernière lettre du mot.
davantage|ge|gue|Avec « gue », le g se lirait comme dans « gâteau ».
davantage|ge|je|« je » se lirait pareil, mais ce mot est à mémoriser : ce n’est pas un j.
pourtant|t|*|Ce mot finit comme « avant » et « pendant » : pas par un {w}.
vraiment|t|*|Ce mot finit comme « doucement » : pas par un {w}.
vraiment|ent|ant|« ant » se lirait pareil. Pense à la fin des autres adverbes, comme « doucement ».
vraiment|ai|*|Cherche l’adjectif de la famille, le contraire de « faux » : il n’a pas d’accent.
aussitôt bientôt|ôt|aut|Ce mot finit comme le contraire de « tard » : sa fin n’a pas de a.
aussitôt bientôt|ôt|eau|Ce mot finit comme le contraire de « tard » : sa fin n’a pas de a.
bientôt|ô|o|Il manque un accent. Ce mot finit comme le contraire de « tard ».
bientôt|ô|au|Ce mot finit comme le contraire de « tard » : sa fin n’a pas de a.
jamais désormais|ais|é|Ce mot n’a pas d’accent : sa fin est à mémoriser.
parmi|i|*|Il y a une lettre en trop : ce mot n’a pas de lettre muette à la fin.
quelquefois|fois|foie|« foie », c’est une partie du corps : ce n’est pas le bon mot.
quelqu’un|’un|-un|Entre ces deux mots, on ne met pas de trait d’union.
quelqu’un|’un|un|Il manque un signe entre les deux mots.
aujourd’hui|d’hui|dhui|Les lettres sont bonnes, mais il manque un signe.
aujourd’hui|d’hui|dui|Il manque un signe et une lettre muette.
aujourd’hui|hui|huit|« huit » est un nombre : ici, il y a une lettre en trop.
aujourd’hui|hui|ui|Il manque une lettre muette au début de ce morceau.
aujourd’hui|’hui|hui|Les lettres sont bonnes, mais il manque un signe.
aujourd’hui|’hui|’ui|Il manque une lettre muette.
peut-être|-être|*|Regarde l’accent. Pense à l’infinitif de « je suis ».
peut-être|ê|*|Regarde l’accent. Pense à l’infinitif de « je suis ».
peut-être|eu|e|Il manque une lettre. Pense à « il peut ».
volontiers|ers|ié|Ce mot n’a pas d’accent : il finit par des lettres muettes.
volontiers|ti|ci|Pense à « volonté », de la même famille : on n’y trouve pas de c.
volontiers|ti|thi|Pense à « volonté », de la même famille : on n’y trouve pas de h.
cependant|ce|se|Ce mot est formé comme « pendant cela » : il ne commence pas par un s.
ensuite|te|t|Il manque la dernière lettre : sans elle, on ne lirait pas le t.
ensuite|te|tte|Il y a une lettre en trop : la consonne ne se double pas ici.
donc|c|que|Il y a trop de lettres : ce petit mot est plus court.
août|û|u|Les lettres sont bonnes, mais il manque un accent.
août|û|ù|Il faut bien un accent, mais pas celui-là.
second|c|g|On lit bien « g », mais ce mot est à mémoriser : on n’écrit pas cette lettre.
œil|il|ile|Ce nom est masculin : il ne finit pas par un e.
nœud|œud|oeu|Les lettres o et e doivent être collées, et il manque la lettre muette.
nœud|œud|eud|« eud » se lirait pareil, mais il manque une lettre, collée au e.
écœurant écœurante|cœ|*|Un mot est caché dedans : l’organe qui bat dans la poitrine. Garde ses lettres.
écœurante|cœurante|*|Un mot est caché dedans : l’organe qui bat dans la poitrine. Garde ses lettres.
chœur|chœ|chè|Avec « chè », on lirait autre chose : relis le mot.
chœur|chœ|chœu|Il y a une lettre en trop : regarde ce qui suit le trou.
chambre|am|an|La lettre qui suit est « b » : relis la règle du m.
chambre|am|em|Le m est juste, mais pas la voyelle : ce mot est à mémoriser.
champ|amp|anp|La lettre qui suit est un p : relis la règle du m.
champ|amp|emp|Pense à « campagne », de la même famille : ici, ce n’est pas un e.
champ|p|*|Pense à « champêtre », de la même famille : après le m, ce n’est pas un {w}.
forêt|êt|ai|Pense à « forestier », de la même famille : on n’y trouve pas de a.
forêt|êt|et|Les lettres sont bonnes, mais il manque un accent.
reine|ne|n|Il manque la dernière lettre : ce nom est féminin.
reine|ne|nne|Il y a une lettre en trop : la consonne ne se double pas ici.
tête fête|ê|ai|Ici, il n’y a pas de a : il faut un e avec un accent.
fête|ête|aite|« faite » vient du verbe faire : ici, on cherche un nom.
fête|ête|ette|Ici, le t ne se double pas : il faut un accent.
château gâteau|â|a|Les lettres sont bonnes, mais il manque un accent.
château gâteau|â|à|Il faut bien un accent, mais pas celui-là.
chemin|in|*|Pense à « cheminée », de la même famille : après le m, ce n’est pas un {0}.
lapin|in|*|Pense à « lapine » : après le p, ce n’est pas un {0}.
matin|in|*|Pense à « matinée », de la même famille : après le t, ce n’est pas un {0}.
jardin|in|*|Pense à « jardinier », de la même famille : après le d, ce n’est pas un {0}.
voisin|in|*|Pense à « voisine » : après le s, ce n’est pas un {0}.
printemps|in|*|Pense à « printanier », de la même famille : après le r, ce n’est pas un {0}.
pain|ain|*|Pense à « panier », de la même famille : la première voyelle est un a.
main|ain|*|Pense à « manuel », de la même famille : la première voyelle est un a.
faim|aim|ain|Pense à « affamé », de la même famille : la dernière lettre n’est pas un n.
faim|aim|im|Pense à « affamé », de la même famille : on y trouve un a.
chien|ien|*|Pense au féminin « chienne » : après « ch », ce n’est pas un {0}.
dent|ent|an|Pense à « dentiste » : ce n’est pas un a, et il manque une lettre muette.
dent|ent|ant|Pense à « dentiste » : ici, ce n’est pas un a.
chaud|au|o|Pense à « chaleur », de la même famille : on y trouve un a.
galette baguette fourchette assiette|ette|ète|« ète » se lirait pareil, mais cette fin est rare. Ce mot n’a pas d’accent.
galette baguette fourchette assiette|ette|aite|« aite » se lirait pareil, mais ce mot n’a pas de a à la fin.
carotte|otte|ote|« ote » se lirait pareil, mais il manque une consonne.
carotte|otte|aute|Ce mot est à mémoriser : on n’y trouve pas de u.
camionnette maisonnette|nn|n|Une seule consonne ne suffit pas : elle se double devant la fin ajoutée.
tartelette|lette|llette|Une seule consonne se double, et ce n’est pas le l.
tartelette|lette|lète|La fin ajoutée n’a pas d’accent.
saleté|l|le|Regarde après le trou : le e est déjà écrit.
décoller recoller|ll|le|Regarde le mot de départ : une consonne y est écrite deux fois.
beurre|eurre|eur|Il manque des lettres : la consonne se double, et le mot continue.
beurre|eurre|eure|Une seule consonne ne suffit pas : ce mot est à mémoriser.
reviens|reviens|viens|Avec « viens », on ne sait pas que c’est encore une fois.
reviens|reviens|tiens|« tiens » vient du verbe tenir : ce n’est pas la même action.
biftek anorak yak week-end|k|c|Ce mot vient d’une autre langue : ici, on n’écrit pas c.`.split('\n').forEach(l=>{ const [M,r,W,m]=l.split('|'); M.split(' ').forEach(z=>W.split(',').forEach(w=>TROUS[z+'|'+r+'|'+w]=m)); });
TROUS['cependant|ce|sse']='On n’écrit jamais ss au début d’un mot.'; TROUS['dedans|e|é']=TROUS['dedans|e|eu']='Ce mot est à mémoriser : le début s’écrit comme dans « demain » et « dehors ».'; TROUS['plante|a|e']='« en » se lirait pareil, mais ce mot est à mémoriser : ici, ce n’est pas un e.';
/* lettres qui se lisent pareil : même famille ; sinon, on lit autre chose */
const LIRE={}; 'o ô au eau|in ain ein|an en am em|ai ei è ê|é|ou|oi|on|eu œu|u|a|i|ail aille|eil eille|oir oire|ill|b|d|f|j|l|m|n|p|r|t|v|ch'.split('|').forEach((L,n)=>L.split(' ').forEach(z=>LIRE[z]=n+1));
const CONS=/^[bcdfghjklmnpqrstvxz]$/;
/* avant les autres règles : le mot est connu, ou l'exercice donne ses deux morceaux (« jardin + ier ») */
function trouConnu(x){
  const v=voisines(x.p); if(!v) return ''; const {w,r}=x, pt=petit(x), P=bas(net(x.p)), mot=((P.split('___')[0].match(/[a-zà-ÿœ’-]*$/)||[''])[0]+bas(r)+(P.split('___')[1].match(/^[a-zà-ÿœ’-]*/)||[''])[0]).replace(/^l’/,'');
  const m=TROUS[mot+'|'+bas(r)+'|'+bas(w)]||TROUS[mot+'|'+bas(r)+'|*']; if(m) return m.replace(/\{w\}/g,w).replace(/\{0\}/g,w[0]);
  const plus=P.match(/^([a-zà-ÿœ]+) \+ ([a-zà-ÿœ]+) :/);
  if(plus){ if(w===r+r) return 'Regarde le mot de départ : cette consonne n’y est pas doublée.'; if(r===w+w) return 'Regarde le mot de départ : cette consonne y est doublée.';
    if(![plus[1],plus[2]].some(z=>z.includes(w))) return `Regarde les deux morceaux : tu n’y trouves pas « ${w} ».`; if(!v.ap&&r.startsWith(w)) return 'Il manque la dernière lettre du mot.'; }
  if(/^le contraire d/.test(P)&&/^d[ée]s?$/.test(w)&&/^dés?$/.test(r)) return w==='des'?(r==='dés'?'Les lettres sont bonnes, mais il manque un accent.':'Il manque un accent, et il y a une lettre en trop.'):w==='dés'?`« dés- » s’écrit devant une voyelle ou un h. Ici, la lettre qui suit est « ${v.s} ».`:`Devant une voyelle ou un h, « dé- » ne suffit pas. Ici, la lettre qui suit est « ${v.s} ».`;
  if(/œ/.test(r)&&!/^œ?il/.test(r)){ const s=w.replace(/[^aeiouœ]/g,'');
    if(s==='oe'||s==='oeu') return 'Les lettres sont bonnes, mais o et e doivent être collés.'; if(s==='ue') return 'Ces lettres ne sont pas dans le bon ordre, et il en manque une.';
    if(w.includes('eu')&&!/oe/.test(w)&&r!=='œ') return pt?'Ce mot est à mémoriser : il manque une lettre, collée au e.':'Avec « eu », on lirait pareil, mais il manque une lettre, collée au e.';
    if(s==='eu') return 'Ici, il faut deux lettres collées.';
    if(r==='œ'&&(s==='e'||s==='o')) return `Un ${s} tout seul ne suffit pas : ici, deux lettres sont collées.`; if(w.includes('ou')&&!/oeu/.test(w)) return 'Avec « ou », on lirait autre chose : relis le mot.'; }
  return ''; }
/* après les autres règles : la fin muette, puis les lettres qui se lisent pareil ou non */
function trouLettres(x){
  const v=voisines(x.p); if(!v||!v.av&&!v.ap) return ''; const w=bas(x.w), r=bas(x.r), pt=petit(x), fin=!v.ap, W=`« ${w} »`;
  if(!/^[a-zà-ÿœ]+$/.test(w)||!/^[a-zà-ÿœ]+$/.test(r)) return '';
  if(fin&&/[dgpstxz]$/.test(r)&&(r.length===1?CONS.test(w)&&v.av.length>1:true)){
    if(r.length===1) return `Ce mot est à mémoriser : il ne finit pas par un ${w}.`;
    if(r.slice(0,-1)===w) return 'Il manque la lettre muette de la fin.';
    if(r.slice(0,-1)===w.slice(0,-1)&&CONS.test(w.slice(-1))) return `Le début est juste, mais la lettre muette de la fin n’est pas un ${w.slice(-1)}.`;
    if(/^[ae]n$/.test(w)&&/^[ae]nt$/.test(r)) return 'La voyelle n’est pas la bonne, et il manque la lettre muette de la fin.'; }
  if(fin&&/^[ae]n[ts]$/.test(r)&&/^[ae]n[ts]$/.test(w)) return pt?`Ce mot est à mémoriser : ici, ce n’est pas un ${w[0]}.`:`${W} se lirait pareil. Ce mot est à mémoriser : ici, ce n’est pas un ${w[0]}.`;
  if(/je pense au verbe/.test(x.ask)) return 'Écris d’abord le verbe : garde les mêmes lettres.'; if(w==='eure'&&r==='eur') return 'Le e à la fin est rare dans ces mots.';
  if(w==='n'&&r==='m'&&v.s&&'mbp'.includes(v.s)) return `La lettre qui suit est un ${v.s} : relis la règle.`; if(w==='m'&&r==='n'&&fin) return '« m » va devant b ou p. Ici, le mot est fini.';
  if(/^oare?$/.test(w)) return 'En français, on n’écrit pas « oar ».'; if(w==='oo') return 'En français, on n’écrit presque jamais « oo ».';
  if(w==='oire'&&r==='oir') return '« -oire » finit souvent un nom féminin. Ce nom est masculin.'; if(w==='oir'&&r==='oire') return '« -oir » finit un nom masculin. Ce nom est féminin.';
  if(/^(a|e)ille$/.test(w)&&/^(a|e)il$/.test(r)) return `« -${w} » finit un nom féminin. Ce nom est masculin.`;
  if(w==='z'&&r==='s'&&V(v.l)&&V(v.s)) return '« z » se lirait pareil. Mais entre deux voyelles, une autre lettre peut se lire « z ».';
  const a=LIRE[w], b=LIRE[r];
  if(a&&a===b){
    if(/^(am|em)$/.test(w)&&/^(an|en)$/.test(r)) return `${W} s’écrit devant m, b ou p. Ici, la lettre qui suit est « ${v.s} ».`;
    if(/^[ae]n$/.test(w)&&/^[ae]m$/.test(r)) return `La lettre qui suit est « ${v.s} » : relis la règle du m.`;
    if(w==='au'&&r==='eau'&&fin) return '« au » s’écrit surtout au début ou au milieu d’un mot. Ici, c’est la fin du mot.';
    if(w==='eau'&&r==='au') return '« eau » s’écrit surtout à la fin d’un mot. Ici, le mot continue.';
    if(w==='o') return fin?'Un o tout seul se lirait pareil, mais il finit peu de noms.':'Un o tout seul se lirait pareil. Ce mot est à mémoriser : il y a plus d’une lettre.';
    if(w==='è') return '« è » se lirait pareil, mais ce mot n’a pas d’accent. Il est à mémoriser.';
    if(w==='in') return '« in » se lirait pareil, mais il manque une lettre. Ce mot est à mémoriser.';
    if(r==='in') return `${W} se lirait pareil, mais il y a une lettre en trop. Ce mot est à mémoriser.`;
    if(w[0]!==r[0]) return pt?`Ce mot est à mémoriser : ici, ce n’est pas un ${w[0]}.`:`${W} se lirait pareil. Ce mot est à mémoriser : ici, ce n’est pas un ${w[0]}.`; return ''; }
  if(a&&b||w==='c'&&b&&CONS.test(r)&&!DOUX(v.s)||w==='g'&&b&&CONS.test(r)&&r!=='j'||r==='g'&&(w==='c'||a)||r==='c'&&a||r==='s'&&a||w==='z'&&/^ss?$/.test(r)||r==='mm'&&/^nn?$/.test(w)||r==='nn'&&w==='m') return pt?`Dis le mot avec ${W} : ce n’est pas le bon mot.`:`Avec ${W}, on lirait autre chose : relis le mot.`;
  return ''; }
/* ---- questions sur les lettres d'un mot entier (« Combien de t ? », « Quelles lettres ne s'entendent pas ? »…) ---- */
const SIGNES_MOT={'une apostrophe':'L’apostrophe est un petit signe en haut, entre deux lettres.','un trait d’union':'Le trait d’union est un petit trait au milieu de la ligne.','une cédille':'La cédille se place sous la lettre c.','un point':'Un point se place en bas, ou sur la lettre i.','une virgule':'La virgule se place en bas, entre des groupes de mots.','un accent':'Un accent se place au-dessus d’une lettre.','un accent aigu':'L’accent aigu monte, comme dans « bébé ».'};
function questionsO(x){
  const {w,r,ask}=x, pt=petit(x), P=bas(cite(ask)&&/dans « |de « /.test(ask)?cite(ask):net(x.p)).trim(), m=P.split(' ').pop().replace(/^l’/,''), nb=s=>/^\d+$/.test(s)?+s:NaN;
  if(/^Combien (de|y a)/.test(ask)&&nb(w)===nb(w)&&nb(r)===nb(r)&&!/\bans\b|années/.test(ask)){ const plus=nb(r)>nb(w);
    if(/syllabes/.test(ask)) return plus?'Il y en a plus. Dis le mot et tape une fois pour chaque syllabe.':'Il y en a moins. Dis le mot et tape une fois pour chaque syllabe.';
    if(/mots/.test(ask)) return /cachés/.test(ask)?(plus?'Il y en a plus : cherche encore un mot au début ou à la fin.':'Il y en a moins : chaque mot caché doit exister tout seul.'):/ont « /.test(ask)?(plus?'Il y en a plus : regarde chaque mot, un par un.':'Il y en a moins : regarde chaque mot, un par un.'):plus?'Il y en a plus : pose ton doigt sous chaque mot.':'Il y en a moins : pose ton doigt sous chaque mot.';
    if(/lettres ne s/.test(ask)) return plus?'Il y en a plus : dis le mot et regarde bien la fin.':'Il y en a moins : dis le mot et regarde bien la fin.';
    if(/^Combien (de|y a-t-il de) [a-z]\b/.test(ask)) return plus?'Il y en a plus : regarde bien, lettre par lettre.':'Il y en a moins : regarde bien, lettre par lettre.'; }
  if(/ne s’entendent pas/.test(ask)&&/^[a-z] et [a-z]$/.test(w)){ const z=w.split(' et ').filter(c=>!r.split(' et ').includes(c)).pop(); return z==='e'&&/em|en|an/.test(m)?'La lettre e se lit avec celle qui la suit : elle n’est pas muette.':z?`La lettre ${z} sert à lire ce mot : elle n’est pas muette.`:''; }
  if(/ne s’entend pas, à la fin|ne s’entend pas/.test(ask)&&/^[a-z]$/.test(w)&&m.includes(w)) return m.endsWith(r)&&!m.endsWith(w)&&/à la fin/.test(ask)?'Regarde la fin du mot : cette lettre sert à le lire.':'Dis le mot lentement : cette lettre sert à le lire.';
  if(/lettre s’entend à la fin/.test(ask)) return w==='aucune'?'Dis le mot : sa dernière lettre se lit.':m.includes(w)?'Dis le mot : ce n’est pas cette lettre qui se lit à la fin.':'';
  if(/lettre est au début/.test(ask)&&/œ/.test(r)) return w==='e'?'Regarde bien la première lettre : le e n’est pas tout seul.':'Regarde bien : cette lettre n’est pas la première.';
  if(/^Quelles lettres se lisent|^Quelle lettre fait|^Quelles? sons?/.test(ask)&&/^[a-zà-ÿœ]{1,4}$/.test(w)) return !m.includes(w)?`Regarde bien le mot : tu n’y trouves pas « ${w} ».`:r.includes(w)?'Il manque une lettre : regarde juste à côté.':pt?'Dis le mot lentement : cette lettre se lit autrement.':'Ces lettres sont dans le mot, mais elles se lisent autrement.';
  if(/^Quels sons à deux lettres/.test(ask)){ const z=w.split(' et ').find(c=>!m.includes(c)); return z?`Regarde bien le mot : tu n’y trouves pas « ${z} ».`:''; }
  if(/^Quels? signes?/.test(ask)&&SIGNES_MOT[w]&&!r.includes(w)) return SIGNES_MOT[w]+(pt?' Regarde bien.':' Regarde bien le mot.');
  if(/^Ce mot (change-t-il|prend-il un s)/.test(ask)&&/^Oui/.test(w)) return 'Essaie ce mot dans d’autres phrases : il reste toujours pareil.';
  if(/^Comment se lit /.test(ask)) return pt?'Dis le mot lentement : ce n’est pas ce que tu dis.':'Dis le mot en entier : ce n’est pas ainsi qu’on lit ces lettres ici.';
  if(/mot de la même famille montre/.test(ask)) return `« ${w} » n’est pas de la même famille : le sens est différent.`;
  return ''; }
/* « Dans ce mot, le c se lit… » quand la lettre y est deux fois, ou devant une consonne */
function seLit(x){ const {w,r,ask}=x, pt=petit(x), m=bas(net(x.p)).trim().split(' ').pop().replace(/^l’/,'');
  if(/^(Dans ce mot|Dans « ).*, le [cgs] se lit…/.test(ask)&&/^« [a-zç]/.test(w)){ const g=ask.match(/le ([cgs]) se lit/)[1], mm=/^Dans « /.test(ask)?cite(ask).split(' ').pop():m, i=mm.indexOf(g), a=mm[i+1]; if(mm.split(g).length===2&&a) return a==='h'?'Regarde après le c : il y a un h.':`Après le ${g}, il y a « ${a} ». Relis la règle.`; return g==='s'?'Regarde les lettres placées avant et après le s, puis relis la règle.':'Regarde bien la lettre qui suit le '+g+', puis relis la règle.'; }
  return ''; }
function raisonFausse(x){ const {w,ask}=x;
  if(/^Pourquoi/.test(ask)&&/ toujours | toujours\.$/.test(w)&&/^(Le |La lettre |« )?[a-zà-ÿœ]+ ?»? (se lit|s’entend|s’écrit) toujours/.test(w)) return /s’entend toujours/.test(w)?'Dis le mot : cette lettre ne se lit pas ici.':'Pas toujours : pense à d’autres mots où ces lettres se lisent autrement.';
  return ''; }
