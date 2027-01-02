// Joga o Bat.a11y inteiro pela interface, no Chromium: as 36 missões em ordem (cada tipo de exercício, com as páginas
// montadas de verdade), erra de propósito para ver o retorno, usa as dicas,
// confere o mapa, o caderno, a oficina livre, os selos, a revisão, o "Já sei um pouco", o projeto final e o certificado; também PT/EN e celular. Uso: node testes/jogo.mjs http://localhost:8765/ [1/3]
// Com 1/3, 2/3 ou 3/3, joga só aquele terço das missões (com as anteriores já feitas): os três podem correr ao mesmo tempo. Sem isso, joga tudo.
import { createRequire } from 'module';
import { C, CHAVE, jogarMissao, fazerProjeto, responder, botao } from './ajudante.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const [PARTE, PARTES] = (process.argv[3] || '1/1').split('/').map(Number), TAM = Math.ceil(C.ordem.length / PARTES), MINHAS = C.ordem.slice((PARTE - 1) * TAM, PARTE * TAM), FIM = PARTE === PARTES;
const pronta = () => ({ etapas: { 0: { pista: 0 } }, transf: null, concluida: true, concluidaEm: Date.now(), passo: 0, previsoes: {}, erros: [] });
let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };

const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR' });
const p = await ctx.newPage(); p.setDefaultTimeout(8000);
const erros = [];
p.on('pageerror', e => erros.push(e.message));
p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|ERR_/.test(m.text())) erros.push(m.text()); });

