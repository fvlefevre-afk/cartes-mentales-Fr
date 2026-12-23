/* Impression des cartes, deux par feuille (bloc IMPRESSION-CARTES, impression_cartes.py) : le même essai dans les cartes de français et de maths.
   Usage : NODE_PATH=$(npm root -g) node verifier_impression.mjs [--classe=CM1] [--garder=<dossier>] [--fichier=<page.html>]
   Ouvre la fenêtre par les vrais boutons, fabrique le PDF de chaque classe (toutes les cartes, y compris fermées et à l'essai) et contrôle :
   A4 portrait, nombre de feuilles, deux cartes par feuille, rien de coupé ni de vide, couleurs, erreurs JavaScript, nombre impair, carte en double,
   écran remis comme avant, autres impressions inchangées, boutons absents chez l'élève. pdfinfo, pdftotext et pdftoppm (poppler) sont nécessaires. */
import {createRequire} from "module";
import fs from "fs";import path from "path";import os from "os";import {execFileSync} from "child_process";import {fileURLToPath,pathToFileURL} from "url";
const {chromium}=createRequire(import.meta.url)(process.env.NODE_PATH?path.join(process.env.NODE_PATH.split(":")[0],"playwright"):"playwright");
const ICI=path.dirname(fileURLToPath(import.meta.url)),opt=n=>(process.argv.find(a=>a.startsWith("--"+n+"="))||"").split("=").slice(1).join("=");
const FICHIER=opt("fichier")||path.join(ICI,"..","index.html"),URL_=pathToFileURL(FICHIER).href,MATHS=path.basename(ICI)==="outils-dev",PRE=MATHS?"maths":"francais";
const EMPREINTE=fs.readFileSync(FICHIER,"utf8").match(/const MDP_ENS="([0-9a-f]+)"/)[1];
const DOS=opt("garder")||fs.mkdtempSync(path.join(os.tmpdir(),"impr-"));fs.mkdirSync(DOS,{recursive:true});
let faux=0;const dire=(ok,t)=>{if(!ok)faux++;console.log((ok?"✓ ":"✗ ")+t);};
const nav=await chromium.launch();
async function page(ens,media){const c=await nav.newContext({viewport:{width:1366,height:768},reducedMotion:"reduce"});
 await c.addInitScript(([p,e])=>{if(e)try{sessionStorage.setItem(p+"-enseignant",e);}catch(x){}window.__impr=0;window.print=()=>{window.__impr++;};},[PRE,ens?EMPREINTE:""]);
 const p=await c.newPage();p.err=[];p.on("pageerror",e=>p.err.push(e.message));p.on("console",m=>{if(m.type()==="error"&&!/couleurs-classes/.test((m.location()||{}).url||""))p.err.push(m.text());});await p.goto(URL_);await p.waitForTimeout(300);return p;}
const pdf=async(p,nom)=>{const f=path.join(DOS,nom+".pdf");await p.pdf({path:f,preferCSSPageSize:true,printBackground:true});const i=execFileSync("pdfinfo",[f]).toString();
 return {f,n:+i.match(/Pages:\s+(\d+)/)[1],taille:i.match(/Page size:\s+([\d.]+) x ([\d.]+)/).slice(1).map(Number)};};
/* le PDF lui-même : place occupée par chaque carte sur le papier (le navigateur peut rétrécir une page trop large sans le dire) */
const papier=(x,R)=>{const b=execFileSync("pdftoppm",["-r","50.8","-gray",x.f],{maxBuffer:1<<28}),E=[];let o=0;
 R.forEach((d,k)=>{const m=b.subarray(o,o+40).toString("latin1").match(/^P5\s+(\d+)\s+(\d+)\s+255\s/);if(!m){E.push("page "+(k+1)+" absente");return;}const W=+m[1],H=+m[2],p=b.subarray(o+m[0].length,o+m[0].length+W*H);o+=m[0].length+W*H;
  d.forEach((id,j)=>{const y0=j?300:0,y1=j?H:292;let g=W,D=0,h=H,B=0;for(let y=y0;y<y1;y++)for(let c=0;c<W;c++)if(p[y*W+c]<254){if(c<g)g=c;if(c>D)D=c;if(y<h)h=y;if(y>B)B=y;}
   const v=[g/2,D/2,h/2-(j?148.5:0),B/2-(j?148.5:0)].map(Math.round);if(Math.abs(v[0]-8)>1.5||Math.abs(v[1]-202)>1.5||Math.abs(v[2]-10)>1.5||Math.abs(v[3]-139)>1.5)E.push("page "+(k+1)+", "+id+" : occupe "+v.join(" ")+" mm");});});return E;};
