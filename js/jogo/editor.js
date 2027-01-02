// Bat.a11y: o editor de HTML e CSS. Um <textarea> comum (teclado, leitor de tela e celular funcionam como em qualquer campo),
// com as cores por baixo e números de linha. A tecla Tab continua saindo do campo; o recuo tem botão próprio e o Enter o mantém.
import { L } from './i18n.js';
import { h, limpar } from './ui.js';

// HTML: comentário, etiqueta, atributo e valor. CSS: comentário, seletor, propriedade e valor.
const RE_HTML = /(<!--[\s\S]*?-->)|(<\/?[a-zA-Z][\w-]*|\/?>)|("[^"]*"|'[^']*')|(\b[a-zA-Z][\w-]*)(?==)/g;
const RE_CSS = /(\/\*[\s\S]*?\*\/)|(@[\w-]+|[.#]?[\w-]+(?:::?[\w-]+)*(?=[^{};]*\{))|(#[0-9a-fA-F]{3,8}\b|-?\b\d+(?:\.\d+)?(?:px|em|rem|%|s|ms|ch|vw|vh)?)|([\w-]+)(?=\s*:)/g;
export function colorir(cod, lingua) {
  const fr = document.createDocumentFragment(); let u = 0;
  for (const m of cod.matchAll(lingua === 'CSS' ? RE_CSS : RE_HTML)) {
    if (m.index > u) fr.append(cod.slice(u, m.index));
    fr.append(h('span', { class: `cor-${m[1] ? 'com' : m[2] ? 'tag' : m[3] ? 'val' : 'atr'}` }, m[0])); u = m.index + m[0].length;
  }
  fr.append(cod.slice(u)); return fr;
}
// Trecho de código só para ler
export const trecho = (cod, rotulo, lingua) => h('pre', { class: 'trecho', tabindex: '0', role: 'region', 'aria-label': rotulo || L('Trecho de código', 'Code snippet') }, h('code', {}, colorir(cod.replace(/\n$/, ''), lingua)));

export function criarEditor({ codigo, rotulo, aoMudar, lingua = 'HTML' }) {
  const area = h('textarea', { class: 'ed-area', spellcheck: 'false', autocapitalize: 'off', autocomplete: 'off', autocorrect: 'off', wrap: 'off', 'aria-label': rotulo || L('Código', 'Code') });
  const cores = h('pre', { class: 'ed-cores', 'aria-hidden': 'true' }), linhas = h('div', { class: 'ed-linhas', 'aria-hidden': 'true' });
  const pilha = h('div', { class: 'ed-pilha' }, cores, area);
  const sobra = () => { pilha.classList.toggle('tem-mais', area.scrollLeft + area.clientWidth < area.scrollWidth - 4); };
  const pintar = () => {
    limpar(cores).append(colorir(area.value + '\n', lingua));
    const n = area.value.split('\n').length;
    linhas.textContent = Array.from({ length: n }, (_, i) => i + 1).join('\n');
    area.rows = Math.max(4, n); sobra();
  };
  const mudou = () => { pintar(); aoMudar?.(area.value); };
  area.value = codigo;
  area.addEventListener('input', mudou);
  area.addEventListener('scroll', () => { cores.scrollLeft = area.scrollLeft; sobra(); });
  new ResizeObserver(sobra).observe(area);
  area.addEventListener('blur', () => { area.scrollLeft = 0; });
  area.addEventListener('keydown', e => {
    if (area.readOnly) return;
    if (e.key === 'Enter' && !e.ctrlKey && !e.metaKey && !e.shiftKey) { // mantém o recuo da linha de cima
      const l = area.value.slice(0, area.selectionStart).split('\n').pop(), r = (l.match(/^ */) || [''])[0];
      if (r) { e.preventDefault(); area.setRangeText('\n' + r, area.selectionStart, area.selectionEnd, 'end'); mudou(); }
    }
  });
  const SIMB = lingua === 'CSS' ? ['{}', ':', ';', '#', '.', '0'] : ['<>', '</>', '=""', '"', '/', '-'];
  const barra = h('div', { class: 'ed-simbolos', role: 'group', 'aria-label': L('Atalhos do editor', 'Editor shortcuts') }, SIMB.map(v => h('button', { type: 'button', class: 'simb', onclick: () => {
    if (area.readOnly) return;
    area.setRangeText(v, area.selectionStart, area.selectionEnd, 'end'); if (/^(<>|<\/>|\{\}|="")$/.test(v)) area.selectionStart = area.selectionEnd = area.selectionEnd - 1; mudou(); area.focus();
  } }, v)));
  const el = h('div', { class: 'editor' }, h('div', { class: 'ed-folha' }, linhas, pilha), barra);
  pintar();
  return { el, area, get valor() { return area.value; }, set valor(v) { area.value = v; mudou(); },
    travar() { area.readOnly = true; el.classList.add('travado'); barra.querySelectorAll('button').forEach(b => { b.disabled = true; }); } };
}
