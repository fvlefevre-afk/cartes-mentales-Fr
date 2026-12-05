"""Mots des cartes d'orthographe du CP (O1 à O5) et du CE1 (O6 à O10) (05/12/2026) : {x} marque les lettres à trouver (« la ja{m}be »).
Mots courants du CP au CE1 (relus un par un ; fréquence Manulex vérifiée par `o_cp_ce1.py --frequences`)."""
L = lambda s: [x.strip() for x in s.strip().split("\n") if x.strip()]
# ---------------- nasales : m devant b, p ; n ailleurs
NAS_M = L("""
une ja{m}be
une cha{m}bre
il to{m}be
une o{m}bre
un no{m}bre
une po{m}pe
un po{m}pier
le ja{m}bon
un ta{m}bour
un ti{m}bre
une tro{m}pette
co{m}pter
la ca{m}pagne
une a{m}poule
un va{m}pire
une te{m}pête
se{m}bler
ense{m}ble
nove{m}bre
déce{m}bre
septe{m}bre
e{m}brasser
e{m}porter
re{m}plir
si{m}ple
i{m}primer
i{m}possible
co{m}bien
une colo{m}be
un plo{m}bier
un tro{m}bone
une ra{m}pe
une fra{m}boise
e{m}pêcher
tre{m}per
un exe{m}ple
co{m}prendre
une co{m}ptine
une co{m}pote
un co{m}bat
so{m}bre
un cha{m}pion
un cha{m}pignon
le ca{m}ping
un la{m}padaire
ga{m}bader
un tra{m}poline
e{m}baller
co{m}plet
i{m}portant
i{m}patient
le te{m}ps
un po{m}pon
tre{m}bler
une a{m}bulance
un te{m}ple
un ja{m}bage
une a{m}poule électrique
e{m}prunter
un ti{m}bre-poste
""")
NAS_M = [x for x in NAS_M if x not in ("une a{m}poule électrique", "un ti{m}bre-poste", "un ja{m}bage")]
NAS_N = L("""
la mo{n}tagne
le pa{n}talon
un e{n}fant
le mo{n}de
la ro{n}de
un co{n}te
un ba{n}c
cha{n}ter
da{n}ser
le me{n}ton
le mouto{n}
se{n}tir
pre{n}dre
un ga{n}t
une ta{n}te
un po{n}t
bo{n}jour
un lapi{n}
un sapi{n}
le mati{n}
le jardi{n}
un trai{n}
le pai{n}
i{n}viter
vi{n}gt
le li{n}ge
un si{n}ge
une pe{n}dule
pe{n}ser
un o{n}cle
lo{n}gue
une mo{n}tre
ma{n}ger
co{n}tent
la la{n}gue
un a{n}ge
une ora{n}ge
un élépha{n}t
un serpe{n}t
une ave{n}ture
ra{n}ger
une cha{n}son
un gla{n}d
la via{n}de
le ve{n}tre
un i{n}secte
te{n}dre
ve{n}dre
le lu{n}di
la ma{n}che
une bra{n}che
un dime{n}che
un ca{n}ard
une fo{n}taine
le pri{n}temps
une ce{n}taine
""")
NAS_N = [x for x in NAS_N if x != "un dime{n}che"]
# ---------------- lettre finale muette : (groupe, lettre, preuve)
MUET_ADJ = [("un chat gri{s}", "grise"), ("un pull ver{t}", "verte"), ("un sac lour{d}", "lourde"), ("un ballon ron{d}", "ronde"), ("un lion for{t}", "forte"), ("un mur hau{t}", "haute"),
 ("un chemin cour{t}", "courte"), ("un garçon conten{t}", "contente"), ("un chien gourman{d}", "gourmande"), ("un loup méchan{t}", "méchante"), ("un escargot len{t}", "lente"),
 ("un plat chau{d}", "chaude"), ("un vent froi{d}", "froide"), ("un mur blan{c}", "blanche"), ("un serpent lon{g}", "longue"), ("un chemin droi{t}", "droite"), ("un repas parfai{t}", "parfaite"),
 ("il est mauvai{s}", "mauvaise"), ("un livre françai{s}", "française"), ("un mur ba{s}", "basse"), ("un chat gra{s}", "grasse"), ("un pull épai{s}", "épaisse"), ("un monstre lai{d}", "laide"),
 ("un enfant bavar{d}", "bavarde"), ("un chemin étroi{t}", "étroite"), ("il est gro{s}", "grosse"), ("un petit chat", None), ("il est gran{d}", "grande"), ("il est peti{t}", "petite"),
 ("un chat noi{r}", None), ("un fruit mûr", None), ("un ami prudent", None), ("un singe savan{t}", "savante"), ("un clown amusan{t}", "amusante"), ("un bébé charman{t}", "charmante"),
 ("un garçon intelligen{t}", "intelligente"), ("un lit confortable", None), ("un ami absen{t}", "absente"), ("un ours géan{t}", "géante"), ("un chien obéissan{t}", "obéissante"),
 ("un nez ron{d}", "ronde"), ("un ciel gri{s}", "grise"), ("un loup gourman{d}", "gourmande"), ("un garçon blon{d}", "blonde"), ("un oncle anglai{s}", "anglaise"),
 ("un fromage frai{s}", "fraîche"), ("un drap blan{c}", "blanche"), ("un clown content", None), ("un pont étroit", None), ("un cri stri{d}ent", None), ("un vélo neu{f}", None)]