const lancer=async p=>{const k=await p.evaluate(()=>window.__impr);await p.click("#impDlg [data-im-ok]");await p.waitForFunction(k=>window.__impr>k,k,{timeout:60000});};
/* contrôle de chaque carte telle qu'elle est mise en page pour le papier */
const controler=p=>p.evaluate(()=>{const MM=96/25.4,E=[],R=[];const F=[...document.querySelectorAll("#impFeuilles .im-f")];
 F.forEach((f,k)=>{const rf=f.getBoundingClientRect(),D=[...f.querySelectorAll(".im-d")];R.push(D.map(d=>d.dataset.carte));
  if(Math.abs(rf.width-210*MM)>1||Math.abs(rf.height-296.5*MM)>1)E.push("feuille "+k+" : "+rf.width+" × "+rf.height);
  if(Math.abs(rf.top-k*296.5*MM-F[0].getBoundingClientRect().top)>1.5)E.push("feuille "+k+" décalée");
  D.forEach((d,j)=>{const id=d.dataset.carte,c=d.querySelector(".im-carte"),r=c.getBoundingClientRect(),dire=t=>E.push(id+" : "+t);
   if(r.width<185*MM||r.left<rf.left+7.5*MM||r.right>rf.right-7.5*MM)dire("largeur ou marges");
   if(j?r.top<rf.top+148.5*MM+7*MM||r.bottom>rf.bottom-7.5*MM:r.bottom>rf.top+148.5*MM-7*MM||r.top<rf.top+7.5*MM)dire("hors de sa demi-feuille");
   const h=[...c.children].find(x=>x.shadowRoot),z=h?h.shadowRoot.querySelector(".im-corps"):c,rz=z.getBoundingClientRect(),img=c.querySelector(":scope>img");
   if(img){if(!img.naturalWidth)dire("image vide");return;}
   if(z.textContent.replace(/\s/g,"").length<25)dire("carte vide");
   const txt=document.createTreeWalker(z,NodeFilter.SHOW_TEXT),g=document.createRange();let t;
   while(t=txt.nextNode()){if(!t.data.trim()||t.parentElement.closest("style"))continue;g.selectNodeContents(t);const b=t.parentElement.closest(".box,.im-n,.im-r"),rb=(b||z).getBoundingClientRect();
    for(const q of g.getClientRects()){if(q.left<rz.left-1||q.right>rz.right+1||q.top<rz.top-1||q.bottom>rz.bottom+1){dire("texte hors de la carte : "+t.data.trim().slice(0,40));break;}
     if(b&&!t.parentElement.closest("h2")&&(q.left<rb.left-1||q.right>rb.right+1||q.bottom>rb.bottom+1)){dire("texte hors du cadre : "+t.data.trim().slice(0,40));break;}}}
   z.querySelectorAll(".ex,.im-n,.im-nm,.im-nt b,td,h2").forEach(x=>{if(x.scrollWidth>x.clientWidth+2&&getComputedStyle(x).display!=="inline")dire("trop large : "+x.className+" "+x.textContent.trim().slice(0,30));});
   z.querySelectorAll("img").forEach(i=>{if(!i.naturalWidth)dire("dessin manquant");});
   if(c.classList.contains("im-m")){const N=[...z.querySelectorAll(".im-n")].map(x=>x.getBoundingClientRect()),o=z.querySelector(".im-r").getBoundingClientRect(),cx=(o.left+o.right)/2,cy=(o.top+o.bottom)/2;
    if(!N.length)dire("aucun cadre");N.forEach((a,i)=>{if(Math.hypot(Math.max(a.left-cx,cx-a.right,0),Math.max(a.top-cy,cy-a.bottom,0))<o.width/2+1)dire("cadre "+(i+1)+" sur le rond");
     N.forEach((b,j)=>{if(j>i&&a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom)dire("cadres "+(i+1)+" et "+(j+1)+" l’un sur l’autre");});});
    const t=parseFloat(getComputedStyle(z.querySelector(".im-n")).fontSize);if(t<23)dire("texte petit : "+t+" px ("+(t*.523735/MM*2.83).toFixed(1)+" points)");}});});
 return {E,R};});

