// Outros jeitos de responder os exercícios de código: consertos certos que não são os da lista pronta têm de passar,
// e consertos que só parecem certos têm de falhar. Casos em testes/solucoes.json (ex = missão.etapa, contando do zero).
// Uso: node testes/solucoes.mjs http://localhost:8765/ [m04 …]
import { createRequire } from 'module';
import fs from 'fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [, , url = 'http://localhost:8765/', ...so] = process.argv, BASE = url.replace(/\/?$/, '/');
const C = JSON.parse(fs.readFileSync(new URL('../conteudo/jogo.json', import.meta.url), 'utf8'));
const achar = k => { const [a, n] = k.split('.'); return a === 'proj' ? C.projeto.decisoes[n].lab : [...C.missoes[a].etapas, C.missoes[a].transf][n]; };
const casos = JSON.parse(fs.readFileSync(new URL('./solucoes.json', import.meta.url), 'utf8')).filter(c => !so.length || so.some(s => c.ex.startsWith(s)));
const b = await chromium.launch(), falhas = [];
async function turma(lista) {
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } }); p.on('pageerror', e => falhas.push(`erro de JS: ${e.message}`));
  await p.goto(`${BASE}404.html`);
  for (const c of lista) {
    const ex = achar(c.ex), ruins = await p.evaluate(async ({ c, ex, base }) => {
      const [{ medidores }, { conferirMetas }, { setLang, tx }] = await Promise.all(['js/passagens/quadros.js', 'js/passagens/metas.js', 'js/jogo/i18n.js'].map(x => import(base + x)));
      if (!document.querySelector('base')) { const bb = document.createElement('base'); bb.href = base; document.head.append(bb); }
      setLang(c.lang || 'pt'); const acoes = Object.fromEntries(Object.entries(ex.acoes || {}).map(([k, v]) => [k, tx(v)]));
      return conferirMetas(ex.metas, { html: c.html, css: c.css, acoes, lang: c.lang === 'en' ? 'en' : 'pt-BR' }, await medidores()).filter(r => !r.ok).map(r => `${tx(r.m.t)} → ${r.porque}`);
    }, { c, ex, base: BASE });
    if (c.passa && ruins.length) falhas.push(`${c.ex} certo e reprovado: ${c.nome}\n      ${ruins.join('\n      ')}`);
    if (!c.passa && !ruins.length) falhas.push(`${c.ex} falso e aprovado: ${c.nome}`);
  }
  await p.close();
}
const N = Math.min(4, casos.length || 1); await Promise.all(Array.from({ length: N }, (_, k) => turma(casos.filter((_, i) => i % N === k)))); await b.close();
if (falhas.length) { console.log(`${falhas.length} problemas em ${casos.length} casos:\n  ${falhas.sort().join('\n  ')}`); process.exit(1); }
console.log(`${casos.length} outras respostas conferidas: ${casos.filter(c => c.passa).length} certas passam, ${casos.filter(c => !c.passa).length} falsas não passam.`);
