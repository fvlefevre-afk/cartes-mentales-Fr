/* propre aux cartes de français : la carte dessinée en vrai texte (CARTE_HTML), sinon son image ; police Andika pour toutes (Poppins n'est pas sur les ordinateurs) */
const SITE_IMPR={
 css:`.im-carte.map{border-radius:0;box-shadow:none;background:#fdfcf9}.im-carte>img{display:block;width:1400px;height:933px}.im-carte .chip2,.im-carte .masque{z-index:2}.im-carte .chip2{font-family:"Andika",sans-serif}`,
 permis:()=>ENSEIGNANT,
 classes:()=>NIVEAUX,
 classe:()=>niveauChoisi(),
 domaine:()=>famChoix,
 courante(){const m=decodeURIComponent(location.hash).match(/^#t=([^/]+)/),t=m&&byId(m[1]);return t&&LESSONS[t.id]?{id:t.id,n:niveauDe(t)}:null;},
 /* avecNiveau : le code affiché dans la copie BOUSSOLE dépend de la classe de la carte, pas de celle de l'écran */
 avecNiveau:t=>Object.assign({},t,{niveau:niveauDe(t)}),
 domaines(n){return FAMILLES.map(f=>({id:f.id,nom:f.nom,couleur:f.couleur,cartes:TRACES.filter(t=>t.f===f.id&&niveauDe(t)===n&&hasTrace(t)&&LESSONS[t.id]&&IMG[t.id]&&IMG[t.id].carte).sort(triCode).map(t=>({id:t.id,code:codeAff(this.avecNiveau(t)),titre:t.titre}))}));},
 preparer(){return (c,id)=>{
  const t=this.avecNiveau(byId(id)),src=IMG[id].carte,h=loupeHtml(src);c.classList.add("map");
  if(h){const D=new DOMParser().parseFromString(h,"text/html"),z=document.createElement("div");z.style.cssText="position:absolute;left:0;top:0;width:1400px;height:933px";c.appendChild(z);
   const css=[...D.querySelectorAll("style")].map(s=>s.textContent).join("\n").replace(/@font-face\s*\{[^}]*\}/g,"").replace(/(^|[\s,}])(?:html|body)(?=\s*[,{])/g,"$1.im-corps");
   z.attachShadow({mode:"open"}).innerHTML=`<style>:host{all:initial;position:absolute;left:0;top:0;width:1400px;height:933px}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}${css}
.im-corps,.box,.box h2,.title,.ex{font-family:"Andika",sans-serif!important}</style><div class="im-corps" lang="fr">${D.body.innerHTML}</div>`;}
  else{const i=new Image();i.alt="";i.src=src;c.appendChild(i);}
  c.insertAdjacentHTML("beforeend",chipCM2(t)+((LESSONS[id].masque||[]).map(z=>`<span class="masque" style="left:${z[0]}%;top:${z[1]}%;width:${z[2]}%;height:${z[3]}%"></span>`).join("")));};},
 /* exemple plus large que son cadre pointillé : écrit un peu plus petit */
 ajuster(c){const z=c.firstElementChild&&c.firstElementChild.shadowRoot;if(z)z.querySelectorAll(".ex").forEach(x=>{let t=parseFloat(getComputedStyle(x).fontSize);const m=t*.75;while(x.scrollWidth>x.clientWidth+1&&t>m)x.style.setProperty("font-size",(t-=.5)+"px","important");});}
};