/* chez l'élève : aucun bouton */
{const p=await page(false);await p.evaluate(m=>{location.hash=m?"l1":"t=G1";},MATHS);await p.waitForTimeout(300);
 dire(!await p.$("[data-imprimer]")&&!await p.$("#impDlg"),"élève : aucun bouton d'impression");
 dire(!p.err.length,"élève : aucune erreur "+p.err.join(" | "));await p.context().close();}

/* une carte ouverte */
{const p=await page(true),id=MATHS?"l1":"G1";await p.evaluate(m=>{localStorage.setItem(m?"maths-niveau":"niveau","CM1");location.hash=m?"l1":"t=G1";},MATHS);await p.waitForTimeout(500);
 const photo=()=>p.evaluate(()=>[document.title,document.body.className,document.documentElement.className,location.hash,scrollY,document.querySelectorAll("body>*").length].join("|"));
 const b0=await pdf(p,"ordinaire-avant"),t0=execFileSync("pdftotext",[b0.f,"-"]).toString().replace(/\s+/g," ");
 await p.click('#rail [data-imprimer="carte"]');dire(await p.locator("#impDlg [data-im-c]:checked").count()===1&&await p.locator("#impDlg [data-im-c]:checked").getAttribute("data-im-c")===id,"« Imprimer cette carte » : la carte ouverte est cochée");
 const av=await photo();await lancer(p);let r=await controler(p),x=await pdf(p,"carte-ouverte");
 dire(x.n===1&&!papier(x,r.R).length&&r.R.length===1&&r.R[0].join()===[id,id].join()&&!r.E.length,"carte ouverte, en double : 1 feuille, "+r.R[0]+" "+r.E.join(" ; "));
 await p.evaluate(()=>dispatchEvent(new Event("afterprint")));await p.waitForTimeout(300);
 dire(await photo()===av&&!await p.$("#impFeuilles")&&!await p.$("#impPage"),"écran remis comme avant");
 const b1=await pdf(p,"ordinaire-apres"),t1=execFileSync("pdftotext",[b1.f,"-"]).toString().replace(/\s+/g," ");
 dire(b0.n===b1.n&&b0.taille.join()===b1.taille.join()&&t0===t1,`impression ordinaire de la page inchangée (${b0.n} page(s), ${b0.taille.join(" × ")})`);
 dire(!p.err.length,"aucune erreur "+p.err.join(" | "));await p.context().close();}

/* ⚙ Réglages (fenêtre de l'accueil : ?reglages=1) */
{const p=await page(true);await p.goto(URL_+"?reglages=1");await p.waitForTimeout(400);await p.click('#regDlg [data-imprimer="choix"]');
 dire(await p.locator("#impDlg").isVisible()&&await p.locator("#impDlg .im-ok").isVisible(),"⚙ Réglages : la fenêtre s'ouvre");await lancer(p);const r=await controler(p),x=await pdf(p,"reglages");
 dire(x.n===r.R.length&&!r.E.length&&execFileSync("pdftotext",[x.f,"-"]).toString().trim().length>100,"⚙ Réglages : "+x.n+" feuilles");dire(!p.err.length,"aucune erreur "+p.err.join(" | "));await p.context().close();}

