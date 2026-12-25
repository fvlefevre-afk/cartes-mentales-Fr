/* ---- ce qui restait sans explication (25/12/2026) : lettres à compléter dans un verbe, temps du récit, quelques questions qui reviennent ; lu seulement si aucune autre règle n'a répondu ---- */
function derniersTrous(x){
  const {id,w,r,p,ask,titre}=x, v=voisines(p), pt=petit(x), P=net(p);
  if(id==='C1-CM2'&&v&&(v.av||v.ap)){
    if(/^[eéè]$/.test(w)&&/^[eéè]$/.test(r)) return w==='é'?'« é » se lit comme dans « bébé ». Dis le verbe : ce n’est pas ce qu’on lit.':w==='è'?(r==='é'?'« è » se lit comme dans « mère ». La syllabe qui suit se prononce : relis la règle.':'« è » se lit comme dans « mère ». Avec « nous », on ne lit pas cela.'):'Sans accent, le e serait presque muet. Dis le verbe : ce n’est pas ce qu’on lit.';
    if(r===w+w) return `Avec un seul ${w}, le e placé avant serait presque muet. Dis le verbe.`;
    if(/^(ge?|j)$/.test(w)&&/^ge?$/.test(r)) return w==='j'?'On garde la lettre de l’infinitif : ce n’est pas un j.':w==='g'?'Devant « o », la lettre g seule se lit comme dans « gâteau ».':'Devant « e », la lettre g se lit déjà « j » : ne rajoute rien.';
    if(/^[cç]$/.test(r)) return w==='ss'?'On garde la lettre de l’infinitif : ce n’est pas un s.':w==='c'?'Devant « o », la lettre c sans cédille se lit « k ».':'Devant « e », la lettre c n’a pas besoin de cédille.';
    if(w==='y'&&r==='i') return 'La lettre qui suit est un e muet : relis la règle du y.'; if(w==='i'&&r==='y') return 'Avec « vous », on garde la lettre de l’infinitif.';
    if(/^tu : -s ou -x/.test(titre)) return w==='t'?'« -t » va avec « il », « elle » ou « on ». Ici, le sujet est « tu ».':w==='s'?'C’est vrai pour la plupart des verbes avec « tu », mais celui-ci est une exception.':'Très peu de verbes prennent un x avec « tu ». Celui-ci n’en fait pas partie.'; }
  if(titre==='Les temps du récit'||id==='C3-CM2') return w==='le futur'?'Le futur dit ce qui va arriver. Ici, l’histoire est déjà passée.':w==='l’imparfait'?'À l’imparfait, le verbe finirait par -ait ou -aient. Regarde sa fin.':'';
  if(/terminaison du verbe|fin de verbe va avec/.test(ask)&&/^-/.test(w)) return w==='-es'?'La fin -es va avec « tu ». Regarde le petit mot devant le verbe.':w==='-ent'?'La fin -ent va avec « ils » ou « elles ». Regarde le mot devant.':'';
  if(titre==='Des adverbes en -ment'&&v) return r===w+'e'||/^(se|gue|che|èche)$/.test(r)?'Tu as gardé l’adjectif au masculin. Mets-le d’abord au féminin.':'';
  if(titre==='Pas tous les verbes en -ir') return v?(w==='issons'?'Dis le verbe avec « nous » : tu n’ajoutes pas « iss » pour ce verbe.':w==='ons'?'Il manque un morceau : ce verbe est du 2e groupe, comme « finir ».':''):`« ${w} » : tu n’y vois pas « iss ». Ce verbe n’est pas du 2e groupe.`;
  if(/virgule avant « et »/.test(ask)) return 'Ici, « et » relie simplement deux mots ou deux actions : on ne fait pas de pause.';
  if(/^H2/.test(id)&&/^à-?$/i.test(r)&&w==='a') return 'Il manque l’accent et le petit trait : ce mot montre un lieu.'; if(/^H3/.test(id)&&r==='À'&&w==='A') return 'Il manque un accent : même en majuscule, on le garde. Ce n’est pas le verbe avoir.';
  if(/^H7/.test(id)&&bas(r)==='c’est'){ if(bas(w)==='s’est') return '« s’est » va avec « il », « elle » ou « on », devant un participe passé. Dis plutôt « cela est ».'; if(w==='se') return '« se » va devant un verbe, comme dans « il se lave ». Il manque le verbe être.'; }
  if(titre==='Le mot à chercher'&&/^Sous quel mot/.test(ask)&&/^(la|le|dans)$/.test(w)) return `« ${w} » est un tout petit mot : il est dans trop d’expressions. Cherche un nom.`;
  if(titre==='Le mot à chercher'&&/^Sous quel mot/.test(ask)&&/^(prendre|avoir|tomber|mettre)$/.test(w)) return `« ${w} » est dans beaucoup d’expressions. Cherche plutôt le nom.`;
  if(titre==='La même classe de mots') return /^le /.test(w)?`« ${w} » est un nom. On cherche un adjectif.`:`« ${w} » est un verbe. On cherche un adjectif.`;
  if(id==='V6-CP'){ if(w==='une façon de parler') return 'Imagine la scène : cela peut vraiment arriver.'; const m=P.match(/comme (une? [a-zà-ÿ]+)/); return m?`« Comme ${m[1]} » : on compare. Ce n’est pas ${m[1]} !`:''; }
  return ''; }
