/* Vocabulaire du CE1 (V8, V9, V11, V13, V18) : raisons écrites à la main, une par réponse fausse (25/12/2026, accord de l'enseignante), au lieu de « Relis la phrase ».
   « ## <carte> », puis « bonne réponse | réponse choisie | raison [| morceau de l'exercice, si la même paire sert plusieurs fois] » ; « * » = quelle que soit la bonne réponse.
   La raison s'appuie sur un mot de la phrase ou dit ce que veut dire le mot choisi ; 95 signes au plus ; jamais la bonne réponse. */
const VOCAB={}, VOCAB_ICI={}; const vocabLire=T=>{ let t=''; T.trim().split('\n').forEach(l=>{ if(/^## /.test(l)){ t=l.slice(3); return; } const [r,w,m,ici]=l.split(' | '), k=t+'|'+r+'|'+w; if(ici) (VOCAB_ICI[k]=VOCAB_ICI[k]||[]).push([ici,m]); else VOCAB[k]=m; }); };
vocabLire(`
## V8-CE1
il n’y a pas beaucoup de lumière | c’est grand | La phrase ne parle pas de la taille. Elle dit qu’on n’y voit rien.
il n’y a pas beaucoup de lumière | il fait très chaud sous le toit | La phrase ne parle pas de chaleur. Elle dit qu’on n’y voit rien.
un manteau qui protège de la pluie | un bonnet de laine pour l’hiver | Il pleut : un bonnet de laine serait vite mouillé.
un manteau qui protège de la pluie | un parapluie | Lina l’enfile : on met les bras dedans. On n’enfile pas un parapluie.
très courageuse | très fatiguée | La phrase ne parle pas de fatigue. Elle dit que rien ne lui fait peur.
très courageuse | très peureuse | Une peureuse a peur de tout. Ici, elle n’a peur de rien.
elle les donne à chacun | elle les ramasse | Si elle ramasse les cahiers, les élèves n’ont plus rien.
elle les donne à chacun | elle les range dans l’armoire | Si les cahiers sont dans l’armoire, les élèves ne reçoivent rien.
les petits morceaux de neige | les gouttes de pluie | Il neige, il ne pleut pas.
les petits morceaux de neige | les gros nuages gris dans le ciel | Les nuages restent dans le ciel. Les flocons tombent sur le village.
très beau et très riche | très petit | Dans un château de princesse, il y a beaucoup de place.
très beau et très riche | vieux et abandonné depuis longtemps | La princesse y habite : il n’est pas abandonné.
elle part très vite | elle dort | La souris a vu le chat : ce n’est pas le moment de dormir.
elle part très vite | elle mange du fromage | La phrase ne parle pas de fromage. La souris a peur du chat.
il les met au four | il les coupe | Pour couper, il faut un couteau. La phrase n’en parle pas.
il les met au four | il les vend aux clients | On vend les baguettes après, quand elles sont cuites.
le tout début du jour | le milieu de la nuit | Au milieu de la nuit, le jour ne se lève pas encore.
le tout début du jour | midi | À midi, il fait jour depuis longtemps.
il dort | il joue | Le landau est un petit lit à roues. Et dans « sommeille », il y a « sommeil ».
il dort | il pleure | Dans « sommeille », il y a « sommeil ». Un bébé qui a sommeil est calme.
il coupe en deux | il brûle dans la cheminée | Le bûcheron tient une hache. Une hache ne brûle pas le bois.
il coupe en deux | il ramasse | Pour ramasser du bois, on n’a pas besoin d’une hache.
un animal des montagnes | un oiseau de la forêt | Il grimpe sur les rochers : un oiseau volerait.
un animal des montagnes | un poisson | Un poisson vit dans l’eau. Il ne grimpe pas sur les rochers.
il se met en boule | il saute sur la table | Le chat est sur le coussin, pas sur la table.
il se met en boule | il se lave | Pour se laver, le chat se lèche. La phrase ne le dit pas.
il la lève en l’agitant | il la casse | Le chevalier a besoin de son épée : il ne la casse pas.
il la lève en l’agitant | il la range sous son manteau | L’épée est au-dessus de sa tête, pas sous son manteau.
il annonce l’orage | il est clair | De gros nuages noirs arrivent : le ciel devient sombre.
il annonce l’orage | il est tout bleu | Le ciel n’est plus bleu quand de gros nuages noirs arrivent.
il se sauve | il danse de joie | Un dragon qui crache des flammes fait peur. Personne ne danse.
il se sauve | il dort | Avec un dragon dans le village, on ne reste pas au lit.
il sent très bon | il brûle | Un gâteau qui brûle sent mauvais. Ici, l’odeur est bonne.
il sent très bon | il refroidit sur la table | La phrase parle d’odeur, pas de chaud ou de froid.
une rangée d’arbustes | une barrière en fer | On ne coupe pas du fer avec des ciseaux de jardinier.
une rangée d’arbustes | une fleur | Pour une fleur, de petits ciseaux suffisent.
qui aime faire des farces | qui pleure pendant toute la journée | Le lutin joue des tours : il s’amuse, il ne pleure pas.
qui aime faire des farces | très gentil | Jouer des tours aux gens, ce n’est pas toujours gentil !
une pâte qui colle les briques | de la peinture pour les murs | La peinture se met à la fin, quand le mur est déjà monté.
une pâte qui colle les briques | du sable fin | Avec du sable seul, les briques ne tiennent pas ensemble.
il frappe le sol avec ses pieds | il chante | Il est en colère : il ne chante pas.
il frappe le sol avec ses pieds | il court très vite vers sa maman | Il tape des pieds sans bouger. La phrase ne parle pas de sa maman.
où il n’y a personne | où il y a beaucoup de monde | S’il y avait du monde, on verrait le pirate cacher son coffre.
où il n’y a personne | très chaude | La phrase ne parle pas de chaleur. Pourquoi le pirate choisit-il cette île ?
un grand sac fait de fils | un seau pour garder les poissons | On garde les poissons dans un seau après la pêche.
un grand sac fait de fils | une canne | Avec une canne, on prend un poisson à la fois. Ici, il y en a plein.
si fort qu’il gêne les yeux | caché derrière un gros nuage | Si le soleil est caché, on n’a pas besoin de lunettes noires.
si fort qu’il gêne les yeux | très froid | Le soleil n’est pas froid. Et à quoi servent des lunettes noires ?
vide à l’intérieur | plein de feuilles vertes | La chouette est entrée dans l’arbre. Les feuilles sont dehors.
vide à l’intérieur | très jeune | La phrase dit que c’est un vieil arbre.
ils font du bruit et s’agitent | ils dorment | On ne dort pas dans un couloir d’école.
ils font du bruit et s’agitent | ils travaillent sans faire de bruit | S’ils étaient sages, la directrice ne viendrait pas les voir.
une chose qu’il ne faut pas répéter | une blague qui fait rire la classe | Lucas parle à un seul ami, pas à toute la classe.
une chose qu’il ne faut pas répéter | une chanson | On ne chuchote pas une chanson à l’oreille de son ami.
des réserves de nourriture | des cadeaux pour ses amis | L’écureuil garde les noisettes pour lui, pour l’hiver.
des réserves de nourriture | des jouets | L’écureuil ne joue pas avec les noisettes : il les mange.
coquine, farceuse | toujours très sage | Cacher les chaussons, ce n’est pas très sage.
coquine, farceuse | triste | Elle fait cela pour rire : elle n’est pas triste.
elle la répare en cousant | elle la jette | Pour jeter une chaussette, on n’a pas besoin de fil.
elle la répare en cousant | elle la lave avec du savon | Mamie a du fil et une aiguille. Elle n’a pas de savon.
il fait de petits travaux | il dort | Papi répare une chaise : il est bien réveillé.
il fait de petits travaux | il prépare un bon repas | On prépare un repas dans la cuisine, pas dans le garage.
elle l’a perdue | elle l’a donnée | Si Zoé l’avait donnée, elle ne la chercherait pas.
elle l’a perdue | elle l’a lavée | Si l’écharpe était au lavage, Zoé saurait où elle est.
très contents | très fâchés | Les enfants jouent dans la neige : ils s’amusent, ils ne sont pas fâchés.
très contents | très tristes | Les enfants jouent dans la neige : ils s’amusent, ils ne sont pas tristes.
couvert | propre | Il y a des feuilles et des branches partout : ce n’est pas propre.
couvert | vide | Il y a des feuilles et des branches : le jardin n’est pas vide.
elle les entoure de papier | elle les arrose avec de l’eau | Avec de l’eau, le papier serait tout mouillé.
elle les entoure de papier | elle les jette | La marchande vend les fleurs : elle ne les jette pas.
un peu d’eau par terre | un glaçon dans un verre | Un glaçon est dur. Ici, la glace a fondu.
un peu d’eau par terre | une rivière | Une glace qui fond, ce n’est pas assez pour faire une rivière !
elle surveille | elle dort | Si la maman dort, ses petits sont en danger.
elle surveille | elle mange du pain | La phrase ne parle pas de pain. Elle parle de ses petits.
elle fait un bruit aigu | elle se casse | Pour une porte cassée, l’huile ne sert à rien.
elle fait un bruit aigu | elle se ferme toute seule | L’huile n’empêche pas une porte de se fermer.
il pousse son cri | il dort | On l’entend de loin : il ne dort pas.
il pousse son cri | il mange des feuilles | Quand il mange des feuilles, on ne l’entend pas de loin.
il l’a abîmé avec ses griffes | il l’a lavé | Laver un canapé ne fait pas de trous.
il l’a abîmé avec ses griffes | il l’a léché avec sa langue | Une langue ne fait pas de trous dans un canapé.
il l’a fait tomber | il l’a lavé | Le lait est sur la table : le verre n’est pas lavé.
il l’a fait tomber | il l’a rempli de lait | Le lait n’est plus dans le verre. Il est sur la table.
il boit | il nage | Après une longue promenade, le cheval a soif.
il boit | il se lave | Après une longue promenade, de quoi le cheval a-t-il le plus besoin ?
il l’a sorti de la terre | il l’a caché dans sa niche | L’os était au fond du jardin. La phrase ne parle pas de niche.
il l’a sorti de la terre | il l’a mangé | Cherche le petit mot caché dans « déterré » : cela ne parle pas de manger.
il reste toujours avec lui | il est méchant | Un chien méchant ne suit pas gentiment son maître.
il reste toujours avec lui | il s’est perdu dans la forêt | Le chien suit son maître : il n’est pas perdu.
des blagues, des grimaces | des chansons tristes et lentes | Les enfants rient : ce n’est pas triste.
des blagues, des grimaces | des tours de magie | Les tours de magie étonnent. C’est le travail du magicien.
il s’est mis à l’abri | il s’est endormi dans l’herbe | Le lapin est dans son terrier, pas dans l’herbe.
il s’est mis à l’abri | il s’est perdu | Le lapin est chez lui, dans son terrier : il n’est pas perdu.
l’animal qu’il veut attraper | l’arbre où il va se reposer | On ne se cache pas pour guetter un arbre : il ne s’enfuit pas !
l’animal qu’il veut attraper | sa maman | Le lion se cache pour chasser. Il ne chasse pas sa maman.
l’objet lourd qui retient le bateau | la rame | Avec une rame, on fait avancer la barque. Ici, elle s’arrête.
l’objet lourd qui retient le bateau | le grand tissu que le vent gonfle | Ce tissu, c’est la voile. Elle fait avancer, elle n’arrête pas.
il ne peut pas se protéger | il est caché dans les feuilles | La phrase ne dit pas qu’il est caché. Il est tombé du nid.
il ne peut pas se protéger | il est très fort | Un petit oiseau tombé du nid n’est pas très fort.
un cheval | un carrosse | Le prince galope : un carrosse roule, il ne galope pas.
un cheval | un vélo | Le prince galope : un vélo roule, il ne galope pas.
il en met un peu partout dessus | il le coupe en petites parts | On ne coupe pas un gâteau avec du sucre.
il en met un peu partout dessus | il le cuit | Le sucre glace se met à la fin, quand le gâteau est prêt.
très fatigué | très content | La phrase ne parle pas de joie. Elle parle de dix kilomètres de marche.
très fatigué | très en forme | Après dix kilomètres de marche, on n’est plus en forme.
en faisant très attention | sans regarder où on le pose | Sans regarder, on risque de casser le vase.
en faisant très attention | très vite | La porcelaine casse facilement : il ne faut pas aller vite.
l’attraper de nouveau | le laver dans la machine | On ne court pas pour laver un chapeau.
l’attraper de nouveau | le perdre | On court pour ne pas perdre le chapeau.
elles se courbent | elles brillent | Le vent ne fait pas briller les branches.
elles se courbent | elles fleurissent | Le vent ne fait pas pousser les fleurs.
abîmé, troué par les vers | solide et peint en vert | Le bois est rongé : le pont n’est plus solide.
abîmé, troué par les vers | tout neuf | La phrase dit que c’est un vieux pont.
il est passé en se glissant | il a crié pour faire peur | Un voleur ne veut pas qu’on l’entende.
il est passé en se glissant | il est tombé | La phrase ne dit pas qu’il a eu un accident.
ils marchent dans l’eau | ils dorment sous un arbre | Les enfants ont mis des bottes : ils ne dorment pas.
ils marchent dans l’eau | ils nagent | Une flaque est trop petite pour nager.
elles tournent en l’air | elles brûlent | La phrase parle du vent, pas du feu.
elles tournent en l’air | elles poussent sur les branches | Les feuilles mortes ne poussent plus : elles sont tombées.
des oiseaux | des fleurs | Les fleurs ne font pas de nid.
des oiseaux | des papillons | Les papillons ne font pas de nid.
un grand feu | une fête | On n’appelle pas les pompiers pour arrêter une fête.
un grand feu | une inondation | Une inondation, c’est trop d’eau. Les pompiers n’y ajoutent pas d’eau !
elle fabrique avec des fils | elle casse | L’araignée a besoin de sa toile : elle ne la casse pas.
elle fabrique avec des fils | elle mange une petite mouche | La phrase parle de la toile, pas d’une mouche.
il a vite froid | il a vite chaud | Quand on a chaud, on enlève son gros pull.
il a vite froid | il est grand | Un gros pull ne sert pas à être grand.
de petits fruits bleus | des champignons blancs et ronds | On ne met pas de champignons dans une tarte sucrée.
de petits fruits bleus | des fleurs | On ne fait pas une tarte avec des fleurs.
il transpire | il a soif | Avoir soif ne mouille pas le tee-shirt.
il transpire | il a très froid | Après une course, on n’a pas froid.
des sauts et des culbutes | des chansons pour les enfants | Un acrobate bouge son corps. Il ne chante pas.
des sauts et des culbutes | des grimaces | Les grimaces, c’est le travail du clown.
elle fait attention à ses affaires | elle est malade et reste au lit | La phrase parle d’un cahier propre, pas de maladie.
elle fait attention à ses affaires | elle est rapide | Pour avoir un cahier propre, il ne faut pas aller trop vite.
beaucoup de gens ensemble | un musicien et son instrument | Au concert, le musicien joue. Qui applaudit ?
beaucoup de gens ensemble | une salle vide | Dans une salle vide, personne n’applaudit.
très fort | très court | On se bouche les oreilles : la phrase ne parle pas de durée.
très fort | très doux | Si le bruit est doux, on ne se bouche pas les oreilles.
très mouillé | très propre | Le terrain est plein de boue : il n’est pas propre.
très mouillé | très sec | Il a plu et il y a de la boue : ce n’est pas sec.
elle sort de son lit | elle gèle pendant l’hiver | Si l’eau gèle, elle ne coule plus dans les champs.
elle sort de son lit | elle sèche | Si la rivière sèche, il n’y a plus d’eau. Ici, il y en a trop.
une grande casserole | un balai | On ne mélange pas une potion dans un balai.
une grande casserole | un chapeau pointu | Une potion coulerait à travers un chapeau.
la vitesse | la carapace | Une carapace est dure. Elle n’est pas lente.
la vitesse | la maison | Une maison n’est pas lente : elle ne bouge pas.
un groupe d’animaux | un chien qui garde la maison | Le berger a beaucoup de moutons, pas seulement un chien.
un groupe d’animaux | une cabane | Le berger rassemble des moutons. On ne rassemble pas une cabane.
les jouets qui tournent au-dessus du lit | un téléphone | Un bébé n’a pas de téléphone dans son lit.
les jouets qui tournent au-dessus du lit | une couverture très douce pour dormir | Le bébé regarde le mobile. Il ne dort pas dessous.
le bol où il mange | le panier où il dort | Le chaton a faim, il n’a pas sommeil.
le bol où il mange | son jouet | Le chaton a faim : il ne pense pas à jouer.
la donner aux gens à table | la faire cuire dans la casserole | Le chef goûte la sauce : elle est déjà cuite.
la donner aux gens à table | la jeter | On ne goûte pas une sauce pour la jeter.
des fossés pleins d’eau | des murs très hauts et épais | On ne remplit pas des murs avec de l’eau.
des fossés pleins d’eau | des tours | On ne remplit pas des tours avec de l’eau.
les lettres et les paquets | le journal télévisé du soir | Le journal télévisé se regarde. Il n’entre pas dans une boîte.
les lettres et les paquets | le pain | Le pain, c’est le boulanger qui le vend.
il la ferme à clé | il la peint en rouge | On ne peint pas une porte tous les soirs !
il la ferme à clé | il l’ouvre | Le soir, le musée est fini. Le gardien n’ouvre pas la porte.
il pousse son cri | il mange une souris | La phrase ne parle pas de souris.
il pousse son cri | il vole | Le hibou est perché sur une branche : il ne vole pas.
sans bruit | en courant | Quand on court, on fait du bruit. Ici, personne ne l’entend.
sans bruit | en criant | Quand on crie, tout le monde entend.
il dit qu’elles sont très bonnes | il les jette à la poubelle | Le marchand veut vendre ses tomates : il ne les jette pas.
il dit qu’elles sont très bonnes | il les mange | Le marchand parle aux clients. Il n’a pas la bouche pleine.
il aboie avec une petite voix | il dort en rond dans son panier | Le chien est joyeux parce que Nina rentre : il ne dort pas.
il aboie avec une petite voix | il mange | La phrase ne parle pas de repas. Le chien est content de voir Nina.
le plus jeune | le plus grand | Il est né en dernier : ses frères et sœurs sont souvent plus grands.
le plus jeune | le plus vieux | Il est né en dernier : ses frères et sœurs sont plus vieux.
il lui donne une forme | il le casse | Le potier fabrique des vases. Il ne les casse pas.
il lui donne une forme | il le vend au marché | L’argile est encore molle : le vase n’est pas prêt pour le marché.
un instrument pour voir loin | un livre sur les planètes | Avec un livre, on voit des images. Ici, on voit les vraies étoiles.
un instrument pour voir loin | une loupe | Une loupe sert à voir de petites choses de près.
il avance en glissant sur le sol | il saute de branche en branche | Le serpent est sous les feuilles, pas dans les branches.
il avance en glissant sur le sol | il saute | Un serpent n’a pas de pattes pour sauter.
une forêt très épaisse des pays chauds | un désert de sable où rien ne pousse | Le singe va de branche en branche : il y a beaucoup d’arbres.
une forêt très épaisse des pays chauds | une ville | Dans une ville, un singe ne va pas de branche en branche.
il descend très vite | il monte | On ne monte pas une piste de ski à toute vitesse.
il descend très vite | il s’arrête pour se reposer | Le skieur va à toute vitesse : il ne s’arrête pas.
des coups de vent très forts | des gouttes d’eau très froides | La phrase dit ce que fait le vent. Le vent ne souffle pas de l’eau.
des coups de vent très forts | des nuages | Les nuages ne font pas s’envoler un parapluie.
couvert de poussière | tout mouillé par la pluie | La phrase ne parle pas de pluie. Le livre est resté fermé.
couvert de poussière | tout neuf | La phrase dit que c’est un vieux livre.
celui qui part découvrir des pays | celui qui vend des fruits au marché | Un marchand reste au marché. Ici, il traverse le désert.
celui qui part découvrir des pays | un cuisinier | Un cuisinier prépare les repas. Il ne traverse pas le désert.
très grand, terrible | gentil avec les enfants | La phrase parle de sa faim, pas des enfants.
très grand, terrible | tout petit | Il mange trois poulets d’un coup : ce n’est pas un petit appétit.
un endroit sans soleil | une maison dans la forêt | Le chêne est un arbre. La phrase ne parle pas de maison.
un endroit sans soleil | une rivière | On ne pique-nique pas dans une rivière.
il n’a plus faim | il a encore très faim | S’il avait encore faim, il pourrait avaler autre chose.
il n’a plus faim | il est malade | La phrase ne parle pas de maladie. Tom a bien mangé.
## V9-CE1
déboucher | reboucher | « Reboucher », c’est boucher encore une fois.
décharger | recharger | « Recharger », c’est charger encore une fois.
décoiffer | recoiffer | « Recoiffer », c’est coiffer encore une fois.
déficeler | reficeler | « Reficeler », c’est ficeler encore une fois.
délacer | relacer | « Relacer », c’est lacer encore une fois.
déplier | replier | « Replier », c’est plier encore une fois.
dévisser | revisser | « Revisser », c’est visser encore une fois.
déboutonner | reboutonner | « Reboutonner », c’est boutonner encore une fois.
débrancher | rebrancher | « Rebrancher », c’est brancher encore une fois.
découdre | recoudre | « Recoudre », c’est coudre encore une fois.
dégonfler | regonfler | « Regonfler », c’est gonfler encore une fois.
démonter | remonter | « Remonter », c’est monter encore une fois.
dénouer | renouer | « Renouer », c’est nouer encore une fois.
* | malpropre | « Malpropre », c’est quand on est sale.
* | agréablement | « Agréablement » dit comment on fait une chose. C’est la même famille !
* | certainement | « Certainement » veut dire : bien sûr. C’est la même famille !
* | certitude | Une certitude, c’est une chose dont on est sûr. C’est la même famille !
* | complètement | « Complètement » veut dire : tout à fait. C’est la même famille !
* | compléter | Compléter, c’est ajouter ce qui manque.
* | confortablement | On s’assoit confortablement dans un bon fauteuil. C’est la même famille !
* | confort | Le confort, c’est quand on est bien installé.
* | connaissance | Une connaissance, c’est une chose que l’on sait.
* | connaître | Connaître, c’est savoir qui est quelqu’un.
* | contentement | Le contentement, c’est la joie. C’est la même famille !
* | contenter | Contenter quelqu’un, c’est lui faire plaisir.
* | discrètement | « Discrètement » veut dire : sans se faire voir. C’est la même famille !
* | discrétion | Avoir de la discrétion, c’est ne pas se faire remarquer.
* | bonheur | Le bonheur, c’est une grande joie.
* | heureusement | « Heureusement » veut dire : par chance. C’est la même famille !
* | honnêtement | « Honnêtement » veut dire : sans mentir. C’est la même famille !
* | honnêteté | L’honnêteté, c’est ne pas mentir et ne pas voler.
* | justement | « Justement » est de la même famille. Cherche un petit mot à mettre au début.
* | justice | La justice, c’est quand tout le monde a les mêmes droits.
* | lire | Lire, c’est ce que tu fais avec un livre. C’est la même famille !
* | lisiblement | « Lisiblement » veut dire : bien écrit. C’est la même famille !
* | mangeoire | La mangeoire, c’est là où mangent les animaux.
* | manger | Manger, c’est ce que tu fais à la cantine.
* | paire | Une paire, c’est deux choses qui vont ensemble : une paire de gants.
* | pareil | Pareil, c’est quand il n’y a pas de différence.
* | possibilité | Une possibilité, c’est une chose que l’on peut faire.
* | pouvoir | Pouvoir, c’est être capable de faire.
* | prudemment | « Prudemment » veut dire : en faisant attention. C’est la même famille !
* | prudence | La prudence, c’est faire attention au danger.
* | supporter | Supporter, c’est accepter une chose qui gêne.
* | support | Un support, c’est ce qui tient un objet.
* | également | « Également » veut dire : aussi.
* | égalité | L’égalité, c’est quand tout le monde a la même part.
## V11-CE1
navire | avion | Un avion vole dans le ciel. Il ne va pas sur l’eau.
navire | train | Un train roule sur des rails. Il ne va pas sur l’eau.
discutent | dorment | Quand on dort, on ne parle pas.
discutent | se taisent | « Se taire », c’est ne plus parler. C’est le contraire !
dissimule | lance | Quand on lance un lapin, on le voit bien !
dissimule | montre | Quand on montre le lapin, tout le monde le voit. C’est le contraire !
brave | lent | « Lent » veut dire : qui ne va pas vite. On ne parle pas de vitesse.
compliqué | court | « Court » dit la longueur. Un problème court peut être facile.
médecin | infirmier | L’infirmier soigne aussi, mais c’est un autre métier.
médecin | malade | Le malade, c’est celui que l’on soigne.
abîmé | rangé | Un cahier rangé est à sa place. Il n’est pas déchiré.
abîmé | réparé | Quand c’est réparé, ce n’est plus déchiré. C’est le contraire !
savoureux | froid | « Froid » dit la température. On ne sait pas si c’est bon.
terrifiant | joyeux | Un rire joyeux ne fait pas peur.
terrifiant | léger | Un rire léger est doux. Il ne fait pas peur.
furieux | calme | Quand on est calme, on n’est pas en colère. C’est le contraire !
furieux | content | Quand on est content, on sourit. On n’est pas en colère.
peur | colère | On a une frayeur devant un danger. La colère, c’est quand on est fâché.
peur | joie | La joie, c’est quand on est heureux. Une frayeur ne rend pas heureux.
cruel | doux | Un dragon doux ne fait de mal à personne.
cruel | petit | « Petit » dit la taille. Un petit dragon peut être féroce ou non.
très froid | brûlant | « Brûlant », c’est très chaud. C’est le contraire !
très froid | tiède | « Tiède », c’est un peu chaud. Dans « glacial », il y a « glace ».
verglacée | droite | Une route droite n’a pas de virage. On n’y glisse pas forcément.
verglacée | sèche | Sur une route sèche, on ne glisse pas.
goulu | difficile | Quelqu’un de difficile n’aime pas beaucoup de plats.
goulu | sage | « Sage » dit comment on se tient. On ne parle pas de manger.
monte | descend | « Descendre », c’est aller vers le bas. C’est le contraire !
monte | regarde | Quand on regarde la montagne, on ne bouge pas.
pas rapide | grosse | « Grosse » dit la taille, pas la vitesse.
pas rapide | rapide | « Rapide », c’est qui va vite. C’est le contraire !
splendide | laide | « Laide » veut dire : pas belle. C’est le contraire !
splendide | triste | Quand on est triste, on a envie de pleurer. On ne parle pas de beauté.
souffrant | en forme | Quand on est en forme, on n’est pas malade. C’est le contraire !
souffrant | guéri | Quand on est guéri, on n’est plus malade.
adorable | méchant | Un chaton méchant griffe et mord. Il n’est pas mignon.
adorable | énorme | « Énorme » dit la taille : très, très gros.
trempé | propre | « Propre » veut dire : pas sale. On ne parle pas d’eau.
dîner | jouet | Un jouet, cela ne se mange pas.
dîner | voyage | Un voyage, c’est quand on part loin.
crasseux | rangé | « Rangé » veut dire : tout est à sa place. Il peut y avoir de la poussière.
se sauve | arrive | Quand on arrive, on vient. Le voleur, lui, s’en va.
se sauve | s’arrête | Quand on s’arrête, on ne bouge plus. Le voleur, lui, court.
fini | commencé | Quand on a commencé, il reste encore du travail.
fini | oublié | Un dessin oublié n’est peut-être pas complet.
émouvante | joyeuse | Une histoire joyeuse fait rire. C’est le contraire !
découvert | caché | Quand on cache une pièce, on ne veut pas qu’on la trouve.
découvert | perdu | Quand on a perdu une pièce, on ne l’a plus. C’est le contraire !
abîmé | propre | Un pull propre est bien lavé. Il peut être neuf ou vieux.
rapidement | doucement | Si on roule doucement, on ne va pas vite. C’est le contraire !
rapidement | lentement | Si on roule lentement, on ne va pas vite. C’est le contraire !
vieille | jeune | « Jeune » veut dire : née il n’y a pas longtemps. C’est le contraire !
vieille | petite | « Petite » dit la taille, pas l’âge.
enlève | goûte | Goûter, c’est mettre un peu de plat dans sa bouche.
enlève | mets | Quand je mets du sel, j’en ajoute. C’est presque pareil !
éteins | cherche | Quand je cherche la lumière, elle ne change pas.
éteins | regarde | Quand je regarde la lumière, elle reste allumée.
doux | fondant | Un chocolat peut être amer et fondant en même temps.
doux | noir | « Noir », c’est une couleur. Le chocolat noir est souvent amer.
part | roule | Le train roule aussi quand il arrive.
part | s’arrête | Quand il arrive en gare, le train s’arrête. Cela va ensemble !
distrait | grand | On peut être grand et attentif en même temps.
distrait | sage | On peut être sage et attentif en même temps.
recule | attend | Quand il attend, le bus ne bouge pas. Il ne va pas dans l’autre sens.
recule | roule | Quand il avance, le bus roule. Cela va ensemble !
silencieuse | large | Une rue peut être bruyante et large en même temps.
silencieuse | longue | Une rue peut être bruyante et longue en même temps.
tordue | large | Une route peut être droite et large en même temps.
tordue | longue | Une route peut être droite et longue en même temps.
sort | court | Le chat peut courir pour entrer. Ce n’est pas le contraire.
sort | dort | Quand le chat dort, il ne change pas de place.
difficile | court | Un chemin peut être facile et court en même temps.
difficile | joli | Un chemin peut être facile et joli en même temps.
ouverte | cassée | Une porte peut être fermée et cassée en même temps.
ouverte | grande | Une porte peut être fermée et grande en même temps.
faible | grand | Le lion peut être fort et grand en même temps.
faible | gros | Le lion peut être fort et gros en même temps.
perd | commence | Commencer la course, c’est au début. Gagner, c’est à la fin.
perd | court | Pour gagner, Paul court. Cela va ensemble !
méchant | grand | Un géant peut être gentil et grand en même temps.
méchant | poli | Un géant peut être gentil et poli en même temps.
ennuyeux | drôle | Un film peut être intéressant et drôle en même temps.
ennuyeux | long | Un film peut être intéressant et long en même temps.
triste | gentille | Lina peut être joyeuse et gentille en même temps.
triste | petite | Lina peut être joyeuse et petite en même temps.
étroit | droit | Un chemin peut être large et droit en même temps.
étroit | long | Un chemin peut être large et long en même temps.
légère | grande | Une valise peut être lourde et grande en même temps.
légère | pleine | Une valise pleine est souvent lourde. Cela va ensemble !
dure | collante | Une pâte peut être molle et collante en même temps.
dure | sucrée | Une pâte peut être molle et sucrée en même temps.
descend | tourne | Un ballon peut monter et tourner en même temps.
descend | vole | Quand il monte dans le ciel, le ballon vole. Cela va ensemble !
fermée | cassée | Une fenêtre peut être ouverte et cassée en même temps.
fermée | propre | Une fenêtre peut être ouverte et propre en même temps.
ferme | commence | Quand le magasin ouvre, la journée commence. Cela va ensemble !
ferme | reste | « Rester », c’est ne pas s’en aller. On ne parle pas de la porte.
vide | gros | Un seau peut être plein et gros en même temps.
vide | lourd | Un seau plein est souvent lourd. Cela va ensemble !
impoli | gentil | On peut être poli et gentil en même temps.
impoli | grand | On peut être poli et grand en même temps.
dernier | grand | Le premier coureur peut être grand.
dernier | second | Le second arrive juste après le premier. Qui arrive à la fin ?
peu profonde | claire | L’eau peut être profonde et claire en même temps.
peu profonde | froide | L’eau peut être profonde et froide en même temps.
faible | gentil | Un roi peut être puissant et gentil en même temps.
faible | riche | Un roi peut être puissant et riche en même temps.
pauvre | content | On peut être riche et content en même temps.
pauvre | grand | On peut être riche et grand en même temps.
endormi | calme | Un bébé peut être réveillé et calme en même temps.
endormi | fatigué | Un bébé peut être réveillé et fatigué en même temps.
mouillé | dur | Un sol peut être sec et dur en même temps.
mouillé | propre | Un sol peut être sec et propre en même temps.
claire | froide | Une pièce peut être sombre et froide en même temps.
claire | petite | Une pièce peut être sombre et petite en même temps.
salé | bon | Un gâteau peut être sucré et bon en même temps.
salé | cuit | Un gâteau peut être sucré et cuit en même temps.
capture | lâche | « Lâcher », c’est laisser partir. C’est le contraire !
capture | regarde | Si la lionne regarde seulement, la gazelle peut partir.
étrange | normal | « Normal » veut dire : comme d’habitude. C’est le contraire !
étrange | simple | Un costume simple n’a rien de spécial. Celui du clown étonne.
saute | dort | Quand il dort, le lapin ne bouge pas.
saute | rampe | Ramper, c’est avancer sur le ventre. Le lapin, lui, quitte le sol.
plein de boue | propre | Un sol boueux salit les bottes : il n’est pas propre.
plein de boue | sec | Il pleut : le sol ne peut pas être sec.
bouillante | glacée | « Glacée », c’est très froide. C’est le contraire !
bouillante | salée | « Salée » dit le goût. On ne parle pas de chaleur.
palais | cabane | Une cabane est petite et simple. Un roi n’y habite pas.
palais | jardin | Dans un jardin, il y a des fleurs. Le roi n’y dort pas.
paquet | journal | Un journal, c’est du papier à lire. On n’ouvre pas un journal pour voir ce qu’il cache.
paquet | timbre | Un timbre se colle sur une lettre.
débute | oublie | Quand on oublie la leçon, on ne la fait pas.
débute | termine | « Terminer », c’est arriver à la fin. C’est le contraire !
ravie | déçue | On est déçu quand le cadeau ne plaît pas. C’est le contraire !
ravie | fâchée | Quand on est fâchée, on est en colère. Un cadeau fait plaisir.
hurle | chante | Quand on chante, on fait de la musique avec sa voix.
hurle | chuchote | « Chuchoter », c’est parler tout bas. C’est le contraire !
apeuré | amusé | Quand on est amusé, on rit. Le garçon, lui, a peur.
apeuré | rassuré | Quand on est rassuré, on n’a plus peur. C’est le contraire !
en pagaille | bien rangée | « Bien rangée » : tout est à sa place. C’est le contraire !
en pagaille | propre | « Propre » veut dire : pas sale. On ne sait pas si c’est rangé.
brisé | entier | « Entier » veut dire : il ne manque rien. C’est le contraire !
brisé | neuf | « Neuf » veut dire : on vient de l’acheter.
démoli | bien gardé | Un château bien gardé a des soldats. Ses murs sont debout.
démoli | tout neuf | Un château tout neuf vient d’être construit. C’est le contraire !
flétrie | fraîche | Une fleur fraîche vient d’être cueillie. C’est le contraire !
flétrie | éclose | Une fleur éclose vient de s’ouvrir. Elle est encore belle.
épuisé | joyeux | On est joyeux quand on est content. On ne parle pas de fatigue.
épuisé | reposé | Quand on est reposé, on n’est plus fatigué. C’est le contraire !
puissant | doux | Un bruit doux ne gêne pas les oreilles. C’est le contraire !
gigantesque | ancienne | « Ancienne » veut dire : très vieille. On ne parle pas de la taille.
gais | fâchés | Quand on est fâché, on est en colère.
gais | tristes | Quand on est triste, on a envie de pleurer. C’est le contraire !
doucement | bruyamment | « Bruyamment », c’est avec du bruit. On ne parle pas de vitesse.
doucement | vite | Si Tom marche vite, il arrive tôt. C’est le contraire !
pesamment | légèrement | « Légèrement », c’est sans appuyer. C’est le contraire !
pesamment | vite | « Vite » dit la vitesse. On ne parle pas du poids du géant.
astucieux | grand | « Grand » dit la taille. On peut être malin et petit.
astucieux | naïf | Quelqu’un de naïf croit tout ce qu’on lui dit. C’est le contraire !
commerçant | client | Le client achète. Le marchand vend.
commerçant | voleur | Le voleur prend sans payer. Il ne vend pas de légumes.
sanglote | chante | Quand on chante, on fait de la musique. On n’a pas de larmes.
sanglote | rit | Quand on rit, on est content. C’est le contraire !
creuse | petite | « Petite » dit la taille. Une petite assiette peut être plate.
creuse | plate | Dans une assiette plate, la soupe déborde. C’est le contraire !
fortuné | malade | « Malade » parle de la santé, pas de l’argent.
arrange | casse | Quand on casse le vélo, il ne marche plus. C’est le contraire !
arrange | perd | Quand on perd une chose, on ne sait plus où elle est.
calme | bruyante | « Bruyante », c’est avec beaucoup de bruit. C’est le contraire !
calme | sombre | « Sombre », c’est sans lumière. On ne parle pas de bruit.
garde | ferme | Quand le gardien ferme le musée, la journée est finie.
garde | quitte | « Quitter », c’est s’en aller. Le gardien, lui, reste.
réservée | bavarde | Une fillette bavarde parle beaucoup. C’est le contraire !
réservée | hardie | « Hardie » veut dire : qui ose tout. C’est le contraire !
resserré | large | Sur un chemin large, il y a de la place. C’est le contraire !
resserré | long | Un chemin long peut être large.
## V13-CE1
sens figuré | sens propre | Un film ne casse rien. Tes oreilles sont encore entières ! | Ce film me casse
sens figuré | sens propre | Le problème ne casse pas la tête pour de vrai. Il fait beaucoup réfléchir. | casse-tête
sens figuré | sens propre | Le sang ne devient pas de la glace. La nouvelle fait très peur. | glacé le sang
sens figuré | sens propre | Toutes les têtes sont dures ! Ici, on veut dire que Hugo n’écoute pas. | tête dure
sens figuré | sens propre | Des cordes ne tombent pas du ciel. Il pleut très fort. | Il pleut des cordes
sens figuré | sens propre | Une maison ne ferme pas les yeux. Elle est calme sous la neige. | La maison dort
sens figuré | sens propre | Le ciel ne se fâche pas comme toi. Il va y avoir un orage. | Le ciel est en colère
sens figuré | sens propre | Le velours est un tissu. Une voix n’est pas en tissu : elle est douce. | voix de velours
sens figuré | sens propre | Le soleil n’a pas de mains pour caresser. Il chauffe doucement. | Le soleil caresse
sens figuré | sens propre | Le temps n’a pas de jambes pour courir. Il semble passer vite. | Le temps file
sens figuré | sens propre | Le vent n’a pas de bouche pour crier. Il fait beaucoup de bruit. | Le vent hurle
sens figuré | sens propre | Lina n’est pas partie en fusée ! Elle rêve, elle n’écoute pas. | dans la lune
sens figuré | sens propre | Un cœur n’est pas en pierre. On veut dire que mon frère est dur avec les autres. | cœur de pierre
sens figuré | sens propre | Tom n’est pas aussi grand que le ciel ! Il rêve. | la tête dans les nuages
sens figuré | sens propre | On ne grimpe pas sur ces cadeaux. Il y en a beaucoup, c’est tout. | Une montagne de cadeaux
sens figuré | sens propre | Zoé n’a pas une tête d’éléphant ! Elle se souvient de tout. | mémoire d’éléphant
elle est née peu à peu | elle a disparu | Si l’idée avait disparu, elle ne serait plus dans sa tête.
elle est née peu à peu | elle a poussé comme une graine | Une graine pousse dans la terre. Une idée n’a pas de racines.
elle grandit | elle descend | Descendre, c’est aller vers le bas. Monter, c’est aller vers le haut.
elle grandit | elle grimpe à l’échelle | La colère n’a pas de jambes pour grimper à une échelle.
elle fait un bruit sourd de colère | elle chante | Quand on gronde, on n’est pas content. On ne chante pas.
elle fait un bruit sourd de colère | elle punit | Les parents grondent et punissent. La foule, elle, ne punit personne.
elle semble surveiller | elle ne dort pas | La lune n’est pas une personne : elle ne dort jamais pour de vrai.
elle semble surveiller | elle se lève | La lune est déjà au-dessus de la ville.
une couche qui couvre tout | un drap | Un drap est sur un lit. Ici, c’est de la neige.
une couche qui couvre tout | un vêtement chaud | Un village ne porte pas de vêtement. Et la neige est froide !
elle est calme | elle ronfle | Quand on ronfle, on fait du bruit. Une rivière qui dort n’en fait pas.
elle est calme | elle se couche | Une rivière n’a pas de lit avec des draps !
elle fait des virages | elle mord | Le serpent mord, mais une route n’a pas de dents.
elle fait des virages | elle rampe | Le serpent rampe, mais une route ne bouge pas.
elle commence à s’animer | elle ouvre les yeux | Une ville n’a pas d’yeux. Que se passe-t-il dans les rues le matin ?
elle commence à s’animer | elle s’endort | « S’endormir », c’est le contraire de « s’éveiller ».
il s’est entendu d’un coup | il a bondi | Un bruit n’a pas de pattes pour bondir.
il s’est entendu d’un coup | il m’a mordu | Un bruit n’a pas de dents pour mordre.
très douce | en tissu | Le velours est un tissu, mais le chat a de vrais poils.
très douce | très chaude | Pense au velours : que sent ta main quand elle le touche ?
il pleut | il crie | Quand on pleure, des gouttes coulent. Crier ne mouille pas.
il pleut | il est triste | Le ciel n’a pas de chagrin. Que voit-on couler ?
il brûle tout | il mange | Le feu n’a pas de bouche pour manger des arbres.
il brûle tout | il éteint | On éteint le feu avec de l’eau. Le feu n’éteint rien.
il était très tendre | il a brûlé | Un gâteau brûlé est dur et amer.
il était très tendre | il a coulé | La glace fond et coule. Un gâteau ne coule pas.
il se couvre | il met un manteau | Un jardin ne porte pas de manteau.
il se couvre | il se lave | S’habiller et se laver, ce n’est pas la même chose.
il fait un bruit doux et régulier | il est cassé | Un moteur cassé ne tourne plus ou fait un vilain bruit.
il fait un bruit doux et régulier | il fait comme un chat | Un moteur n’est pas un chat. Pense au bruit que fait un chat content.
il arrive bientôt | il casse la porte | Frapper à la porte, c’est toquer. On ne casse rien.
il arrive bientôt | il toque à la porte | Le printemps est une saison : il n’a pas de main pour toquer.
il a augmenté | il est monté à l’arbre | Un prix ne monte pas aux arbres ! Les fraises coûtent plus cher.
il a augmenté | il est tombé | Quand on grimpe, on va vers le haut. Tomber, c’est le contraire.
il fait un joli bruit | il fait un concert | Un ruisseau n’a pas de musiciens. Écoute l’eau sur les pierres.
il fait un joli bruit | il pleure | Quand on chante, on n’est pas triste.
il est partout | il est roi | Le silence n’a pas de couronne. Que fait un roi dans son pays ?
il est partout | il pleut | Il ne pleut pas dans une classe ! La phrase parle de silence.
il disparaît à l’horizon | il s’allonge | Le soleil est rond : il ne s’allonge pas.
il disparaît à l’horizon | il va au lit | Le soleil n’a pas de lit. Que voit-on le soir ?
il s’écoule | il marche | Le temps n’a pas de jambes pour marcher.
il s’écoule | il traverse la rue | Le temps n’est pas une personne qui traverse la rue.
il fait un bruit aigu | il appelle un chien | Le vent n’a pas de chien à appeler !
il fait un bruit aigu | il joue d’un sifflet | Le vent n’a pas de bouche pour jouer d’un sifflet.
pleine de choses | avec beaucoup d’argent | Une histoire n’a pas de porte-monnaie.
pleine de choses | très chère | On n’achète pas l’histoire d’un château.
elles bougent dans tous les sens | elles chantent | Danser, c’est avec le corps. Chanter, c’est avec la voix.
elles bougent dans tous les sens | elles font un spectacle | Les feuilles ne sont pas des artistes. C’est le vent qui les pousse.
il ne trouve pas quoi dire | il a perdu ses livres | La phrase parle de mots, pas de livres.
il ne trouve pas quoi dire | il oublie son nom | Il connaît son nom. Ce sont les mots pour parler qui ne viennent pas.
elles frappent fort | elles boudent | Quand on boude, on ne bouge plus. Les vagues, elles, tapent.
elles frappent fort | elles crient | Les vagues n’ont pas de bouche pour crier.
il le lit avec passion | il le déchire | Si Lucas déchire son livre, il ne connaîtra pas la fin.
il le lit avec passion | il le mange | Un livre ne se mange pas !
elle s’énerve très vite | elle court vite | Les nerfs ne font pas courir. On parle de son humeur.
elle s’énerve très vite | elle est blessée | Ma sœur n’a pas mal. On parle de son humeur.
il bat très vite | il frappe quelqu’un | Un cœur n’a pas de poings pour frapper.
il bat très vite | il s’arrête | Si le cœur s’arrête, il ne bat plus.
une très grande faim | un loup affamé | Mon père n’est pas un loup ! Pense à ce qu’un loup peut manger.
une très grande faim | un petit creux | Un petit creux, c’est quand on a un peu faim. Un loup mange beaucoup.
une grande quantité | une goutte | Un torrent, c’est beaucoup d’eau. Une goutte, c’est très peu.
une grande quantité | une rivière de montagne | Il n’y a pas de vraie rivière sur ses joues !
une grande quantité qui arrive d’un coup | un nuage | Un nuage apporte la pluie. Une vague, c’est autre chose.
une grande quantité qui arrive d’un coup | une vague de la mer | La mer ne recouvre pas la France ! Ici, on parle de froid.
## V18-CE1
* | Autrefois, nous irons à la mer. | « Autrefois », c’était il y a longtemps. « Nous irons », c’est plus tard.
* | Je mets mes chaussures autrefois. | « Autrefois », c’était il y a longtemps. « Je mets », c’est maintenant.
* | J’ai rangé une averse dans mon sac. | Une averse, c’est de la pluie. On ne range pas la pluie dans un sac.
* | Une averse a réparé le toit. | Une averse, c’est de la pluie. La pluie ne répare rien.
* | Je bois un verre courageux. | Un verre n’a jamais peur : il ne peut pas être courageux.
* | Le caillou courageux est gris. | Un caillou n’a jamais peur : il ne peut pas être courageux.
* | Zoé est généreuse : elle a froid. | Avoir froid, cela ne dit pas si Zoé est généreuse.
* | Zoé est généreuse : elle garde tout. | Quand on est généreux, on ne garde pas tout pour soi.
* | Je mange une niche. | Une niche, c’est la maison du chien. Cela ne se mange pas !
* | Le poisson nage dans sa niche. | Une niche, c’est la maison du chien, pas celle du poisson.
* | Je recule ma soupe avec une cuillère. | Reculer, c’est aller en arrière. Avec une cuillère, on remue la soupe.
* | Le gâteau recule dans le four. | Reculer, c’est aller en arrière. Un gâteau ne bouge pas tout seul.
faire comprendre | changer la règle | Quand on explique la règle, elle reste la même.
faire comprendre | poser une question | Celui qui pose une question ne sait pas. Elle, elle connaît la règle.
qui casse facilement | qui coûte cher | Un vase peut être fragile et ne pas coûter cher.
qui casse facilement | qui est très lourd | Un verre est fragile et il n’est pas lourd.
courir très vite | dormir debout | Un cheval qui galope bouge beaucoup : il ne dort pas.
courir très vite | marcher lentement | Au galop, le cheval est pressé : il ne va pas lentement.
parler tout bas | ne rien dire | Si on ne dit rien, on n’a pas besoin de venir à l’oreille.
parler tout bas | parler très fort | À l’oreille, on ne parle pas fort : cela ferait mal !
très fatigué | très content | On est épuisé après un gros effort. On ne parle pas de joie.
très fatigué | un peu fâché | On est épuisé après un gros effort. On ne parle pas de colère.
pas large | pas long | Un chemin étroit peut être très long.
pas large | pas propre | Un chemin étroit peut être propre ou sale.
`);
/* au CM1 et au CM2, une carte cherche d'abord ses propres raisons, puis celles communes aux deux (« ## V2-CM »), puis celles du CE2 : beaucoup d'exercices sont les mêmes */
function vocabCarte(x){ const f=x.id.split('-')[0]; for(const id of x.niv==='CM1'||x.niv==='CM2'?[x.id,f+'-CM',f+'-CE2']:[x.id]){ const k=id+'|'+x.r+'|'+x.w, i=(VOCAB_ICI[k]||[]).find(z=>(x.p+' '+x.ask).includes(z[0])), m=i?i[1]:VOCAB[k]||VOCAB[id+'|*|'+x.w]; if(m) return m; } return ''; }
