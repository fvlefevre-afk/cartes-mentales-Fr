// Ouvre chaque écran d'une leçon dans Chromium, clique 4 fois « Avec aide », « Seul », « Je corrige »
// et signale undefined / null / exercice sans bouton, et les erreurs JS. Horloge mise au 30/06/2027 (leçons non ouvertes).
// node outils/verifier_ecrans.mjs C1 11      (identifiant, nombre d'écrans)
import {dirname, join} from 'path'; import {fileURLToPath} from 'url'; import {createRequire} from 'module';
const {chromium} = createRequire(import.meta.url)('playwright');
const f = 'file://' + join(dirname(fileURLToPath(import.meta.url)), '..', 'index.html');
const id = process.argv[2] || 'G2', n = +process.argv[3] || 18;
const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1300, height: 900}, reducedMotion: 'reduce'});
await p.clock.setSystemTime(new Date('2027-06-30T10:00:00')); const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(f + '#niveau=CM1'); await p.waitForTimeout(400);
let pb = [], vus = 0;
for (let i = 0; i < n; i++) {
  await p.goto(f + '#t=' + id + '/' + i); await p.waitForTimeout(300);
  for (const nom of ['Avec aide', 'Seul', 'Je corrige']) for (let k = 0; k < 4; k++) {
    await p.locator('.cu-et', {hasText: nom}).first().click(); await p.waitForTimeout(120);
    const ask = await p.locator('#ask').innerText(), tok = await p.locator('#tok').innerText(), nb = await p.locator('#choices button, #tok .tk').count();
    vus++; if (/undefined|null/.test(ask + tok) || !nb) pb.push(`${id}/${i} ${nom}: ${ask} | ${tok} | ${nb} boutons`);
  }
}
console.log(vus, 'exercices affichés ;', pb.length ? pb : 'aucun problème'); console.log('erreurs JS :', errs.length ? errs.slice(0, 3) : 'aucune');
await b.close();
