// O trabalho em andamento não se perde: recarregar, trocar de modo, trocar de idioma, projeto final, armazenamento cheio e janela baixa.
// Uso: node testes/rascunhos.mjs http://localhost:8765/
import { createRequire } from 'module';
import fs from 'fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/'), C = JSON.parse(fs.readFileSync(new URL('../conteudo/jogo.json', import.meta.url), 'utf8'));
let n = 0, ruins = 0; const ok = (c, t) => { n++; if (!c) { ruins++; console.log(`FALHOU: ${t}`); } };
const b = await chromium.launch();
async function abrir(id, passo, extra = {}, tela = { width: 1280, height: 900 }) {
  const c = await b.newContext({ viewport: tela, locale: 'pt-BR', reducedMotion: 'reduce' }), p = await c.newPage(); p.on('pageerror', e => ok(false, `erro de JS: ${e.message}`));
  const m = {}; for (const i of C.ordem) { if (i === id) break; m[i] = { etapas: {}, previsoes: {}, erros: [], concluida: true, concluidaEm: 1 }; } if (id !== 'projeto') m[id] = { etapas: {}, previsoes: {}, erros: [], passo };
  await p.addInitScript(v => { if (!localStorage.getItem('bat-a11y:v1')) localStorage.setItem('bat-a11y:v1', v); }, JSON.stringify({ v: 1, missoes: m, xp: 0, ...extra })); await p.goto(`${BASE}#/${id === 'projeto' ? id : `missao/${id}`}`); await p.locator('.foco-corpo h1').waitFor(); return p;
}
const volta = async p => { await p.waitForTimeout(500); await p.reload(); await p.locator('.foco-corpo h1').waitFor(); }, fala = async (p, l) => { await p.evaluate(x => localStorage.setItem('code-fauna-idioma', x), l); await p.reload(); await p.locator('.foco-corpo h1').waitFor(); };
await Promise.all([
  (async () => { const k = C.missoes.m12c.etapas.findIndex(e => e.tipo === 'escrever'), p = await abrir('m12c', k + 1); await p.locator('.es-campo').first().fill('O calendário só funciona com o mouse'); await volta(p); ok(await p.locator('.es-campo').first().inputValue() === 'O calendário só funciona com o mouse', 'o texto escrito volta depois de recarregar'); await p.context().close(); })(),
  (async () => {
    const p = await abrir('m05b', 2), a = p.locator('.ed-area').first(); await a.fill('<h1>meu código</h1>'); await p.locator('.cr-modo [data-k=mudancas]').click(); await p.locator('.cr-op input').first().check(); await volta(p);
    ok(await p.locator('.cr-op input').first().isChecked(), 'a mudança marcada volta'); await p.locator('.cr-modo [data-k=codigo]').click(); ok(await a.inputValue() === '<h1>meu código</h1>', 'o código continua lá depois de usar as mudanças prontas');
    await fala(p, 'en'); ok(/Bridge closes/.test(await a.inputValue()), 'em inglês a página vem em inglês'); await fala(p, 'pt'); ok(await a.inputValue() === '<h1>meu código</h1>', 'de volta ao português, o código volta'); await p.context().close();
  })(),
  (async () => { const p = await abrir('projeto', 0); await p.locator('.piso .tinta').click(); // registra passos até a primeira bancada
    for (let i = 0; i < 10 && !await p.locator('.ed-area').count(); i++) { await p.evaluate(() => { const v = {}; document.querySelectorAll('.foco-corpo input[type=radio]').forEach(r => { if (!v[r.name]) { v[r.name] = 1; r.click(); } }); document.querySelectorAll('.df-cacar input').forEach((c, k) => { if (k < 4) c.click(); }); }); await p.locator('.piso .tinta').click(); await p.waitForTimeout(250); }
    await p.locator('.ed-area').first().fill('<h1>pela metade</h1>'); await volta(p); await p.locator('.piso .tinta').click(); ok(await p.locator('.ed-area').first().inputValue() === '<h1>pela metade</h1>', 'o código do projeto volta'); await p.context().close(); })(),
  (async () => { const p = await abrir('m01a', 1); await p.evaluate(() => { Storage.prototype.setItem = () => { throw new DOMException('cheio', 'QuotaExceededError'); }; }); await p.evaluate(async () => { const E = await import(new URL('js/jogo/estado.js', document.baseURI)); E.salvar(); }); await p.locator('.faixa-recado').waitFor({ timeout: 3000 }).catch(() => {}); ok(await p.locator('.faixa-recado').isVisible(), 'armazenamento cheio mostra um recado'); await p.context().close(); })(),
  (async () => { const p = await abrir('m03c', 2, {}, { width: 320, height: 256 }); const r = await p.evaluate(() => ['.foco-topo', '.piso'].map(s => getComputedStyle(document.querySelector(s)).position)); ok(r.every(x => x === 'static'), 'a 400% de zoom nada fica preso na tela'); if (process.env.FOTO) await p.screenshot({ path: `${process.env.FOTO}/z400.png` }); await p.context().close(); })(),
  (async () => { const p = await abrir('m01a', 2, {}, { width: 640, height: 800 }); const grande = () => p.evaluate(() => { document.documentElement.style.fontSize = '200%'; }); await grande(); const x = await p.evaluate(() => { const r = document.querySelector('.foco-fechar').getBoundingClientRect(); return [r.right, innerWidth, document.documentElement.scrollWidth]; }); ok(x[0] <= x[1] && x[2] <= x[1], `letra a 200%: o botão de fechar cabe (${x})`); if (process.env.FOTO) await p.screenshot({ path: `${process.env.FOTO}/t200.png` }); await p.goto(`${BASE}#/`); await p.waitForTimeout(500); await grande(); ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'letra a 200%: o mapa não rola de lado'); await p.context().close(); })(),
  (async () => { const p = await abrir('m01a', -3); ok(await p.locator('.foco-corpo h1').innerText() !== '', 'passo inválido abre a missão'); await p.evaluate(() => { location.hash = '#/missao/m09a'; }); await p.locator('.faixa-recado').waitFor({ timeout: 3000 }).catch(() => {}); ok(await p.locator('.faixa-recado').isVisible(), 'missão trancada explica por que não abriu'); await p.context().close(); })(),
]);
await b.close(); console.log(`rascunhos: ${n - ruins} de ${n} ok`); process.exit(ruins ? 1 : 0);
