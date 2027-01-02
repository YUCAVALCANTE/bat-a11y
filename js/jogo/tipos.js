// Bat.a11y: os exercícios próprios do jogo.
//   corrigir   mudar o HTML e o CSS de uma página até as quatro passagens funcionarem; quem não escreve código escolhe as mudanças prontas
//   campos     uma escolha em cada campo (textos de imagem, relato de um problema, critério da WCAG)
//   escrever   texto livre, conferido por sinais simples, com a lista do que falta
//   orcamento  o que consertar primeiro com as horas que existem
//   contraste  acertar cores pelo número, sem depender de enxergar a diferença
import { tx, L, getLang } from './i18n.js';
import { h, rico, limpar, numeroBR, anunciar } from './ui.js';
import { criarEditor } from './editor.js';
import { visor, PASSAGENS } from '../passagens/visor.js';
import { medidores } from '../passagens/quadros.js';
import { conferirMetas } from '../passagens/metas.js';
import { hex, razao, duas, paraHex } from '../passagens/cor.js';
import * as E from './estado.js';

let serie = 0;
const id = p => `${p}t-${++serie}`;
const oculto = s => h('span', { class: 'visualmente-oculto' }, s);

function lerGaveta(ex) { try { const g = JSON.parse(ex.rascunho?.ler() || 'null'); return g && typeof g === 'object' ? g : {}; } catch { return {}; } }
// aplica as mudanças prontas escolhidas, na ordem em que aparecem
export function aplicar(ex, quais, lg) {
  const v = o => (o == null ? '' : typeof o === 'string' ? o : lg ? o[lg] : tx(o)); let html = v(ex.html), css = v(ex.css);
  quais.forEach(i => ex.trocas[i].muda.forEach(([de, para, onde]) => { const a = v(de), b = v(para); if (onde === 'css') css = a ? css.split(a).join(b) : `${css}${css && !css.endsWith('\n') ? '\n' : ''}${b}`; else html = html.split(a).join(b); }));
  return { html, css };
}