MUET_ADJ = [(a, b) for a, b in MUET_ADJ if b]
MUET_NOM = [("le lai{t}", "le laitier"), ("une den{t}", "le dentiste"), ("le spor{t}", "sportif"), ("le bor{d}", "border"), ("le chan{t}", "chanter"), ("un sau{t}", "sauter"),
 ("le galo{p}", "galoper"), ("un trico{t}", "tricoter"), ("le ri{z}", "la rizière"), ("un po{t}", "le potier"), ("le cho{c}olat", None), ("le ven{t}", "venteux"), ("le do{s}", "le dossier"),
 ("un tapi{s}", "tapisser"), ("un raba{t}", None), ("un ban{c}", "la banquette"), ("le retar{d}", "retarder"), ("le regar{d}", "regarder"), ("un bon{d}", "bondir"), ("le plom{b}", "le plombier"),
 ("un sanglo{t}", "sangloter"), ("le tro{t}", "trotter"), ("un ta{s}", "tasser"), ("un toi{t}", "la toiture"), ("un frui{t}", "fruitier"), ("le galo{p} du cheval", None), ("un mo{t}", None),
 ("un cha{t}", "la chatte"), ("un ra{t}", "le raton"), ("un éclai{r}", None), ("un ron{d}", "arrondir"), ("le respec{t}", None),
 ("un bavar{d}", None), ("un goû{t}", "goûter"), ("un clou", None), ("un bou{t}", None), ("un débu{t}", "débuter"), ("un concer{t}", None), ("un parfu{m}", None), ("un poin{g}", None),
 ("le froi{d}", "froide"), ("un éclat", None), ("le tou{t}", None), ("le transpor{t}", "transporter"), ("un écri{t}", "écrite"), ("un cou{p}", "couper"), ("le nor{d}", "nordique"),
 ("un loup", None), ("un dra{p}", "le drapeau"), ("le haricot", None), ("un gran{d}", None), ("un enfan{t}", "enfantin"), ("un marchan{d}", "la marchande"),
 ("un renar{d}", "le renardeau"), ("un camp", None), ("un ven{t}", None), ("le som{m}et", None)]
