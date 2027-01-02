// Bat.a11y: oficina livre. O HTML da própria pessoa nas quatro passagens, a nota da ferramenta (axe-core), a conta de contraste,
// a lista de verificação para levar e a cena de papel, que a pessoa dobra e descreve. Nada sai do aparelho.
import { t, tx, L } from './i18n.js';
import { h, limpar, rodape, rico, anunciar } from './ui.js';
import * as E from './estado.js';
import { lerRascunho, guardarRascunho } from './rascunho.js';
import { criarEditor } from './editor.js';
import { visor, PASSAGENS } from '../passagens/visor.js';
import { passarFerramenta, medidores } from '../passagens/quadros.js';
import { conferirMetas } from '../passagens/metas.js';
import { montarExercicio } from './exercicios.js';

export function baixar(nome, dados, tipo = 'text/markdown') {
  const a = h('a', { href: dados instanceof Blob ? URL.createObjectURL(dados) : URL.createObjectURL(new Blob([dados], { type: `${tipo};charset=utf-8` })), download: nome }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
}
const marcar = () => { if (!E.estado().ajustes.oficina) E.ajustar('oficina', 1); };
const EXEMPLO = () => L(`<html lang="pt-BR">
<title>Padaria da esquina</title>
<main>
  <h1>Padaria da esquina</h1>
  <p>Pão quente às 7h e às 16h.</p>
  <form>
    <label for="nome">Seu nome</label>
    <input id="nome" autocomplete="name">
    <button>Encomendar pão</button>
  </form>
</main>`, `<html lang="en">
<title>Corner bakery</title>
<main>
  <h1>Corner bakery</h1>
  <p>Warm bread at 7 am and 4 pm.</p>
  <form>
    <label for="name">Your name</label>
    <input id="name" autocomplete="name">
    <button>Order bread</button>
  </form>
</main>`);
const PROVAS = () => [
  { p: 'leitura', idioma: '[a-z]{2}', t: L('O idioma da página está declarado.', 'The page language is declared.') },
  { p: 'leitura', tituloDaAba: '\\S{3}', t: L('A aba tem título.', 'The tab has a title.') },
  { p: 'leitura', titulos: 'ordem', t: L('Há um h1, e os níveis não pulam.', 'There\'s one h1 and levels don\'t skip.') },
  { p: 'leitura', existe: { papel: 'main' }, t: L('O conteúdo principal está marcado.', 'The main content is marked.') },
  { p: 'leitura', nomes: 'a[href], button, input:not([type=hidden]), select, textarea, img:not([alt=""]), [role=button], summary', t: L('Todo controle e toda imagem têm nome.', 'Every control and image has a name.') },
  { p: 'teclado', focoVisivel: true, t: L('Dá para ver onde o foco está.', 'You can see where focus is.') },
  { p: 'teclado', semTabindexPositivo: true, t: L('Ninguém fura a fila do Tab.', 'Nothing jumps the Tab queue.') },
  { p: 'visual', contraste: 'p, li, a, h1, h2, h3, h4, label, button, td, th, span', grande: true, t: L('O texto tem contraste de 4,5, ou de 3 se for grande.', 'Text has 4.5 contrast, or 3 if it\'s large.') },
  { p: 'visual', alvo: 'button, input:not([type=hidden], [type=checkbox], [type=radio]), select', t: L('Botões e campos têm pelo menos 24 por 24 pixels (a norma também aceita alvo menor com espaço livre em volta).', 'Buttons and fields are at least 24 by 24 pixels (the standard also accepts smaller targets with enough space around them).') },
  { p: 'ampliada', refluxo: true, t: L('Com zoom de 400%, nada é cortado.', 'At 400% zoom, nothing is cut.') },
];
// a lista que a pessoa leva
const LISTA = () => [
  [L('Antes de olhar a tela', 'Before looking at the screen'), [L('Quais são as tarefas essenciais desta página?', 'What are this page\'s essential tasks?'), L('Quem já reclamou que não conseguiu? O que foi feito?', 'Who has already said they couldn\'t do it? What was done?')]],
  ['Visual', [L('Texto com contraste de 4,5 para 1; texto grande, ícones e contornos de campo com 3 para 1', 'Text at 4.5 to 1; large text, icons and field outlines at 3 to 1'), L('Nenhuma informação só por cor, posição ou forma', 'No information by colour, position or shape alone'), L('Movimento que para, e que respeita a preferência do aparelho', 'Motion that stops, and respects the device preference')]],
  [L('Teclado', 'Keyboard'), [L('Dá para fazer a tarefa inteira só com Tab, Enter, Espaço e setas', 'The whole task works with Tab, Enter, Space and arrows only'), L('O foco aparece sempre, numa ordem que faz sentido, e nunca fica preso', 'Focus is always visible, in a sensible order, and never trapped'), L('Alvos de pelo menos 24 por 24 pixels, e outra forma de fazer o que se arrasta', 'Targets of at least 24 by 24 pixels, and another way to do anything dragged')]],
  [L('Leitura', 'Reading'), [L('Um título por assunto, em níveis que não pulam', 'One heading per subject, in levels that don\'t skip'), L('Todo controle tem nome, papel e estado', 'Every control has a name, a role and a state'), L('Imagem com informação tem texto; decoração fica em silêncio', 'Images with information have text; decoration stays silent'), L('O erro diz o que houve, no campo certo, e é anunciado', 'Errors say what happened, on the right field, and are announced')]],
  [L('Ampliada', 'Zoomed in'), [L('Com 400% de zoom, nada é cortado nem exige rolar para os dois lados', 'At 400% zoom nothing is cut or needs scrolling both ways')]],
  [L('Som e vídeo', 'Sound and video'), [L('Legenda, transcrição e, quando a imagem conta algo, audiodescrição', 'Captions, a transcript and, when the picture carries meaning, audio description'), L('Conteúdo importante em Libras, feito com pessoas surdas', 'Important content in sign language, made with Deaf people')]],
  [L('Com gente', 'With people'), [L('Pessoas com deficiência testaram as tarefas essenciais e foram pagas por isso', 'People with disabilities tested the essential tasks and were paid for it'), L('Há um canal para avisar de uma barreira, e alguém responde', 'There\'s a channel to report a barrier, and someone answers')]],
];

// cena de papel: peças simples em relevo; a descrição é de quem montou
const PECAS = () => [['bat', L('a Bat', 'Bat')], ['iris', 'Íris'], ['caio', 'Caio'], ['mel', 'Mel'], ['lume', 'Lume'], ['porta', L('a porta aberta', 'the open door')], ['lua', L('a lua', 'the moon')], ['planta', L('a planta', 'the plant')]];
const LUGARES = () => [['a1', L('à esquerda, no alto', 'top left')], ['a2', L('no meio, no alto', 'top middle')], ['a3', L('à direita, no alto', 'top right')], ['b1', L('à esquerda, embaixo', 'bottom left')], ['b2', L('no meio, embaixo', 'bottom middle')], ['b3', L('à direita, embaixo', 'bottom right')]];

export function telaOficina(raiz) {
  const g = lerRascunho('oficina') || {}, guardar = () => guardarRascunho('oficina', { html: eH.valor, css: eC.valor, lista: [...lista.querySelectorAll('input')].map(i => (i.checked ? 1 : 0)).join(''), cena, desc: desc.value });
  // ---------- a página da pessoa ----------
  const v = visor({ html: g.html || EXEMPLO(), css: g.css || '' }, { rotulo: L('A sua página, nas passagens', 'Your page, across the passages') });
  let esp; const mudou = () => { clearTimeout(esp); esp = setTimeout(() => { v.montar({ html: eH.valor, css: eC.valor }); guardar(); }, 400); };
  const eH = criarEditor({ codigo: g.html || EXEMPLO(), rotulo: L('O seu HTML', 'Your HTML'), aoMudar: mudou }), eC = criarEditor({ codigo: g.css || '', rotulo: L('O seu CSS', 'Your CSS'), lingua: 'CSS', aoMudar: mudou });
  const res = h('div', { class: 'of-res', role: 'status' });
  const passar = async e => {
    const b = e.currentTarget; b.disabled = true; marcar(); const P = PROVAS(), dados = { html: eH.valor, css: eC.valor, acoes: {}, lang: 'pt-BR' };
    try {
      const rs = conferirMetas(P, dados, await medidores()); let axe = null; limpar(res).append(h('p', {}, L('Conferindo…', 'Checking…')));
      try { axe = await passarFerramenta(dados); } catch { /* sem a ferramenta, ficam as provas do jogo */ }
      limpar(res).append(h('ul', { class: 'cr-metas' }, rs.map(r => h('li', { class: r.ok ? 'passou' : 'nao' }, h('span', { class: 'vr-m', 'aria-hidden': 'true' }, r.ok ? '✓' : '✕'), h('span', {}, h('b', {}, `${PASSAGENS[r.m.p]()}: `), tx(r.m.t), !r.ok && r.porque ? h('small', {}, r.porque) : null)))),
        h('h3', {}, L('O que a ferramenta automática diz (axe-core)', 'What the automated tool says (axe-core)')), axe == null ? h('p', {}, L('A ferramenta não carregou agora.', 'The tool didn\'t load this time.')) : axe.length ? h('ul', {}, axe.map(x => h('li', {}, h('code', {}, x.id), ` (${x.n}): `, h('span', { lang: 'en' }, x.ajuda)))) : h('p', {}, L('Nenhuma falha detectada. Isso não quer dizer que a página é acessível: quer dizer que as regras desta ferramenta não acharam erro. O resto, alguém precisa conferir.', 'No failures detected. That doesn\'t mean the page is accessible: it means this tool\'s rules found no error. Someone has to check the rest.')));
    } finally { b.disabled = false; }
  };
  // ---------- contraste ----------
  const fundo = h('input', { type: 'text', id: 'of-fundo', value: '#ffffff', maxlength: 7, class: 'num-campo ct-hex', spellcheck: 'false' }), caixaCt = h('div', {});
  const montarCt = () => { const f = /^#?[0-9a-f]{6}$/i.test(fundo.value.trim()) ? (fundo.value.trim()[0] === '#' ? fundo.value.trim() : `#${fundo.value.trim()}`) : '#ffffff'; limpar(caixaCt).append(montarExercicio({ tipo: 'contraste', alvos: [{ rot: L('Cor do texto', 'Text colour'), fundo: f, cor: '#767676', min: 4.5, amostra: L('Escute. Sinta. Abra o caminho.', 'Listen. Feel. Open the way.') }] }).el); };
  fundo.addEventListener('change', montarCt); montarCt();
  // ---------- lista ----------
  let k = 0; const lista = h('div', { class: 'of-lista-v' }, LISTA().map(([tit, its]) => h('section', {}, h('h3', {}, tit), h('ul', {}, its.map(x => { const i = `lv-${k++}`, c = h('input', { type: 'checkbox', id: i, onchange: () => guardar() }); c.checked = (g.lista || '')[k - 1] === '1'; return h('li', {}, c, h('label', { for: i }, x)); })))));
  const exportar = () => { marcar(); guardar(); let n = 0; baixar(L('lista-de-acessibilidade.md', 'accessibility-checklist.md'), `# ${L('Lista de verificação de acessibilidade', 'Accessibility checklist')}\n\n${LISTA().map(([a, its]) => `## ${a}\n\n${its.map(x => `- [${lista.querySelectorAll('input')[n++].checked ? 'x' : ' '}] ${x}`).join('\n')}`).join('\n\n')}\n\n${L('Esta lista não certifica nada. Ela ajuda a achar barreiras; quem diz se o serviço funciona são as pessoas que o usam.', 'This list certifies nothing. It helps find barriers; the people who use the service say whether it works.')}\n`); };
  // ---------- cena ----------
  const cena = { ...(g.cena || { b1: 'caio', a2: 'bat', b3: 'porta' }) }, palco = h('div', { class: 'of-cena', role: 'img' }), desc = h('textarea', { id: 'of-desc', rows: 3, maxlength: 400, class: 'es-campo' }); desc.value = g.desc || '';
  const pintarCena = () => { const P = Object.fromEntries(PECAS()), LG = LUGARES(); limpar(palco).append(LG.map(([l]) => (cena[l] ? h('img', { class: `oc-${l}`, src: `img/cena-livre/${cena[l]}.webp`, alt: '', width: 260, height: 220 }) : null))); palco.setAttribute('aria-label', desc.value.trim() || L('Cena ainda sem descrição: ', 'Scene with no description yet: ') + LG.filter(([l]) => cena[l]).map(([l, r]) => `${P[cena[l]]} ${r}`).join(', ')); };
  const escolhas = LUGARES().map(([l, r]) => { const s = h('select', { id: `oc-${l}`, onchange: () => { if (s.value) cena[l] = s.value; else delete cena[l]; pintarCena(); guardar(); } }, h('option', { value: '' }, L('vazio', 'empty')), PECAS().map(([v, n]) => h('option', { value: v }, n))); s.value = cena[l] || ''; return h('p', {}, h('label', { for: `oc-${l}` }, r), s); });
  desc.addEventListener('input', () => { pintarCena(); guardar(); }); pintarCena();
  const baixarCena = async () => {
    marcar(); const W = 1200, H = 800, c = h('canvas', { width: W, height: H }), x = c.getContext('2d'); const img = s => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = s; });
    x.drawImage(await img('img/cena-livre/fundo.webp'), 0, 0, W, H); for (const [l] of LUGARES()) if (cena[l]) { const i = await img(`img/cena-livre/${cena[l]}.webp`), w = 370, hh = w * i.height / i.width, cx = [210, 600, 990][+l[1] - 1], by = l[0] === 'a' ? 400 : 760; x.drawImage(i, cx - w / 2, by - hh, w, hh); }
    c.toBlob(b => { baixar(L('minha-cena.png', 'my-scene.png'), b); if (desc.value.trim()) baixar(L('minha-cena-descricao.txt', 'my-scene-description.txt'), desc.value.trim(), 'text/plain'); anunciar(L('Cena baixada.', 'Scene downloaded.')); });
  };
  const mesa = (tit, sub, ...f) => h('section', { class: 'of-mesa' }, h('h2', {}, tit), sub ? rico(sub) : null, f);
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel oficina' }, h('h1', { tabindex: '-1' }, t('oficina')), h('p', { class: 'lead' }, L('Traga um pedaço de página sua e passe por ela de quatro jeitos. Tudo fica neste aparelho.', 'Bring a piece of your own page and go through it four ways. Everything stays on this device.')),
    mesa(L('A sua página', 'Your page'), L('Cole o HTML e o CSS. Scripts, imagens de fora e vídeos não entram: aqui se confere a estrutura.', 'Paste the HTML and CSS. Scripts, outside images and videos are left out: this checks structure.'), v.el, h('div', { class: 'cr-codigo' }, h('div', { class: 'quadro q-editor' }, h('p', { class: 'q-tit' }, 'HTML'), eH.el), h('div', { class: 'quadro q-editor' }, h('p', { class: 'q-tit' }, 'CSS'), eC.el)), h('p', { class: 'acoes' }, h('button', { type: 'button', class: 'btn tinta of-passar', onclick: passar }, L('Passar pelas quatro', 'Go through all four'))), res),
    mesa(L('Conta de contraste', 'Contrast sums'), null, h('p', { class: 'num-linha' }, h('label', { for: 'of-fundo' }, L('Cor do fundo', 'Background colour')), fundo), caixaCt),
    mesa(L('Lista para levar', 'Checklist to take'), L('Marque o que já conferiu e baixe em Markdown.', 'Tick what you\'ve checked and download it as Markdown.'), lista, h('p', { class: 'acoes' }, h('button', { type: 'button', class: 'btn tinta of-exportar', onclick: exportar }, L('Baixar a lista', 'Download the checklist')))),
    mesa(L('A sua cena de papel', 'Your paper scene'), L('Monte a cena e descreva para quem não vai vê-la. A descrição é sua: o jogo não escreve por você.', 'Build the scene and describe it for someone who won\'t see it. The description is yours: the game doesn\'t write it for you.'), palco, h('div', { class: 'of-lugares' }, escolhas), h('div', { class: 'es-item' }, h('label', { for: 'of-desc' }, L('A cena em palavras', 'The scene in words')), desc), h('p', { class: 'acoes' }, h('button', { type: 'button', class: 'btn tinta of-cena-b', onclick: baixarCena }, L('Baixar a cena', 'Download the scene'))))), rodape()));
  raiz.querySelector('h1').focus();
}