function corrigir(ex) {
  const acoes = Object.fromEntries(Object.entries(ex.acoes || {}).map(([k, v]) => [k, tx(v)])), inicial = { html: tx(ex.html), css: tx(ex.css) || '' };
  const lg = getLang(), gaveta = lerGaveta(ex), guardado = gaveta[lg]; // o código de cada idioma e as caixas marcadas ficam em separado
  let modo = E.estado().ajustes.semCodigo ? 'mudancas' : 'codigo', travado = false;
  const v = visor({ ...inicial, acoes: ex.acoes }, { inicial: ex.comeca || 'visual', palavras: ex.palavras });
  const agora = () => (modo === 'codigo' ? { html: eH.valor, css: eC ? eC.valor : inicial.css } : aplicar(ex, marcadas()));
  const guardarTudo = () => { const c = { html: eH.valor, css: eC ? eC.valor : '' }; if (c.html === inicial.html && c.css === (eC ? inicial.css : '')) delete gaveta[lg]; else gaveta[lg] = c; gaveta.caixas = marcadas(); if (!gaveta.caixas.length) delete gaveta.caixas; ex.rascunho?.guardar(Object.keys(gaveta).length ? JSON.stringify(gaveta) : null); };
  let espera; const mudou = () => { clearTimeout(espera); espera = setTimeout(() => { const a = agora(); v.montar({ ...a, acoes: ex.acoes }); guardarTudo(); }, 350); lista.classList.add('velha'); };
  const eH = criarEditor({ codigo: guardado?.html ?? inicial.html, rotulo: 'HTML', aoMudar: mudou }), eC = ex.semCss ? null : criarEditor({ codigo: guardado?.css ?? inicial.css, rotulo: 'CSS', lingua: 'CSS', aoMudar: mudou });
  const caixas = ex.trocas.map(() => h('input', { type: 'checkbox', id: id('mu'), onchange: () => { mudou(); irVer.hidden = !marcadas().length; } })); (gaveta.caixas || []).forEach(i => { if (caixas[i]) caixas[i].checked = true; });
  const marcadas = () => caixas.map((c, i) => (c.checked ? i : -1)).filter(i => i >= 0);
  const painelCodigo = h('div', { class: 'cr-codigo' }, h('div', { class: 'quadro q-editor' }, h('p', { class: 'q-tit' }, 'HTML'), eH.el), eC ? h('div', { class: 'quadro q-editor' }, h('p', { class: 'q-tit' }, 'CSS'), eC.el) : null);
  const irVer = h('button', { type: 'button', class: 'btn vazado cr-volta', hidden: true, onclick: () => { v.el.scrollIntoView({ block: 'start' }); v.el.querySelector('button')?.focus({ preventScroll: true }); } }, L('Ver na página', 'See it on the page'));
  const painelMud = h('fieldset', { class: 'cr-mudancas' }, h('legend', {}, L('Quais mudanças você faria?', 'Which changes would you make?')), ex.trocas.map((m, i) => h('div', { class: 'cr-op' }, caixas[i], h('label', { for: caixas[i].id }, rico(m.t, 'span')))), irVer);
  const troca = h('div', { class: 'seg cr-modo', role: 'group', 'aria-label': L('Como responder', 'How to answer') }, [['codigo', L('Escrever o código', 'Write the code')], ['mudancas', L('Responder sem código', 'Answer without code')]].map(([k, r]) => h('button', { type: 'button', 'data-k': k, onclick: () => { if (travado) return; modo = k; E.ajustar('semCodigo', k === 'mudancas'); pintar(); mudou(); } }, r)));
  const pintar = () => { painelCodigo.hidden = modo !== 'codigo'; painelMud.hidden = modo === 'codigo'; troca.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.k === modo))); };
  const lista = h('ul', { class: 'cr-metas' }), rotMeta = m => [h('b', {}, `${PASSAGENS[m.p]()}: `), rico(m.t, 'span')];
  const pintarMetas = rs => limpar(lista).append(ex.metas.map((m, i) => { const r = rs?.[i]; return h('li', { class: r ? (r.ok ? 'passou' : 'nao') : '' }, h('span', { class: 'vr-m', 'aria-hidden': 'true' }, r ? (r.ok ? '✓' : '✕') : '·'), h('span', {}, r ? oculto(r.ok ? L('Passa. ', 'Passes. ') : L('Não passa. ', 'Fails. ')) : null, rotMeta(m), r && !r.ok && r.porque ? h('small', {}, r.porque) : null)); }), (rs || []).filter(r => r.extra).map(r => h('li', { class: 'nao' }, h('span', { class: 'vr-m', 'aria-hidden': 'true' }, '✕'), h('span', {}, oculto(L('Não passa. ', 'Fails. ')), rotMeta(r.m), h('small', {}, r.porque)))));
  pintar(); pintarMetas(); if (guardado || gaveta.caixas) mudou(); medidores();
  return {
    el: h('div', { class: 'corrigir' }, v.el, h('div', { class: 'cr-alvo' }, h('p', { class: 'q-tit' }, L('O que precisa funcionar', 'What has to work')), lista), troca, painelCodigo, painelMud),
    focar: () => (modo === 'codigo' ? eH.area : caixas[0]), valores: agora,
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (travado) return; eH.valor = inicial.html; if (eC) eC.valor = inicial.css; caixas.forEach(c => { c.checked = false; }); pintarMetas(); mudou(); } }, L('Recomeçar', 'Start over')),
    async conferir() {
      const a = agora(); if (a.html === inicial.html && a.css === inicial.css) return { vazio: modo === 'codigo' ? L('A página ainda está como chegou. Mude o código e confira.', 'The page is still as it arrived. Change the code, then check.') : L('Escolha pelo menos uma mudança.', 'Choose at least one change.') };
      let rs; try { rs = conferirMetas(ex.metas, { ...a, acoes, lang: document.documentElement.lang }, await medidores()); } catch (e) { console.warn(e); return { vazio: L('O jogo não conseguiu montar essa página. Confira se alguma tag ficou aberta.', 'The game couldn\'t build that page. Check whether a tag was left open.') }; } pintarMetas(rs); lista.classList.remove('velha'); v.montar({ ...a, acoes: ex.acoes });
      const ruins = rs.filter(r => !r.ok); const sobra = modo === 'mudancas' ? marcadas().map(i => ex.trocas[i]).find(m => !m.certa) : null;
      if (!ruins.length && sobra) return { ok: false, quase: true, porque: sobra.porque || null, detalhe: 'sobra', msg: L('A página funciona, mas uma das mudanças marcadas sobra. Conserto bom é o que muda o mínimo.', 'The page works, but one of the changes you ticked isn\'t needed. A good fix changes the least.') };
      if (!ruins.length) return { ok: true, detalhe: modo, passagens: [...new Set(ex.metas.map(m => m.p))].map(k => PASSAGENS[k]()), ver: v.el };
      const efeito = ruins.filter(r => r.m.cuida), r = efeito[0] || ruins[0], errada = modo === 'mudancas' ? marcadas().map(i => ex.trocas[i]).find(m => m.porque) : null;
      return { ok: false, quase: ruins.length === 1, porque: errada?.porque || r.m.porque || null, detalhe: `${modo} ${ruins.length}`,
        msg: `${efeito.length ? L('O conserto criou outro problema. ', 'The fix created another problem. ') : L('A barreira continua. ', 'The barrier is still there. ')}${PASSAGENS[r.m.p]()}: ${tx(r.m.t).replace(/[`*]/g, '')}. ${r.porque}` };
    },
    travar() { travado = true; eH.travar(); eC?.travar(); caixas.forEach(c => { c.disabled = true; }); troca.querySelectorAll('button').forEach(b => { b.disabled = true; }); },
  };
}

function campos(ex) {
  const gs = ex.itens.map(it => { const nome = id('cp'), rs = it.ops.map(o => h('input', { type: 'radio', name: nome, id: id('co') })); return { it, rs }; });
  const els = gs.map(({ it, rs }) => h('fieldset', { class: `cp-item${it.img ? ' com-img' : ''}` }, h('legend', {}, rico(it.rot, 'span')),
    it.img ? h('figure', { class: 'cp-fig' }, h('img', { src: `img/pagina/${tx(it.img)}.webp`, alt: L('Figura descrita logo abaixo', 'Picture described just below'), width: 480, height: 320, loading: 'lazy' }), h('figcaption', {}, h('details', {}, h('summary', {}, L('A figura em palavras', 'The picture in words')), h('p', {}, tx(it.cena))))) : null,
    h('div', { class: 'cp-ops' }, it.ops.map((o, i) => h('div', { class: 'cp-op' }, rs[i], h('label', { for: rs[i].id }, rico(o.t, 'span')))), h('p', { class: 'cp-nota', hidden: true }))));
  return {
    el: h('div', { class: 'campos' }, els), focar: () => gs[0].rs[0],
    conferir() {
      const esc = gs.map(g => g.rs.findIndex(r => r.checked)); if (esc.some(i => i < 0)) return { vazio: L('Escolha uma opção em cada item.', 'Choose one option in each item.') };
      let er = 0, pq = null; gs.forEach((g, k) => { const o = g.it.ops[esc[k]], nota = els[k].querySelector('.cp-nota'); els[k].classList.toggle('errado', !o.certa); els[k].classList.toggle('certo', !!o.certa); nota.hidden = !!o.certa; if (!o.certa) { er++; limpar(nota).append(h('b', {}, '✕ '), rico(o.porque || L('Esta não resolve.', 'This one doesn\'t work.'), 'span')); } });
      return er ? { ok: false, quase: er === 1, porque: pq, msg: L(`${er} de ${gs.length} ainda não servem. O motivo está embaixo de cada um.`, `${er} of ${gs.length} don't work yet. The reason is under each one.`), detalhe: `campos ${er}` } : { ok: true };
    },
    travar() { gs.forEach(g => g.rs.forEach(r => { r.disabled = true; })); },
  };
}