// início
if (PARTE === 1) {
await p.goto(BASE);
await p.locator('.entrada h1').waitFor();
ok(await p.locator('.trecho-mapa').count() === 12, 'o mapa tem os 12 trechos');
ok(await p.locator('.trecho-mapa.fechado').count() === 11, 'só o primeiro trecho aberto no começo');
ok(await p.locator('.volta-casa:not(.aberta)').count() === 1, 'projeto final fechado no começo');
await p.goto(`${BASE}#/projeto`); await p.locator('main .papel h1').waitFor();
ok(/36/.test(await p.locator('main .papel').textContent()), 'o projeto fechado diz quanto falta');
await p.goto(`${BASE}#/`); await p.locator('.entrada h1').waitFor();
ok(await p.locator('.voltar-cf[href="/code-fauna/"]').count() === 1, 'botão de voltar à Code Fauna no topo');
ok(await p.locator('a[href="/code-fauna/privacidade/"]').count() === 1, 'link de privacidade no rodapé');

// primeira missão: errar, pedir dica, depois acertar
const m1 = C.missoes.m01a;
await p.goto(`${BASE}#/missao/m01a`);
await botao(p, 'Começar a missão').click();
await botao(p, 'Verificar').click();
ok(await p.locator('.retorno.aviso').count() === 1, 'verificar sem escolher avisa');
await responder(p, m1.etapas[0], false);
await botao(p, 'Verificar').click();
ok(await p.locator('.retorno.nao').count() === 1, 'resposta errada mostra o retorno de erro');
ok((await p.locator('.balao').textContent()).length > 10, 'o Bat fala depois do erro');
{ const dica = p.locator('.piso-botoes .btn').first(); while (await dica.isEnabled()) await dica.click(); } // o erro já abre a primeira dica
ok(await p.locator('.foco-corpo .raciocinio .rac-tit').count() === 1 && (await p.locator('.raciocinio').textContent()).length > 40, 'a última dica mostra o raciocínio inteiro na folha');
// sair no meio da missão pede confirmação; "continuar" fica na missão
await p.locator('.foco-fechar').click();
ok(await p.locator('dialog.sair-dialogo[open]').count() === 1, 'o ✕ no meio da missão pede confirmação');
await p.locator('dialog.sair-dialogo button', { hasText: 'Continuar na missão' }).click();
ok(await p.locator('dialog.sair-dialogo[open]').count() === 0 && /#\/missao\/m01a/.test(p.url()), 'continuar fecha o diálogo e fica na missão');

}
// as missões, em ordem
if (PARTE > 1) await ctx.addInitScript(([k, m]) => { if (!localStorage.getItem(k)) localStorage.setItem(k, JSON.stringify({ v: 1, xp: 1200, missoes: m })); }, [CHAVE, Object.fromEntries(C.ordem.slice(0, (PARTE - 1) * TAM).map(i => [i, pronta()]))]), await p.goto(BASE);
const tipos = new Set();
for (const id of MINHAS) {
  await jogarMissao(p, BASE, id, { aoExercicio: ex => tipos.add(ex.tipo) });
  const t1 = await p.locator('.fim h1').textContent();
  ok(t1.length > 4, `${id} concluída (${t1})`);
  ok(await botao(p, id === C.ordem.at(-1) ? 'Projeto final' : 'Próxima missão').count() === 1, `${id}: botão para seguir`);
}
if (PARTES === 1) ok(['escolha', 'multipla', 'classificar', 'ordenar', 'cacar', 'numero', 'corrigir', 'campos', 'escrever', 'orcamento', 'contraste'].every(t => tipos.has(t)), `todos os tipos jogados (${[...tipos].join(', ')})`);
if (FIM) {
const st = await p.evaluate(k => JSON.parse(localStorage.getItem(k)), CHAVE);
ok(C.ordem.length === 36 && C.ordem.every(id => st.missoes[id]?.concluida), 'progresso salvo com as 36 missões');
ok(st.xp > 1000, `XP acumulado (${st.xp})`);

// mapa pronto, mundo, caderno
await p.goto(BASE); await p.locator('.entrada h1').waitFor();
ok(await p.locator('.trecho-mapa.pronto').count() === 12, 'os 12 trechos coloridos');
ok(await p.locator('.volta-casa.aberta').count() === 1, 'projeto final aberto');
await p.goto(`${BASE}#/mundo/5`); await p.locator('.sumario li').first().waitFor();
ok(await p.locator('.sumario li.concluida').count() === 3, 'mundo 5 com as 3 missões concluídas');
await p.goto(`${BASE}#/diario`); await p.locator('.regra-mundo').first().waitFor();
ok(await p.locator('.regra-mundo').count() === 12, 'caderno com as regras dos 12 mundos');

// projeto final e certificado
await fazerProjeto(p, BASE);
ok((await p.locator('.foco-corpo h1').textContent()).match(/\S/), 'projeto final aprovado com as melhores decisões');
await p.goto(`${BASE}#/conquistas`);
ok(await p.locator('.selos li.ganho').count() >= 6, 'selos ganhos');
await p.goto(`${BASE}#/certificado`);
await p.locator('.certificado').waitFor();
ok((await p.locator('.cert-texto').textContent()).includes('36 missões'), 'certificado com as 36 missões');

// oficina livre: o HTML da própria pessoa, as provas e o axe, a lista para levar e a cena de papel
await p.goto(`${BASE}#/oficina`); await p.locator('.of-passar').click(); await p.locator('.of-res .cr-metas li').first().waitFor({ timeout: 20000 });
ok(await p.locator('.of-res .cr-metas li.nao').count() === 0, 'a página de exemplo passa em todas as provas');
await p.locator('.oficina .ed-area').first().fill('<html><h3>Oi</h3><img src="x.png"><button></button></html>'); await p.locator('.of-passar').click(); await p.locator('.of-res .cr-metas li.nao').first().waitFor({ timeout: 20000 });
ok(await p.locator('.of-res .cr-metas li.nao').count() >= 4, 'uma página com barreiras mostra o que falhou'); await p.locator('.of-res h3').waitFor({ timeout: 20000 }); await p.locator('.of-res code').first().waitFor({ timeout: 20000 });
{ const t = await p.locator('.of-res').textContent(); ok(/button-name/.test(t) && /image-alt/.test(t), 'o axe-core aponta o botão sem nome e a imagem sem texto'); }
await p.locator('.of-lista-v input').first().check();
{ const [d] = await Promise.all([p.waitForEvent('download'), p.locator('.of-exportar').click()]); ok(/^lista-de-acessibilidade\.md$/.test(d.suggestedFilename()), 'baixa a lista em Markdown'); }
await p.locator('#oc-a1').selectOption('lua'); await p.locator('#of-desc').fill('A lua no alto e a Bat voando.'); ok(await p.locator('.of-cena').getAttribute('aria-label') === 'A lua no alto e a Bat voando.', 'a descrição escrita vira o nome da cena');
// a cena e a descrição baixam juntas e podem chegar em qualquer ordem
{ const chega = fim => p.waitForEvent('download', d => d.suggestedFilename().endsWith(fim)).then(() => true, () => false); const [png, txt] = await Promise.all([chega('.png'), chega('.txt'), p.locator('.of-cena-b').click()]); ok(png, 'baixa a cena em PNG'); ok(txt, 'baixa a descrição junto com a cena'); }
await p.reload(); ok(/<h3>Oi/.test(await p.locator('.oficina .ed-area').first().inputValue()) && await p.locator('#of-desc').inputValue() === 'A lua no alto e a Bat voando.', 'a oficina guarda o que a pessoa fez');
for (const r of ['morcego', 'leitores', 'fontes']) { await p.goto(`${BASE}#/${r}`); await p.locator('.papel h1').waitFor(); ok(await p.locator('.papel a[href^="https://"]').count() >= 2, `${r}: página com fontes`); }

}
if (PARTE === 1) {
// a rota com código: escreve o HTML certo no editor, recarrega no meio (o rascunho fica) e passa; HTML hostil não sai da prévia
{ const c5 = await b.newContext({ locale: 'pt-BR' }), g = await c5.newPage(); g.setDefaultTimeout(15000); g.on('pageerror', e => erros.push(e.message));
  const id = C.ordem.find(i => C.missoes[i].etapas.some(x => x.tipo === 'corrigir')), k = C.missoes[id].etapas.findIndex(x => x.tipo === 'corrigir'), ex = C.missoes[id].etapas[k], feitas = C.ordem.slice(0, C.ordem.indexOf(id));
  await g.addInitScript(([c, m]) => { if (!localStorage.getItem(c)) localStorage.setItem(c, JSON.stringify({ v: 1, missoes: m })); }, [CHAVE, { ...Object.fromEntries(feitas.map(i => [i, pronta()])), [id]: { etapas: {}, previsoes: {}, erros: [], passo: k + 1 } }]);
  await g.goto(`${BASE}#/missao/${id}`); await g.locator('.cr-codigo .ed-area').first().waitFor();
  await g.locator('.cr-codigo .ed-area').first().fill('<script>top.invadiu = 1</script><img src=x onerror="top.invadiu = 1"><p>oi</p>'); await botao(g, 'Verificar').click(); await g.locator('.retorno.nao').waitFor();
  ok(await g.evaluate(() => window.invadiu) === undefined, 'script colado na página não roda');
  const pronto = await g.evaluate(async ([ex, base]) => (await import(`${base}js/jogo/tipos.js`)).aplicar(ex, ex.trocas.map((t, i) => (t.certa ? i : -1)).filter(i => i >= 0), 'pt'), [ex, BASE]);
  await g.locator('.cr-codigo .ed-area').first().fill(pronto.html); if (await g.locator('.cr-codigo .ed-area').count() > 1) await g.locator('.cr-codigo .ed-area').nth(1).fill(pronto.css);
  await g.waitForTimeout(600); await g.reload(); await g.locator('.cr-codigo .ed-area').first().waitFor();
  ok(await g.locator('.cr-codigo .ed-area').first().inputValue() === pronto.html, 'o código escrito continua depois de recarregar');
  await botao(g, 'Verificar').click(); ok(await g.locator('.retorno.ok').waitFor().then(() => true, () => false), 'resolver escrevendo o código também passa'); await c5.close(); }

// falha ao baixar o conteúdo: avisa e deixa tentar de novo
{ const c3 = await b.newContext({ locale: 'pt-BR' }), f = await c3.newPage(); p.setDefaultTimeout(6000); let cai = true;
  await f.route('**/conteudo/jogo.json*', r => cai ? r.abort() : r.continue());
  await f.goto(BASE); await f.locator('.erro-carga').waitFor(); cai = false; await f.locator('.erro-carga button').click();
  ok(await f.locator('.mapa').waitFor({ timeout: 5000 }).then(() => true, () => false), 'tentar de novo carrega o jogo'); await c3.close(); }

}
if (FIM) {
// revisão (fichas vencidas: volta a data de conclusão em 2 dias)
await p.evaluate(k => { const e = JSON.parse(localStorage.getItem(k)); for (const m of Object.values(e.missoes)) if (m.concluidaEm) m.concluidaEm -= 2 * 86400000; localStorage.setItem(k, JSON.stringify(e)); }, CHAVE);
await p.goto(`${BASE}#/revisao`); await p.reload();
await p.locator('.foco-corpo h1').waitFor();
ok(await p.locator('.foco-corpo .fichas label').count() >= 3, 'revisão mostra uma ficha');

}
if (PARTE === 1) {
// "Já sei um pouco" num navegador limpo libera o ato 2
const ctx2 = await b.newContext({ viewport: { width: 390, height: 844 }, locale: 'pt-BR', isMobile: true, hasTouch: true });
const q = await ctx2.newPage(); p.setDefaultTimeout(6000);
q.on('pageerror', e => erros.push(e.message));
await q.goto(`${BASE}#/diagnostico/2`);
const ato2 = C.mundos.filter(m => m.ato === 2);
for (const id of [0, 1, 2, 3].map(k => ato2[k % ato2.length].missoes[(k + Math.floor(k / ato2.length)) % 2])) {
  const ex = C.missoes[id].revisao[0];
  await q.locator('.foco-corpo .fichas label').nth(ex.opcoes.findIndex(o => o.certa)).click();
  await q.locator('.piso-botoes .btn').click();
}
await q.goto(BASE);
await q.locator('.entrada h1').waitFor();
ok(await q.locator('.mapa a[href="#/mundo/4"]').count() === 1, 'diagnóstico liberou o ato 2');
ok(await q.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'celular sem rolagem lateral');

// inglês
await q.goto(`${BASE}?lang=en`);
await q.locator('.entrada h1').waitFor();
ok(/Start|Continue/.test(await q.locator('.entrada .btn').textContent()), 'inglês pelo ?lang=en');
ok(await q.evaluate(() => document.documentElement.lang) === 'en', 'lang="en" no html');

}
ok(!erros.length, 'sem erros de JavaScript: ' + erros.join(' | '));
await b.close();
console.log(`jogo ${PARTE}/${PARTES}: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