/* toutes les cartes de chaque classe */
let total=0;const C=opt("classe")?[opt("classe")]:["CP","CE1","CE2","CM1","CM2"];
await Promise.all(C.map(async n=>{const p=await page(true),dit=[];
 const suivant=async()=>{await p.evaluate(()=>dispatchEvent(new Event("afterprint")));await p.waitForTimeout(80);await p.click('[data-imprimer="choix"]');};
 await p.click('[data-imprimer="choix"]');await p.click(`#impDlg [data-im-n="${n}"]`);await p.click('#impDlg [data-im-d="tout"]');
 const attendu=await p.evaluate(([n,m])=>m?eval("[...new Set(pagesDe('"+n+"'))].length"):null,[n,MATHS]),ids=await p.locator("#impDlg [data-im-c]").evaluateAll(L=>L.map(i=>i.dataset.imC));
 if(MATHS)dit.push([ids.length===attendu,`${n} : les ${attendu} leçons sont proposées`]);
 const k=ids.length,nb=await p.textContent("#impDlg .im-nb");dit.push([nb===`${k} cartes · ${Math.ceil(k/2)} feuilles`,`${n} : « ${nb} »`]);
 await lancer(p);let r=await controler(p),x=await pdf(p,"cartes-"+n);total+=k;
 dit.push([x.n===Math.ceil(k/2)&&Math.abs(x.taille[0]-595)<2&&Math.abs(x.taille[1]-842)<2,`${n} : ${k} cartes, ${x.n} pages A4 portrait`]);
 dit.push([r.R.flat().join()===ids.join()&&r.R.slice(0,-1).every(a=>a.length===2),`${n} : deux cartes par feuille, dans l'ordre`]);
 dit.push([!r.E.length,`${n} : rien de coupé ni de vide ${r.E.join("\n     ")}`]);
 const pp=papier(x,r.R);dit.push([!pp.length,`${n} : chaque carte à sa place et à sa taille sur le papier ${pp.slice(0,6).join(" ; ")}`]);
 const T=execFileSync("pdftotext",[x.f,"-"]).toString().split("\f").slice(0,x.n);dit.push([T.every(t=>t.trim().length>40),`${n} : aucune page blanche`]);
 /* nombre impair, puis carte en double */
 await suivant();await p.click(`#impDlg [data-im-n="${n}"]`);await p.click('#impDlg [data-im-d="tout"]');await p.click('#impDlg [data-im-t="0"]');dit.push([await p.locator("#impDlg [data-im-ok]").isDisabled(),`${n} : rien de coché, impression impossible`]);
 for(let i=0;i<3;i++)await p.locator("#impDlg [data-im-c]").nth(i).check();await lancer(p);r=await controler(p);x=await pdf(p,"impair-"+n);
 dit.push([x.n===2&&!papier(x,r.R).length&&r.R[1].length===1&&!r.E.length,`${n} : 3 cartes, 2 feuilles, la dernière avec une carte`]);
 await suivant();await p.click(`#impDlg [data-im-n="${n}"]`);await p.click('#impDlg [data-im-d="tout"]');await p.click('#impDlg [data-im-t="0"]');for(let i=0;i<3;i++)await p.locator("#impDlg [data-im-c]").nth(i).check();
 await p.click('#impDlg input[value="2"]');await lancer(p);r=await controler(p);x=await pdf(p,"double-"+n);dit.push([x.n===3&&!papier(x,r.R).length&&r.R.every(a=>a.length===2&&a[0]===a[1])&&!r.E.length,`${n} : 3 cartes en double, 3 feuilles`]);
 dit.push([!p.err.length,`${n} : aucune erreur ${p.err.join(" | ")}`]);dit.forEach(d=>dire(...d));await p.context().close();}));
await nav.close();
if(!opt("garder"))fs.rmSync(DOS,{recursive:true,force:true});
console.log(faux?`${faux} PROBLÈME(S)`:`TOUT EST BON (${total} cartes)`);process.exit(faux?1:0);