function escrever(ex) {
  const lg = getLang(), gaveta = lerGaveta(ex), cs = ex.campos.map(c => ({ c, i: id('es') })), els = cs.map(({ c, i }) => { const a = h('textarea', { id: i, rows: c.linhas || 2, maxlength: 600, class: 'es-campo' }); return { a, el: h('div', { class: 'es-item' }, h('label', { for: i }, rico(c.rot, 'span')), a, h('ul', { class: 'cr-metas' })) }; });
  els.forEach((e, k) => { e.a.value = gaveta[lg]?.[k] || ''; e.a.addEventListener('input', () => { gaveta[lg] = els.map(x => x.a.value); ex.rascunho?.guardar(JSON.stringify(gaveta)); }); });
  return {
    el: h('div', { class: 'escrever' }, els.map(e => e.el)), focar: () => els[0].a,
    conferir() {
      if (els.some(e => e.a.value.trim().length < 3)) return { vazio: L('Escreva em todos os campos.', 'Write something in every field.') };
      if (els.some(e => e.a.value.trim().split(/\s+/).length < 4)) return { vazio: L('Escreva uma frase completa em cada campo.', 'Write a full sentence in each field.') };
      let falta = 0, pq = null; els.forEach((e, k) => { const txt = e.a.value.trim(), ul = e.el.querySelector('ul'); limpar(ul).append(cs[k].c.provas.map(p => { const ok = (!p.tem || new RegExp(tx(p.tem), 'i').test(txt)) && (!p.sem || !new RegExp(tx(p.sem), 'i').test(txt)) && (!p.max || txt.length <= p.max) && (!p.min || txt.length >= p.min); if (!ok) { falta++; pq ||= p.porque; } return h('li', { class: ok ? 'passou' : 'nao' }, h('span', { class: 'vr-m', 'aria-hidden': 'true' }, ok ? '✓' : '✕'), h('span', {}, oculto(ok ? L('Tem. ', 'Has it. ') : L('Falta. ', 'Missing. ')), rico(p.t, 'span'))); })); });
      return falta ? { ok: false, quase: falta === 1, porque: pq, msg: L('O jogo procura só sinais no texto. Se o seu já diz isso com outras palavras, use também uma palavra da lista.', 'The game only looks for signs in the text. If yours already says it differently, use a word from the list as well.'), detalhe: `escrever ${falta}` } : { ok: true };
    },
    travar() { els.forEach(e => { e.a.readOnly = true; }); },
  };
}

