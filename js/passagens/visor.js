// Bat.a11y: o visor das quatro passagens. Mostra a mesma página de quatro jeitos: como ela aparece, só com o teclado,
// na ordem da leitura e com a tela em 400%. Os botões da tela fazem o que as teclas fazem, para quem está no celular.
import { L, tx, getLang } from '../jogo/i18n.js';
import { h, limpar, anunciar } from '../jogo/ui.js';
import { Pagina } from './pagina.js';
import { percorrer, anuncioDe, ouvir, nomeDe, papelDe } from './leitura.js';
import { focoVisivel, problemasNoZoom } from './metas.js';

export const PASSAGENS = { visual: () => L('Visual', 'Visual'), teclado: () => L('Teclado', 'Keyboard'), leitura: () => L('Leitura', 'Reading'), ampliada: () => L('Ampliada', 'Zoomed in') };
const DICAS = {
  visual: () => L('A página como aparece na tela. Dá para clicar nela.', 'The page as it shows on screen. You can click it.'),
  teclado: () => L('Só o teclado: entre na página e use Tab, ou use os botões abaixo.', 'Keyboard only: enter the page and press Tab, or use the buttons below.'),
  leitura: () => L('O que um leitor de tela encontra, na ordem. É uma aproximação: cada leitor fala do seu jeito.', 'What a screen reader finds, in order. It\'s an approximation: each reader phrases things its own way.'),
  ampliada: () => L('A mesma página com zoom de 400%: sobram 320 pixels de largura.', 'The same page at 400% zoom: 320 pixels of width are left.'),
};
const MODOS = { tudo: () => L('Tudo, em ordem', 'Everything, in order'), titulo: () => L('Só títulos', 'Headings only'), controle: () => L('Só controles', 'Controls only'), regiao: () => L('Só regiões', 'Regions only') };
let serie = 0;