MUET_NOM = [(a, b) for a, b in MUET_NOM if b]
# ---------------- s et c
S_Z = L("""
une ro{s}e
une mai{s}on
la cui{s}ine
un oi{s}eau
une chemi{s}e
une ceri{s}e
une vali{s}e
un va{s}e
un mu{s}ée
un rai{s}in
un voi{s}in
un cou{s}in
une frai{s}e
une frambo{i}se
une ardoi{s}e
une blou{s}e
le poi{s}on
une sai{s}on
une pri{s}on
un tré{s}or
le dé{s}ert
un vi{s}age
une u{s}ine
une me{s}ure
une bi{s}e
une cho{s}e
un ro{s}ier
une mé{s}ange
une pelou{s}e
un maga{s}in
une cri{s}e
une pau{s}e
la ba{s}e
une ca{s}e
un ra{s}oir
une cou{s}ine
des ci{s}eaux
pe{s}er
po{s}er
une phra{s}e
une fu{s}ée
un pré{s}ent
une ru{s}e
une voi{s}ine
une tondeu{s}e
un ble{s}sé
le ga{s}on
une bi{s}cotte
un ba{s}ilic
une ro{s}ée
la ci{s}aille
un pay{s}an
une é{s}aison
""")
S_Z = [x for x in S_Z if x not in ("une frambo{i}se", "un ble{s}sé", "le ga{s}on", "une bi{s}cotte", "un ba{s}ilic", "la ci{s}aille", "une é{s}aison", "un pay{s}an")]
S_SS = L("""
un poi{ss}on
une ta{ss}e
une cai{ss}e
une bro{ss}e
une boi{ss}on
un ba{ss}in
un cou{ss}in
un de{ss}in
un de{ss}ert
la mou{ss}e
une cla{ss}e
gli{ss}er
lai{ss}er
pa{ss}er
ca{ss}er
pou{ss}er
tou{ss}er
une a{ss}iette
un rui{ss}eau
une sauci{ss}e
un héri{ss}on
la pare{ss}e
la vite{ss}e
une prince{ss}e
la maître{ss}e
une adre{ss}e
un chau{ss}on
une cha{ss}e
un bo{ss}u
la gro{ss}e
une ki{ss}ette
une pa{ss}oire
une ca{ss}erole
un pa{ss}age
pre{ss}é
a{ss}is
un ca{ss}is
une bo{ss}e
le de{ss}ous
une ca{ss}ette
une ma{ss}e
une bai{ss}e
""")
S_SS = [x for x in S_SS if x not in ("un bo{ss}u", "la gro{ss}e", "une ki{ss}ette", "une bai{ss}e")]
C_S = L("""
une {c}erise
un {c}itron
le {c}inéma
le {c}irque
le {c}iel
un {c}il
une {c}einture
{c}ent
un {c}erf
un {c}ercle
le {c}entre
une {c}ible
une {c}igale
une {c}igogne
une {c}itrouille
une gla{c}e
le pou{c}e
la sau{c}e
la pla{c}e
la poli{c}e
une pu{c}e
mer{c}i
voi{c}i
i{c}i
fa{c}ile
un la{c}et
une ra{c}ine
un méde{c}in
une bi{c}yclette
une piè{c}e
une niè{c}e
le {c}erveau
une fa{c}e
un pin{c}eau
une é{c}orce
dou{c}e
un an{c}ien
un exer{c}ice
la {c}uisine
""")
C_S = [x for x in C_S if x not in ("une é{c}orce", "la {c}uisine")]
C_K = L("""
un {c}adeau
un {c}anard
le {c}afé
une {c}arotte
un {c}astor
un {c}ochon
la {c}olle
un {c}opain
une {c}ulotte
un {c}ube
une é{c}ole
un {c}abane
un {c}orbeau
un {c}oq
le {c}ou
un {c}outeau
une {c}ouleur
un {c}amion
la {c}aisse
le {c}oton
un {c}olis
la {c}ompote
un {c}oude
la {c}ourse
une {c}orde
un {c}artable
un {c}ahier
une {c}asquette
un {c}arré
un é{c}ureuil
un {c}ostume
un {c}urieux
""")
C_K = [x.replace("un {c}abane", "une {c}abane") for x in C_K if x != "un {c}urieux"]
C_CED = L("""
un gar{ç}on
une le{ç}on
un ma{ç}on
un gla{ç}on
un hame{ç}on
re{ç}u
une fa{ç}ade
{ç}a va
fran{ç}ais
une balan{ç}oire
un lima{ç}on
un cale{ç}on
dé{ç}u
nous commen{ç}ons
nous lan{ç}ons
nous avan{ç}ons
nous pla{ç}ons
il lan{ç}ait
il avan{ç}ait
elle commen{ç}ait
nous effa{ç}ons
nous agen{ç}ons
un sou{ç}on
nous re{ç}evons
""")
C_CED = [x for x in C_CED if x not in ("nous agen{ç}ons", "un sou{ç}on", "nous re{ç}evons")]
# ---------------- g
G_G = L("""
une {g}are
un {g}âteau
une {g}omme
la {g}orge
le {g}oûter
un {g}ant
un {g}arage
un {g}arçon
un {g}orille
un lé{g}ume
une fi{g}ure
une {g}outte
une {g}ourde
le {g}azon
un {g}oéland
un {g}obelet
un ma{g}asin
un wa{g}on
un dra{g}on
un escar{g}ot
un kan{g}ourou
re{g}arder
ri{g}oler
une {g}alette
un {g}alop
une {g}uirlande
le {g}oût
une {g}rotte
une {g}orgée
un {g}amin
un {g}aufre
une ba{g}arre
la {g}auche
un {g}ardien
une {g}alerie
une ci{g}ale
un lé{g}o
""")
G_G = [x.replace("un {g}aufre", "une {g}aufre") for x in G_G if x not in ("une {g}uirlande", "un lé{g}o", "une {g}alerie")]
G_J = L("""
une {g}irafe
un {g}ilet
{g}entil
un {g}enou
un {g}éant
un {g}endarme
le {g}ymnase
une ima{g}e
une oran{g}e
une pa{g}e
une pla{g}e
un nua{g}e
un sin{g}e
le lin{g}e
une ca{g}e
la nei{g}e
man{g}er
ran{g}er
na{g}er
bou{g}er
un piè{g}e
une bou{g}ie
une auber{g}ine
la {g}elée
le {g}el
un {g}énie
sa{g}e
un éta{g}e
le froma{g}e
un villa{g}e
un voya{g}e
un visa{g}e
le pota{g}e
le collè{g}e
une {g}irouette
un ma{g}icien
le dan{g}er
une lan{g}ue
""")
G_J = [x for x in G_J if x != "une lan{g}ue"]
G_GU = L("""
une {gu}itare
une {gu}êpe
un {gu}ide
une {gu}irlande
une ba{gu}e
une va{gu}e
une fi{gu}e
la lan{gu}e
la fati{gu}e
un {gu}épard
le {gu}idon
dé{gu}iser
une ba{gu}ette
lon{gu}e
la {gu}erre
un {gu}ichet
une man{gu}e
une merin{gu}e
{gu}érir
une bla{gu}e
un mu{gu}et
une {gu}enon
une di{gu}e
une dra{gu}e
une co{gu}e
une dé{gu}stion
""")
G_GU = [x for x in G_GU if x not in ("une dra{gu}e", "une co{gu}e", "une dé{gu}stion")]
G_GE = L("""
un pi{ge}on
une na{ge}oire
un bour{ge}on
un plon{ge}on
une man{ge}oire
une oran{ge}ade
coura{ge}ux
nous man{ge}ons
nous ran{ge}ons
nous na{ge}ons
nous bou{ge}ons
nous plon{ge}ons
nous parta{ge}ons
nous chan{ge}ons
nous voya{ge}ons
nous ron{ge}ons
il man{ge}ait
elle na{ge}ait
il ran{ge}ait
elle bou{ge}ait
il plon{ge}ait
elle parta{ge}ait
il chan{ge}ait
ils voya{ge}aient
nous arran{ge}ons
nous déména{ge}ons
nous na{ge}ons vite
il nei{ge}ait
nous jon{ge}ons
""")
G_GE = [x for x in G_GE if x not in ("nous na{ge}ons vite", "nous jon{ge}ons")]
# ---------------- accents
E_AIGU = L("""
une {é}toile
un {é}léphant
un caf{é}
une {é}p{é}e
une f{é}e
la pur{é}e
une journ{é}e
un v{é}lo
le cin{é}ma
la m{é}t{é}o
un num{é}ro
un d{é}
une cl{é}
un pr{é}
le bl{é}
le th{é}
un {é}cureuil
une {é}charpe
une {é}ponge
un {é}tage
une {é}paule
un h{é}risson
un carr{é}
le c{ô}t{é}
une poup{é}e
une fus{é}e
un mus{é}e
une ann{é}e
une soir{é}e
la mar{é}e
une id{é}e
un {é}picier
r{é}pondre
pr{é}parer
le r{é}veil
le t{é}l{é}phone
un {é}t{é}
une {é}glise
un m{é}decin
d{é}jeuner
""")
E_AIGU = [x for x in E_AIGU if x not in ("une {é}p{é}e", "la m{é}t{é}o", "le c{ô}t{é}", "le t{é}l{é}phone", "un {é}t{é}")]
E_GRAVE = L("""
le p{è}re
le fr{è}re
un {é}l{è}ve
une ch{è}vre
une pi{è}ce
la cr{è}me
une l{è}vre
une fl{è}che
une sorci{è}re
une rivi{è}re
la lumi{è}re
la fi{è}vre
la col{è}re
un z{è}bre
une r{è}gle
un si{è}cle
un po{è}me
un probl{è}me
la deuxi{è}me
la troisi{è}me
tr{è}s
apr{è}s
pr{è}s
derri{è}re
la premi{è}re
la derni{è}re
une ni{è}ce
il ach{è}te
il se l{è}ve
une esp{è}ce
un mod{è}le
fid{è}le
un h{é}licopt{è}re
une panth{è}re
une cuill{è}re
une barri{è}re
la mati{è}re
une boulang{è}re
une fermi{è}re
une premi{è}re fois
""")
E_GRAVE = [x for x in E_GRAVE if x not in ("un {é}l{è}ve", "un h{é}licopt{è}re", "une premi{è}re fois")]
E_CIRC = L("""
une f{ê}te
une for{ê}t
une fen{ê}tre
une b{ê}te
une cr{ê}pe
un r{ê}ve
une p{ê}che
m{ê}me
un arr{ê}t
une gu{ê}pe
une temp{ê}te
pr{ê}t
{ê}tre
un ch{ê}ne
un h{ê}tre
honn{ê}te
une qu{ê}te
un p{ê}cheur
r{ê}ver
une b{ê}tise
t{ê}tu
un v{ê}tement
g{ê}ner
un anc{ê}tre
une b{ê}che
emp{ê}cher
une cr{ê}te
pr{ê}ter
la t{ê}te
une enqu{ê}te
arr{ê}ter
une conqu{ê}te
une ar{ê}te
la gr{ê}le
une cr{ê}perie
m{ê}ler
un pr{ê}tre
""")
E_SANS = L("""
un v{e}rre
la t{e}rre
une b{e}lle fleur
un s{e}rpent
m{e}rci
ch{e}rcher
une f{e}rme
une v{e}ste
le v{e}ntre
une p{e}rle
un b{e}rger
de l’h{e}rbe
un {e}scargot
une {e}scalade
une p{e}lle
une t{e}rrasse
un cou{v}ercle
une {e}rreur
une ch{e}rcheuse
une s{e}rviette
la v{e}rdure
un m{e}rle
une {e}spèce
un ins{e}cte
un qu{e}stion
une for{e}st
une ass{e}tte
un c{e}rcle
le d{e}ssert
un d{e}ssin
p{e}rdre
un c{e}rf
une p{e}rsonne
un b{e}rceau
le d{e}rnier
une rec{e}tte
une assi{e}tte
une bagu{e}tte
une fill{e}tte
une tromp{e}tte
une nois{e}tte
une chauss{e}tte
c{e}rtain
""")
E_SANS = [x for x in E_SANS if x not in ("un cou{v}ercle", "une ch{e}rcheuse", "une {e}spèce", "un qu{e}stion", "une for{e}st", "une ass{e}tte", "une {e}scalade")]