function orcamento(ex) {
  const cx = ex.itens.map(() => h('input', { type: 'checkbox', id: id('or'), onchange: () => somar() })), conta = h('p', { class: 'or-conta', role: 'status' });
  const total = () => ex.itens.reduce((s, it, i) => s + (cx[i].checked ? it.h : 0), 0);
  const somar = () => { conta.textContent = L(`${numeroBR(total())} de ${ex.limite} dias usados`, `${total()} of ${ex.limite} days used`); conta.classList.toggle('passou-limite', total() > ex.limite); }; somar();
  return {
    el: h('div', { class: 'orcamento' }, h('ul', { class: 'or-lista' }, ex.itens.map((it, i) => h('li', {}, cx[i], h('label', { for: cx[i].id }, rico(it.t, 'span'), h('small', {}, tx(it.efeito))), h('b', { class: 'or-h' }, `${it.h} ${it.h === 1 ? L('dia', 'day') : L('dias', 'days')}`)))), conta), focar: () => cx[0],
    conferir() {
      if (!total()) return { vazio: L('Escolha pelo menos um conserto.', 'Choose at least one fix.') };
      if (total() > ex.limite) return { ok: false, msg: L(`Passou ${numeroBR(total() - ex.limite)} ${total() - ex.limite === 1 ? 'dia' : 'dias'} do que existe.`, `That's ${total() - ex.limite} ${total() - ex.limite === 1 ? 'day' : 'days'} over what you have.`), detalhe: 'limite' };
      const falta = ex.itens.filter((it, i) => it.certa && !cx[i].checked), sobra = ex.itens.filter((it, i) => !it.certa && cx[i].checked);
      if (!falta.length && !sobra.length) return { ok: true };
      return { ok: false, quase: falta.length + sobra.length <= 1, porque: (falta[0] || sobra[0]).porque, msg: falta.length ? L('Cabe no prazo, mas alguém ainda não termina a tarefa.', 'It fits the schedule, but someone still can\'t finish the task.') : L('As tarefas funcionam, mas há dias gastos no que não impede ninguém.', 'The tasks work, but days went to something that blocks no one.'), detalhe: `orc ${falta.length} ${sobra.length}` };
    },
    travar() { cx.forEach(c => { c.disabled = true; }); },
  };
}

