// Confere, no Chromium e nos dois idiomas, que cada exercício tem solução e que a solução é a única saída.
// corrigir: a página como chega falha; com as mudanças certas passa em tudo; sem uma delas, falha; só com as erradas, falha.
// escrever, contraste e orcamento: a solução escrita no conteúdo passa nas mesmas contas do jogo.
// Uso: node ferramentas/conferir_exercicios.mjs http://localhost:8765/ [m04 m05b …]
import { createRequire } from 'module';
import fs from 'fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [, , url = 'http://localhost:8765/', ...so] = process.argv, BASE = url.replace(/\/?$/, '/');
const C = JSON.parse(fs.readFileSync(new URL('../conteudo/jogo.json', import.meta.url), 'utf8')), falhas = [], avisos = [];
const casos = [];
for (const [id, m] of Object.entries(C.missoes)) [...m.etapas, m.transf].forEach((ex, i) => casos.push([`${id}.${i < 2 ? i + 1 : 'T'}`, ex]));
(C.projeto?.decisoes || []).forEach((d, i) => { if (d.lab) casos.push([`projeto.${i + 1}`, d.lab]); });
const meus = casos.filter(([n]) => !so.length || so.some(s => n.startsWith(s))), tx = (o, l) => (typeof o === 'string' ? o : o[l]);
for (const [n, ex] of meus) for (const l of ['pt', 'en']) {
  if (ex.tipo === 'escrever') ex.campos.forEach((c, k) => { const t = tx(ex.solucao[k], l); c.provas.forEach(p => { if ((p.tem && !new RegExp(tx(p.tem, l), 'i').test(t)) || (p.sem && new RegExp(tx(p.sem, l), 'i').test(t)) || (p.max && t.length > p.max) || (p.min && t.length < p.min)) falhas.push(`${n} ${l}: a solução do campo ${k + 1} não passa em “${tx(p.t, l)}”`); }); });
}
const b = await chromium.launch(), lab = meus.filter(([, ex]) => ['corrigir', 'contraste'].includes(ex.tipo) || (ex.contexto || []).some(c => c.tipo === 'pagina'));
async function turma(lista) {
  if (!lista.length) return;
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } }); p.on('pageerror', e => falhas.push(`erro de JS: ${e.message}`)); p.on('console', m => { if (m.type() === 'error' && !/404|Failed to load/.test(m.text())) falhas.push(`console: ${m.text().slice(0, 200)}`); });
  await p.goto(`${BASE}404.html`); // qualquer página do site serve de casa para os medidores
  for (const [n, ex] of lista) {
    const r = await p.evaluate(async ({ n, ex, base }) => {
      const [{ medidores }, { conferirMetas }, { aplicar }, { setLang, tx }, cor] = await Promise.all(['js/passagens/quadros.js', 'js/passagens/metas.js', 'js/jogo/tipos.js', 'js/jogo/i18n.js', 'js/passagens/cor.js'].map(x => import(base + x)));
      if (!document.querySelector('base')) { const bb = document.createElement('base'); bb.href = base; document.head.append(bb); }
      const out = [], av = [], q = await medidores();
      for (const l of ['pt', 'en']) {
        setLang(l); const lang = l === 'pt' ? 'pt-BR' : 'en', v = o => (o == null ? '' : typeof o === 'string' ? o : o[l]), acoes = Object.fromEntries(Object.entries(ex.acoes || {}).map(([k, x]) => [k, v(x)]));
        const sobra = JSON.stringify(ex).match(/\[\[[^"\]|]*\|[^\]]*\]\]/); if (sobra) out.push(`${l}: par sem resolver: ${sobra[0]}`);
        if (ex.tipo === 'contraste') ex.alvos.forEach(a => { const rz = cor.razao(cor.hex(a.solucao), cor.hex(a.fundo)), r0 = cor.razao(cor.hex(a.cor), cor.hex(a.fundo)); if (rz < a.min) out.push(`${l}: solução ${a.solucao} dá ${rz.toFixed(2)}`); if (a.perto && Math.max(...cor.hex(a.solucao).map((x, k) => Math.abs(x - cor.hex(a.cor)[k]))) > a.perto) out.push(`${l}: solução longe demais`); if (!a.ja && r0 >= a.min) out.push(`${l}: ${v(a.rot)} já passava (${r0.toFixed(2)})`); });
        if (ex.tipo !== 'corrigir') continue;
        const roda = quais => { const a = aplicar(ex, quais, l); return conferirMetas(ex.metas, { ...a, acoes, lang }, q).filter(r => !r.ok).map(r => `[${r.m.p}] ${tx(r.m.t)} → ${r.porque}`); };
        ex.trocas.forEach((t, i) => { const a = aplicar(ex, [i], l); if (a.html === v(ex.html) && a.css === v(ex.css)) out.push(`${l}: a mudança ${i + 1} não muda nada`); });
        const certas = ex.trocas.map((t, i) => i).filter(i => ex.trocas[i].certa), erradas = ex.trocas.map((t, i) => i).filter(i => !ex.trocas[i].certa);
        if (!roda([]).length) out.push(`${l}: a página já chega pronta`);
        const s = roda(certas); if (s.length) out.push(`${l}: a solução não passa:\n      ${s.join('\n      ')}`);
        if (certas.length > 1) certas.forEach(i => { if (!roda(certas.filter(k => k !== i)).length) out.push(`${l}: passa sem a mudança ${i + 1}`); });
        erradas.forEach(i => { if (!roda([i]).length) out.push(`${l}: passa só com a errada ${i + 1}`); if (!roda([...certas, i].sort((a, b) => a - b)).length) av.push(`${l}: a errada ${i + 1} passa junto com as certas`); });
      }
      return { out, av };
    }, { n, ex, base: BASE });
    r.out.forEach(x => falhas.push(`${n} ${x}`)); r.av.forEach(x => avisos.push(`${n} ${x}`));
  }
  await p.close();
}
const N = Math.min(4, lab.length || 1); await Promise.all(Array.from({ length: N }, (_, k) => turma(lab.filter((_, i) => i % N === k)))); await b.close();
if (avisos.length && process.env.AVISOS) console.log(`avisos:\n  ${avisos.join('\n  ')}`);
if (falhas.length) { console.log(`${falhas.length} problemas:\n  ${falhas.join('\n  ')}`); process.exit(1); }
console.log(`${meus.length} exercícios conferidos (${lab.length} no navegador), com solução nos dois idiomas.`);
