// Montre les écrans d'une leçon (titre, démonstration, exercices actuels) pour écrire sa réserve.
// node outils/voir_ecrans.mjs C2 [CM1|CE2|CM2]     (défaut CM1)
// node outils/voir_ecrans.mjs --liste              (leçons CM1 : nb d'écrans, réserve faite ou non)
import {readFileSync, writeFileSync, mkdtempSync} from 'fs';
import {tmpdir} from 'os'; import {join, dirname} from 'path'; import {fileURLToPath} from 'url';
import {createRequire} from 'module';
const require = createRequire(import.meta.url);
const {chromium} = require('playwright');
const ici = dirname(fileURLToPath(import.meta.url));
const src = readFileSync(join(ici, '..', 'index.html'), 'utf8')
  .replace('load();render();', 'window.__L=LESSONS;window.__B=BANQUE_ECRANS;load();render();');
const f = join(mkdtempSync(join(tmpdir(), 'ecrans-')), 'copie.html'); writeFileSync(f, src);
const [id, niv = 'CM1'] = process.argv.slice(2);
const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://' + f); await p.waitForTimeout(1200);
const r = await p.evaluate(([id, niv]) => {
  const k = {CE2: 0, CM1: 2, CM2: 1}[niv] ?? 2;
  if (id === '--liste') return Object.keys(__L).filter(x => __L[x].ecrans).map(x => `${x}\t${__L[x].ecrans.length} écrans\t${__B[x] ? 'réserve faite' : '—'}`).join('\n');
  const L = __L[id]; if (!L) return 'leçon inconnue : ' + id;
  return L.ecrans.map((e, i) => '#' + i + ' ' + e.titre + (e.cm2 ? ' [CM2]' : '') + (e.ce2 ? ' [CE2]' : '') +
    '\nDEMO ' + (e.steps || []).map(s => s.p + (s.c ? ' «' + s.c + '»' : '')).join(' ‖ ') +
    '\nEX ' + (e.niv ? e.niv[k] : [e.atoi, ...(e.plus || [])]).map(a => JSON.stringify(a)).join('\n   ')).join('\n\n');
}, [id, niv]);
console.log(r); await b.close();