function contraste(ex) {
  const ls = ex.alvos.map(a => {
    const i = id('ct'), campo = h('input', { type: 'text', id: i, class: 'num-campo ct-hex', value: a.cor, autocomplete: 'off', spellcheck: 'false', maxlength: 7 }), num = h('b', { class: 'ct-num' }), amostra = h('div', { class: 'ct-amostra', 'aria-hidden': 'true' }, tx(a.amostra));
    const mexer = d => { const c = hex(campo.value); if (!c || campo.readOnly) return; campo.value = paraHex(c.map(v => Math.max(0, Math.min(255, v + d)))); ver(); };
    const ver = () => { const c = hex(campo.value), f = hex(a.fundo); num.textContent = c ? L(`${duas(razao(c, f)).replace('.', ',')} para 1`, `${duas(razao(c, f))} to 1`) : L('cor incompleta', 'incomplete colour'); amostra.style.background = a.fundo; if (c) { if (a.borda) { amostra.style.color = '#1c222d'; amostra.style.border = `3px solid ${campo.value.startsWith('#') ? '' : '#'}${campo.value}`; } else amostra.style.color = `${campo.value.startsWith('#') ? '' : '#'}${campo.value}`; } return c; };
    campo.addEventListener('input', ver); ver();
    return { a, campo, ver, el: h('div', { class: 'ct-linha' }, h('p', { class: 'ct-rot' }, h('label', { for: i }, rico(a.rot, 'span')), h('small', {}, L(`fundo ${a.fundo}, mínimo ${String(a.min).replace('.', ',')}`, `background ${a.fundo}, minimum ${a.min}`))), amostra,
      h('div', { class: 'ct-mexe' }, h('button', { type: 'button', class: 'vz-tecla', onclick: () => { mexer(-8); anunciar(num.textContent); } }, L('Escurecer', 'Darker')), campo, h('button', { type: 'button', class: 'vz-tecla', onclick: () => { mexer(8); anunciar(num.textContent); } }, L('Clarear', 'Lighter')), num)) };
  });
  return {
    el: h('div', { class: 'contraste-ex' }, ls.map(l => l.el)), focar: () => ls[0].campo,
    conferir() {
      const cs = ls.map(l => l.ver()); if (cs.some(c => !c)) return { vazio: L('Uma das cores está incompleta. Use o formato #1a2b3c.', 'One of the colours is incomplete. Use the #1a2b3c format.') };
      if (ls.every(l => l.campo.value === l.a.cor)) return { vazio: L('As cores ainda são as que vieram.', 'The colours are still the ones you got.') };
      const ruim = ls.find((l, i) => razao(cs[i], hex(l.a.fundo)) < l.a.min), longe = ls.find((l, i) => l.a.perto && Math.max(...cs[i].map((v, k) => Math.abs(v - hex(l.a.cor)[k]))) > l.a.perto);
      if (ruim) return { ok: false, msg: L(`${tx(ruim.a.rot)}: ainda abaixo de ${String(ruim.a.min).replace('.', ',')}.`, `${tx(ruim.a.rot)}: still below ${ruim.a.min}.`), detalhe: 'contraste' };
      if (longe) return { ok: false, quase: true, porque: longe.a.longe, detalhe: 'longe' };
      return { ok: true };
    },
    travar() { ls.forEach(l => { l.campo.readOnly = true; l.el.querySelectorAll('button').forEach(b => { b.disabled = true; }); }); },
  };
}
export const PROPRIOS = { corrigir, campos, escrever, orcamento, contraste };
