/* Imprimer les cartes, deux par feuille A4 (24/12/2026, demande de l'enseignante) : accès enseignant seulement. Bloc posé par impression_cartes.py ; le début est le même
   dans les cartes de français et de maths, SITE_IMPR (à la fin) est propre à chaque page. Rien n'est fabriqué avant le clic. */
const IMPR=(()=>{
 const esc=x=>String(x==null?"":x).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
 const pl=(n,m)=>n+" "+m+(n>1?"s":"");
 const CSS=`
#impDlg{--c:#1f2a44;border:0;border-radius:18px;padding:0;width:min(52rem,94vw);max-height:92vh;box-shadow:0 18px 50px rgba(20,30,60,.3);font:400 17px/1.35 "Andika","Verdana",sans-serif;color:#1f2a44;background:#fff}
#impDlg[open]{display:flex;flex-direction:column}
#impDlg::backdrop{background:rgba(20,30,60,.45)}
#impDlg *{box-sizing:border-box}
#impDlg h2{margin:0;padding:1rem 1.4rem .3rem;font-size:1.35rem}
#impDlg .im-ch{padding:.3rem 1.4rem .2rem;display:flex;flex-wrap:wrap;gap:.45rem;align-items:center}
#impDlg .im-ch>b{flex:0 0 5.2rem}
#impDlg .im-ch>div{flex:1 1 16rem;display:flex;flex-wrap:wrap;gap:.4rem}
#impDlg button{font:inherit;font-weight:700;color:#1f2a44;background:#fff;border:2px solid #c3c8d4;border-radius:999px;padding:.25rem .85rem;cursor:pointer;box-shadow:none}
#impDlg button:hover{background:#eef3fc}
#impDlg button:focus-visible,#impDlg input:focus-visible{outline:3px solid #7fb0f5;outline-offset:2px}
#impDlg button[aria-pressed=true]{background:var(--c,#1f2a44);border-color:var(--c,#1f2a44);color:#fff}
#impDlg .im-tout{padding:.5rem 1.4rem .35rem;display:flex;gap:.4rem;align-items:center;font-size:.95rem}
#impDlg .im-lst{flex:1 1 auto;min-height:7rem;overflow:auto;margin:0 1.4rem;border:2px solid #dfe4ee;border-radius:12px;padding:.3rem}
#impDlg .im-lst h3{margin:.45rem .5rem .15rem;font-size:1rem;color:var(--c)}
#impDlg .im-lst label{display:flex;gap:.6rem;align-items:center;padding:.22rem .5rem;border-radius:8px;cursor:pointer}
#impDlg .im-lst label:hover{background:#f1f5fc}
#impDlg .im-lst b{flex:0 0 3.6rem}
#impDlg input{width:1.15rem;height:1.15rem;flex:none;margin:0;accent-color:#1f2a44}
#impDlg .im-mode{padding:.6rem 1.4rem .2rem;display:flex;flex-wrap:wrap;gap:.3rem 1.4rem;border:0;margin:0}
#impDlg .im-mode label{display:flex;gap:.5rem;align-items:center;cursor:pointer}
#impDlg .im-pied{padding:.5rem 1.4rem 1.1rem;display:flex;flex-wrap:wrap;gap:.6rem;align-items:center}
#impDlg .im-nb{flex:1 1 12rem;font-weight:700}
#impDlg .im-ok{background:#1f2a44;border-color:#1f2a44;color:#fff;padding:.45rem 1.3rem}
#impDlg .im-ok:hover{background:#33415f}
#impDlg .im-ok:disabled{opacity:.45;cursor:default}
html.reglages-seuls body>#impDlg#impDlg{visibility:visible!important}
#impFeuilles{position:fixed;left:-30000px;top:0;width:210mm;margin:0;padding:0;zoom:1;color:#1f2a44;background:#fff}
#impFeuilles *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.im-f{position:relative;width:210mm;height:296.5mm;overflow:hidden;background:#fff}
.im-d{position:absolute;left:8mm;top:9.6mm;width:194mm;height:129.3mm;overflow:hidden;contain:strict}
.im-d+.im-d{transform:translateY(148.5mm)}
.im-coupe{position:absolute;left:0;right:0;top:148.4mm;border-top:.3mm dashed #8a93a8}
.im-carte{position:absolute;left:0;top:0;width:1400px;height:933px;overflow:hidden;transform:scale(.523735);transform-origin:0 0}
@media print{#impDlg{display:none!important}html:not(.impr) #impFeuilles{display:none!important}}
`+SITE_IMPR.css;
 /* .im-d : « contain » et la 2e carte descendue par « transform », sinon le navigateur compte la taille d'origine des cartes (1400 × 933), rétrécit la page ou coupe la carte du bas */
 /* posé seulement le temps d'une impression de cartes : les autres impressions de la page ne changent pas */
 const CSS_PAGE=`@page{size:A4 portrait;margin:0}
@media print{
 html.impr,html.impr body{display:block!important;position:static!important;width:auto!important;height:auto!important;min-height:0!important;max-width:none!important;margin:0!important;padding:0!important;border:0!important;overflow:visible!important;background:#fff!important;zoom:1!important;transform:none!important}
 html.impr body::before,html.impr body::after{display:none!important}
 html.impr body>:not(#impFeuilles){display:none!important}
 html.impr body>#impFeuilles#impFeuilles{display:block!important;visibility:visible!important;position:static;left:auto}
 .im-f{break-inside:avoid;page-break-inside:avoid}
 .im-f+.im-f{break-before:page;page-break-before:always}
}`;
 let dlg=null,E=null,occupe=false;
 const style=(id,css)=>{let s=document.getElementById(id);if(!s){s=document.createElement("style");s.id=id;s.textContent=css;document.head.appendChild(s);}return s;};
 const doms=()=>SITE_IMPR.domaines(E.n).filter(d=>d.cartes.length);
 const montres=()=>doms().filter(d=>E.dom==="tout"||d.id===E.dom);
 const choisies=()=>montres().flatMap(d=>d.cartes).filter(c=>E.ch.has(c.id));
 const toutCocher=()=>{E.ch=new Set(montres().flatMap(d=>d.cartes.map(c=>c.id)));};
 function compte(){const k=choisies().length,f=E.double?k:Math.ceil(k/2);
  dlg.querySelector(".im-nb").textContent=k?pl(k,"carte")+" · "+pl(f,"feuille"):"Aucune carte cochée";dlg.querySelector(".im-ok").disabled=!k;}
 function dessiner(){
  const D=doms();if(E.dom!=="tout"&&!D.some(d=>d.id===E.dom))E.dom="tout";
  dlg.innerHTML=`<h2 id="impTitre">🖨️ Imprimer les cartes</h2>
<div class="im-ch"><b>Classe</b><div>${SITE_IMPR.classes().map(n=>`<button type="button" data-im-n="${n}" aria-pressed="${n===E.n}">${n}</button>`).join("")}</div></div>
<div class="im-ch"><b>Domaine</b><div><button type="button" data-im-d="tout" aria-pressed="${E.dom==="tout"}">Tous</button>${D.map(d=>`<button type="button" data-im-d="${esc(d.id)}" style="--c:${d.couleur}" aria-pressed="${d.id===E.dom}">${esc(d.nom)}</button>`).join("")}</div></div>
<div class="im-tout"><button type="button" data-im-t="1">Tout cocher</button><button type="button" data-im-t="0">Tout décocher</button></div>
<div class="im-lst">${montres().map(d=>`${E.dom==="tout"?`<h3 style="--c:${d.couleur}">${esc(d.nom)}</h3>`:""}${d.cartes.map(c=>`<label><input type="checkbox" data-im-c="${esc(c.id)}"${E.ch.has(c.id)?" checked":""}><b>${esc(c.code)}</b><span>${esc(c.titre)}</span></label>`).join("")}`).join("")}</div>
<fieldset class="im-mode" aria-label="Sur chaque feuille"><label><input type="radio" name="im-mode" value="1"${E.double?"":" checked"}>Deux cartes différentes par feuille</label><label><input type="radio" name="im-mode" value="2"${E.double?" checked":""}>La même carte en double</label></fieldset>
<div class="im-pied"><span class="im-nb" role="status"></span><button type="button" data-im-x>Fermer</button><button type="button" class="im-ok" data-im-ok>Imprimer</button></div>`;
  compte();}
 function ouvrir(seule){
  if(!SITE_IMPR.permis()||occupe)return;
  style("impCss",CSS);
  if(!dlg){dlg=document.createElement("dialog");dlg.id="impDlg";dlg.setAttribute("aria-labelledby","impTitre");document.body.appendChild(dlg);
   dlg.addEventListener("keydown",e=>e.stopPropagation());   /* les flèches ne changent pas de carte derrière la fenêtre */
   dlg.addEventListener("click",e=>{if(occupe)return;if(e.target===dlg){dlg.close();return;}const b=e.target.closest("button");if(!b)return;const d=b.dataset;
    if("imN" in d){E.n=d.imN;dessiner();toutCocher();dessiner();dlg.querySelector(`[data-im-n="${E.n}"]`).focus();}
    else if("imD" in d){E.dom=d.imD;toutCocher();dessiner();dlg.querySelector(`[data-im-d="${E.dom}"]`).focus();}
    else if("imT" in d){if(d.imT==="1")toutCocher();else E.ch.clear();dlg.querySelectorAll("[data-im-c]").forEach(i=>{i.checked=d.imT==="1";});compte();}
    else if("imX" in d)dlg.close();
    else if("imOk" in d)imprimer();});
   dlg.addEventListener("change",e=>{const i=e.target;if(i.dataset.imC!=null){if(i.checked)E.ch.add(i.dataset.imC);else E.ch.delete(i.dataset.imC);}else if(i.name==="im-mode")E.double=i.value==="2";compte();});}
  E={n:SITE_IMPR.classe(),dom:"tout",ch:new Set(),double:false};
  const c=seule&&SITE_IMPR.courante();
  if(c){const x=SITE_IMPR.domaines(c.n).find(d=>d.cartes.some(k=>k.id===c.id));if(x){E.n=c.n;E.dom=x.id;E.ch.add(c.id);E.double=true;}}
  if(!E.ch.size){E.dom=SITE_IMPR.domaine();if(!doms().some(d=>d.id===E.dom))E.dom="tout";toutCocher();}
  dessiner();dlg.showModal();const k=c&&dlg.querySelector("[data-im-c]:checked");if(k)k.scrollIntoView({block:"center"});dlg.querySelector(".im-ok").focus();}
 const nettoyer=()=>{const z=document.getElementById("impFeuilles"),p=document.getElementById("impPage");if(z)z.remove();if(p)p.remove();document.documentElement.classList.remove("impr");};
 async function imprimer(){
  const L=choisies();if(!L.length||occupe)return;occupe=true;
  const ok=dlg.querySelector(".im-ok"),titre=document.title;ok.disabled=true;ok.textContent="Préparation…";
  try{
   await new Promise(r=>setTimeout(r,30));nettoyer();
   await Promise.all(["400","700","italic 400"].map(w=>document.fonts.load(w+' 20px "Andika"',"Aé")).concat(SITE_IMPR.polices?SITE_IMPR.polices():[]));
   const Z=document.createElement("div");Z.id="impFeuilles";Z.setAttribute("aria-hidden","true");Z.lang="fr";document.body.appendChild(Z);
   const F=SITE_IMPR.preparer(E.n,L.map(c=>c.id)),S=E.double?L.flatMap(c=>[c.id,c.id]):L.map(c=>c.id),cadres=[];
   for(let i=0;i<S.length;i+=2){const f=document.createElement("div");f.className="im-f";
    [S[i],S[i+1]].filter(x=>x!=null).forEach(id=>{const d=document.createElement("div"),c=document.createElement("div");d.className="im-d";d.dataset.carte=id;c.className="im-carte";d.appendChild(c);f.appendChild(d);cadres.push([c,id]);});
    const t=document.createElement("div");t.className="im-coupe";f.appendChild(t);Z.appendChild(f);}
   cadres.forEach(([c,id])=>F(c,id));
   await document.fonts.ready;
   const im=cadres.flatMap(([c])=>[...c.querySelectorAll("img"),...[...c.querySelectorAll("*")].flatMap(x=>x.shadowRoot?[...x.shadowRoot.querySelectorAll("img")]:[])]);
   await Promise.all(im.map(i=>i.decode?i.decode().catch(()=>{}):0));
   if(SITE_IMPR.ajuster)cadres.forEach(([c])=>SITE_IMPR.ajuster(c));
   style("impPage",CSS_PAGE);document.documentElement.classList.add("impr");
   dlg.close();document.title="Cartes "+E.n+" à imprimer";
   await new Promise(r=>setTimeout(r,60));
   const fin=()=>{removeEventListener("afterprint",fin);nettoyer();document.title=titre;occupe=false;};
   addEventListener("afterprint",fin);window.print();
  }catch(e){nettoyer();document.title=titre;occupe=false;ok.disabled=false;ok.textContent="Imprimer";const m=dlg.querySelector(".im-nb");if(m)m.textContent="L’impression n’a pas pu être préparée.";console.error(e);}
 }
 /* boutons : bandeau de gauche (sommaire et carte), menu enseignant, ⚙ Réglages ; ajoutés après coup, sans toucher au code qui les dessine */
 const bouton=(genre,cl)=>`<button type="button" class="${cl}" data-imprimer="${genre}" title="${genre==="carte"?"Imprimer cette carte":"Imprimer les cartes"}"><span aria-hidden="true">🖨️</span><span class="rb-t">${genre==="carte"?"Imprimer cette carte":"Imprimer les cartes"}</span></button>`;
 function rail(z,genre){if(!z||!SITE_IMPR.permis())return;const b=z.querySelector("[data-imprimer]");if(b&&b.dataset.imprimer===genre)return;if(b)b.remove();z.insertAdjacentHTML("beforeend",bouton(genre,"rail-b rail-ens rail-impr"));}
 function menu(){const z=document.querySelector("#menuEns .me-btns");if(z&&SITE_IMPR.permis()&&!z.querySelector("[data-imprimer]"))z.insertAdjacentHTML("afterbegin",'<button type="button" data-me="fermer" data-imprimer="choix">🖨️ Imprimer les cartes (deux par feuille)…</button>');}
 if(SITE_IMPR.permis()){
  document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-imprimer]");if(b)ouvrir(b.dataset.imprimer==="carte");});
  const r=document.getElementById("regDlg");
  if(r)new MutationObserver(()=>{const h=r.querySelector("h2");if(h&&!r.querySelector("[data-imprimer]"))h.insertAdjacentHTML("afterend",'<div style="margin:.4rem 0 .8rem"><button type="button" data-imprimer="choix" style="font:inherit;font-weight:700;color:#1f2a44;background:#fff;border:2px solid #b9c2d4;border-radius:10px;padding:.45rem 1rem;cursor:pointer">🖨️ Imprimer les cartes (deux par feuille)</button></div>');}).observe(r,{childList:true});
 }
 return {ouvrir,rail,menu};
})();