export function visor(fonte, { passagens = ['visual', 'teclado', 'leitura', 'ampliada'], inicial, palavras, rotulo } = {}) {
  const n = ++serie, feitas = new Set(), pg = Pagina.criar(null, L('Página do exercício', 'Exercise page'));
  let modo = 'tudo', pos = 0, atual = inicial || passagens[0], itens = [], dados = fonte, sujo = true;
  const resolver = d => ({ html: tx(d.html), css: tx(d.css) || '', acoes: Object.fromEntries(Object.entries(d.acoes || {}).map(([k, v]) => [k, tx(v)])), lang: getLang() === 'pt' ? 'pt-BR' : 'en' });
  const abas = h('div', { class: 'vz-abas', role: 'group', 'aria-label': L('Passagens', 'Passages') }, passagens.map(p => h('button', { type: 'button', class: `vz-aba vz-${p}`, 'data-p': p, 'aria-pressed': 'false', onclick: () => trocar(p) }, PASSAGENS[p]())));
  const dica = h('p', { class: 'vz-dica', id: `vz-d${n}` }), tela = h('div', { class: 'vz-tela' }, h('div', { class: 'vz-barra', 'aria-hidden': 'true' }, h('i'), h('i'), h('span', {})), pg.q), painel = h('div', { class: 'vz-painel' });
  const el = h('figure', { class: 'visor', 'aria-label': tx(rotulo) || L('A página, nas passagens', 'The page, across the passages') }, abas, dica, tela, painel,
    palavras ? h('details', { class: 'vz-palavras' }, h('summary', {}, L('A tela em palavras, como chegou', 'The screen in words, as it arrived')), h('p', {}, tx(palavras))) : null);

  const altura = () => { if (!pg.aberta || !pg.doc?.body) return; const a = atual === 'ampliada' ? 440 : Math.min(560, Math.max(90, Math.ceil(pg.doc.body.getBoundingClientRect().height) + 2)); pg.q.style.height = `${a}px`; };
  function montar(d) { if (d) dados = d; sujo = true; if (!pg.aberta) return; pg.montar(resolver(dados)); sujo = false; tela.querySelector('.vz-barra span').textContent = pg.titulo || (pg.inteira ? L('(aba sem título)', '(untitled tab)') : ''); pos = 0; ouvido = null; pintar(); pg.doc.fonts?.ready.then(altura); }
  function trocar(p) { atual = p; feitas.add(p === 'visual' || p === 'ampliada' ? p : ''); if (pg.aberta) pg.focar(null); ouvido = null; pintar(); }
  let ouvido = null;
  const agiu = (ant, foi) => { const f = ouvir(pg.log.slice(ant), pg.foco); ouvido = f.length ? f.map(x => x.texto).join('. ') : foi ? L('(silêncio: algo mudou, mas nada é dito)', '(silence: something changed, but nothing is said)') : L('(silêncio: nada aconteceu)', '(silence: nothing happened)'); altura(); };

  // ---------- teclado ----------
  const linhaFoco = h('p', { class: 'vz-foco' });
  const passo = d => { pg.tab(d); ouvido = null; feitas.add('teclado'); contar(); };
  const tecla = k => { const a = pg.log.length, foi = pg.tecla(k); feitas.add('teclado'); agiu(a, foi); contar(); };
  const contar = () => {
    const f = pg.focaveis(), i = f.indexOf(pg.foco);
    limpar(linhaFoco).append(pg.foco && i >= 0 ? [h('b', {}, `${i + 1}/${f.length} `), L('O foco está em: ', 'Focus is on: '), h('q', {}, anuncioDe(pg.foco)), '. ', focoVisivelAgora() ? L('Dá para ver onde ele está.', 'You can see where it is.') : L('Na tela, nada mostra isso.', 'Nothing on screen shows it.')] : L(`O foco está fora da página. Há ${f.length} ${f.length === 1 ? 'parada' : 'paradas'} de Tab.`, `Focus is outside the page. There ${f.length === 1 ? 'is 1 Tab stop' : `are ${f.length} Tab stops`}.`),
      ouvido ? h('span', { class: 'vz-ouve' }, L('Quem escuta ouve: ', 'A listener hears: '), h('q', {}, ouvido)) : null);
    anunciar(linhaFoco.textContent);
  };
  const focoVisivelAgora = () => focoVisivel(pg, pg.foco);
  const teclado = () => [h('div', { class: 'vz-teclas', role: 'group', 'aria-label': L('Teclas', 'Keys') }, [['Shift+Tab', () => passo(-1)], ['Tab', () => passo(1)], ['Enter', () => tecla('Enter')], [L('Espaço', 'Space'), () => tecla(' ')], ['Esc', () => tecla('Escape')]].map(([r, f]) => h('button', { type: 'button', class: 'vz-tecla', onclick: f }, r))), linhaFoco];

  // ---------- leitura ----------
  const ler = () => {
    const todos = percorrer(pg.doc); itens = modo === 'tudo' ? todos : todos.filter(i => i.tipo === modo); pos = Math.min(pos, Math.max(0, itens.length - 1));
    const lista = h('ol', { class: 'vz-lista', tabindex: '0', 'aria-label': L('O que é lido, em ordem', 'What is read, in order') }, itens.map((i, k) => h('li', { class: `vz-i vz-t-${i.tipo}${k === pos ? ' aqui' : ''}`, 'aria-current': k === pos ? 'true' : null, style: null }, i.texto, i.troca ? h('small', {}, ` (${L('voz em', 'voice in')} ${i.troca})`) : null)));
    return { lista, cena: itens };
  };
  function leitura() {
    const { lista } = ler(), fala = h('p', { class: 'vz-foco' });
    const marcar = () => { [...lista.children].forEach((li, k) => { li.classList.toggle('aqui', k === pos); if (k === pos) li.setAttribute('aria-current', 'true'); else li.removeAttribute('aria-current'); }); const li = lista.children[pos]; if (li) lista.scrollTop = li.offsetTop - lista.clientHeight / 2; limpar(fala).append(ouvido ? [L('Depois da ação, quem escuta ouve: ', 'After the action, a listener hears: '), h('q', {}, ouvido)] : ''); bt.disabled = !(itens[pos]?.tipo === 'controle'); };
    const ir = d => { feitas.add('leitura'); pos = Math.max(0, Math.min(itens.length - 1, pos + d)); ouvido = null; marcar(); anunciar(itens[pos]?.texto || ''); falar(itens[pos]); };
    const bt = h('button', { type: 'button', class: 'vz-tecla', onclick: () => { const i = itens[pos]; if (!i) return; const a = pg.log.length, pode = pg.focaveis().includes(i.el); if (pode) pg.focar(i.el); const foi = pode && /^(button|link|checkbox|switch|radio|tab)$/.test(papelDe(i.el)) ? pg.tecla(/^(checkbox|switch|radio)$/.test(papelDe(i.el)) && i.el.matches('input') ? ' ' : 'Enter', i.el) : false; agiu(a, foi); const o = ouvido, novo = leitura(); limpar(painel).append(...novo); ouvido = o; anunciar(ouvido); } }, L('Ativar', 'Activate'));
    const modos = h('div', { class: 'vz-modos', role: 'group', 'aria-label': L('Como percorrer', 'How to move') }, Object.entries(MODOS).map(([k, r]) => h('button', { type: 'button', class: 'vz-modo', 'aria-pressed': String(modo === k), onclick: () => { modo = k; pos = 0; feitas.add('leitura'); pintar(); painel.querySelector(`.vz-modo[aria-pressed=true]`)?.focus(); } }, r())));
    const voz = 'speechSynthesis' in window ? h('button', { type: 'button', class: 'vz-tecla', 'aria-pressed': String(!!visor.voz), onclick: e => { visor.voz = !visor.voz; e.currentTarget.setAttribute('aria-pressed', String(visor.voz)); if (visor.voz) { falar(itens[pos]); } else speechSynthesis.cancel(); } }, L('Voz', 'Voice')) : null;
    marcar();
    return [modos, itens.length ? lista : h('p', { class: 'vz-nada' }, modo === 'titulo' ? L('Nenhum título. Quem pula de título em título não tem onde pousar.', 'No headings. People who jump from heading to heading have nowhere to land.') : modo === 'regiao' ? L('Nenhuma região marcada.', 'No regions marked.') : L('Nada para ler aqui.', 'Nothing to read here.')),
      h('div', { class: 'vz-teclas' }, h('button', { type: 'button', class: 'vz-tecla', onclick: () => ir(-1) }, L('Anterior', 'Previous')), h('button', { type: 'button', class: 'vz-tecla', onclick: () => ir(1) }, L('Próximo', 'Next')), bt, voz), fala];
  }
  function falar(i) { if (!visor.voz || !i) return; speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(i.texto); u.lang = { pt: 'pt-BR', en: 'en-US', es: 'es-ES', fr: 'fr-FR' }[i.lingua] || 'pt-BR'; u.rate = 1.2; speechSynthesis.speak(u); }

  function pintar() {
    abas.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.p === atual)));
    dica.textContent = DICAS[atual](); el.dataset.passagem = atual; tela.hidden = atual === 'leitura';
    if (!pg.aberta || sujo) return;
    altura();
    limpar(painel).append(atual === 'teclado' ? teclado() : atual === 'leitura' ? leitura() : atual === 'ampliada' ? zoom() : '');
    if (atual === 'teclado') contarSemAviso();
  }
  const contarSemAviso = () => { const f = pg.focaveis(); limpar(linhaFoco).append(L(`O foco está fora da página. Há ${f.length} ${f.length === 1 ? 'parada' : 'paradas'} de Tab.`, `Focus is outside the page. There ${f.length === 1 ? 'is 1 Tab stop' : `are ${f.length} Tab stops`}.`)); };
  const zoom = () => { const p = h('p', { class: 'vz-foco' }); requestAnimationFrame(() => { if (!pg.aberta) return; const x = problemasNoZoom(pg), f = x.filter(o => o.tipo === 'fora').length, c = x.filter(o => o.tipo === 'cortado').length, co = x.some(o => o.tipo === 'cobre'); p.textContent = !x.length ? L('Tudo cabe na largura, e nenhum texto é cortado.', 'Everything fits the width, and no text is cut.') : [f ? L('Parte da página fica fora da tela, à direita.', 'Part of the page is off screen, to the right.') : '', c ? L('Há texto cortado dentro da caixa.', 'Some text is cut inside its box.') : '', co ? L('O que fica preso na tela cobre mais da metade dela.', 'What is pinned covers more than half the screen.') : ''].filter(Boolean).join(' '); }); return p; };

  // a página responde de verdade ao mouse e ao teclado de quem está lá dentro
  pg.pronta.then(() => {
    const d = pg.doc; if (!d) return;
    d.addEventListener('click', e => {
      const a = pg.log.length, t = e.target; if (!(t instanceof pg.win.Element)) return;
      if (t.closest('label, input, select, textarea, summary')) { if (t.closest('label, summary') || /^(checkbox|radio)$/.test(t.type)) { for (let x = t; x && x.nodeType === 1; x = x.parentElement) { const c = x.getAttribute('data-onclick'); if (c) pg.rodar(c, x); } setTimeout(altura); return; } if (!/^(submit|button|reset|image)$/.test(t.type)) return; }
      e.preventDefault(); pg.foco = t.closest('button, a[href], [tabindex]') || pg.foco; const foi = pg.clicar(t); agiu(a, foi); if (atual === 'teclado') contar();
      if (pg.foco && pg.log.slice(a).some(r => r.foco)) pg.foco.focus?.();
    });
    d.addEventListener('submit', e => e.preventDefault());
    d.addEventListener('focusin', e => { if (e.target === pg.foco) return; d.querySelectorAll('.sim-foco').forEach(x => x.classList.remove('sim-foco')); pg.foco = e.target; if (atual === 'teclado') { ouvido = null; feitas.add('teclado'); } });
    d.addEventListener('keydown', e => {
      const t = d.activeElement; if (!['Enter', ' ', 'Escape', 'Tab'].includes(e.key)) return;
      if (e.key === 'Tab') { feitas.add('teclado'); if (pg.modal) { e.preventDefault(); pg.foco = t; pg.tab(e.shiftKey ? -1 : 1); if (!pg.foco) pg.tab(e.shiftKey ? -1 : 1); pg.foco?.focus(); } return; }
      if (t.matches('textarea, select') || (e.key === ' ' && t.matches('input:not([type=checkbox], [type=radio], [type=submit], [type=button])'))) return;
      if (e.key === ' ' && t.matches('input[type=checkbox], input[type=radio], summary')) return; // o navegador já faz
      if (e.key === 'Enter' && t.matches('summary')) return;
      e.preventDefault(); pg.foco = t === d.body ? null : t; const a = pg.log.length; tecla(e.key); if (pg.foco && pg.log.slice(a).some(r => r.foco || r.janela)) pg.foco.focus();
    });
    montar();
  });
  feitas.add(atual === 'visual' || atual === 'ampliada' ? atual : ''); pintar();
  return { el, montar, trocar, pg, feitas, get passagem() { return atual; }, nome: nomeDe };
}
