// Bat.a11y: a passagem de leitura. Calcula o papel, o nome e o estado de cada elemento e monta, em ordem, o que
// um leitor de tela encontraria na página. É uma aproximação das regras do navegador (accname 1.2 e HTML-AAM),
// conferida com a árvore de acessibilidade do Chromium em testes/leitura.mjs; cada leitor de tela fala do seu jeito.
import { L } from '../jogo/i18n.js';

const limpa = s => String(s || '').replace(/\s+/g, ' ').trim();
const DO_CONTEUDO = new Set(['button', 'link', 'heading', 'cell', 'gridcell', 'columnheader', 'rowheader', 'checkbox', 'radio', 'switch', 'tab', 'option', 'menuitem', 'treeitem', 'tooltip']);
const REGIOES = { banner: () => L('cabeçalho da página', 'banner'), navigation: () => L('navegação', 'navigation'), main: () => L('conteúdo principal', 'main'), contentinfo: () => L('rodapé da página', 'content info'), complementary: () => L('complementar', 'complementary'), search: () => L('busca', 'search'), region: () => L('região', 'region'), form: () => L('formulário', 'form') };
const PAPEIS = {
  button: () => L('botão', 'button'), link: () => 'link', checkbox: () => L('caixa de marcar', 'checkbox'), radio: () => L('botão de opção', 'radio button'), switch: () => L('interruptor', 'switch'),
  textbox: () => L('campo de texto', 'edit text'), searchbox: () => L('campo de busca', 'search field'), combobox: () => L('lista de opções', 'combo box'), listbox: () => L('lista de opções', 'list box'), spinbutton: () => L('campo de número', 'spin button'), slider: () => L('controle deslizante', 'slider'),
  img: () => L('imagem', 'image'), dialog: () => L('janela', 'dialog'), alertdialog: () => L('janela de aviso', 'alert dialog'), status: () => L('área de aviso', 'status'), alert: () => L('alerta', 'alert'), tab: () => L('aba', 'tab'), tablist: () => L('lista de abas', 'tab list'), tabpanel: () => L('painel da aba', 'tab panel'), group: () => L('grupo', 'group'), radiogroup: () => L('grupo de opções', 'radio group'), progressbar: () => L('barra de progresso', 'progress bar'), date: () => L('campo de data', 'date field'),
};
export const nomePapel = p => (PAPEIS[p] || REGIOES[p] || (() => p))();

const win = el => el.ownerDocument.defaultView;
export function escondido(el) { // fora da leitura: sem exibição, invisível ou com aria-hidden
  for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
    if (n.getAttribute('aria-hidden') === 'true' || win(n).getComputedStyle(n).display === 'none') return true;
    if (n.parentElement?.tagName === 'DETAILS' && !n.parentElement.open && n.tagName !== 'SUMMARY') return true;
  }
  return win(el).getComputedStyle(el).visibility !== 'visible';
}
const rotulosDe = el => [...(el.labels || [])];
const refs = (el, a) => (el.getAttribute(a) || '').split(/\s+/).filter(Boolean).map(i => el.ownerDocument.getElementById(i)).filter(Boolean);

export function papelDe(el) {
  const explicito = (el.getAttribute('role') || '').trim().split(/\s+/)[0];
  if (explicito && !(['none', 'presentation'].includes(explicito) && (el.hasAttribute('tabindex') || el.matches('a[href], button, input, select, textarea')))) return explicito === 'none' || explicito === 'presentation' ? '' : explicito === 'image' ? 'img' : explicito;
  const g = el.tagName;
  if (/^H[1-6]$/.test(g)) return 'heading';
  switch (g) {
    case 'A': return el.hasAttribute('href') ? 'link' : '';
    case 'BUTTON': case 'SUMMARY': return 'button';
    case 'INPUT': return { checkbox: 'checkbox', radio: 'radio', button: 'button', submit: 'button', reset: 'button', image: 'button', range: 'slider', number: 'spinbutton', search: 'searchbox', date: 'date', hidden: '' }[el.type] ?? 'textbox';
    case 'TEXTAREA': return 'textbox';
    case 'SELECT': return el.multiple || el.size > 1 ? 'listbox' : 'combobox';
    case 'IMG': return el.getAttribute('alt') === '' ? '' : 'img';
    case 'SVG': case 'svg': return nomeDe(el) ? 'img' : '';
    case 'NAV': return 'navigation'; case 'MAIN': return 'main'; case 'ASIDE': return 'complementary'; case 'SEARCH': return 'search';
    case 'HEADER': return el.parentElement?.closest('article, aside, main, nav, section') ? '' : 'banner';
    case 'FOOTER': return el.parentElement?.closest('article, aside, main, nav, section') ? '' : 'contentinfo';
    case 'SECTION': return nomeProprio(el) ? 'region' : ''; case 'FORM': return nomeProprio(el) ? 'form' : '';
    case 'UL': case 'OL': case 'MENU': return 'list'; case 'LI': return el.closest('ul, ol, menu') ? 'listitem' : '';
    case 'TABLE': return 'table'; case 'TR': return 'row'; case 'TD': return 'cell'; case 'TH': return el.getAttribute('scope') === 'row' || (!el.getAttribute('scope') && el.parentElement.querySelector('td') && !el.previousElementSibling) ? 'rowheader' : 'columnheader';
    case 'CAPTION': return 'caption'; case 'FIGURE': return 'figure'; case 'FIELDSET': return 'group'; case 'DIALOG': return 'dialog'; case 'OUTPUT': return 'status'; case 'PROGRESS': return 'progressbar'; case 'ARTICLE': return 'article';
    default: return '';
  }
}
const nomeProprio = el => limpa(refs(el, 'aria-labelledby').map(e => textoDe(e, true)).join(' ')) || limpa(el.getAttribute('aria-label')) || limpa(el.getAttribute('title'));

// texto de um pedaço da página do jeito que entra num nome: usa o alt das imagens e ignora o que está escondido
export function textoDe(no, forcar = false, visto = new Set()) {
  if (no.nodeType === 3) return no.nodeValue;
  if (no.nodeType !== 1 || visto.has(no)) return '';
  if (!forcar && (no.getAttribute('aria-hidden') === 'true' || win(no).getComputedStyle(no).display === 'none')) return '';
  if (!forcar && win(no).getComputedStyle(no).visibility !== 'visible' && !no.children.length) return '';
  visto.add(no);
  if (no.hasAttribute('aria-label') && limpa(no.getAttribute('aria-label'))) return ` ${no.getAttribute('aria-label')} `;
  if (no.tagName === 'IMG') return ` ${no.getAttribute('alt') ?? ''} `;
  if (no.tagName.toLowerCase() === 'svg') return ` ${no.querySelector('title')?.textContent || ''} `;
  if (/^(STYLE|SCRIPT)$/.test(no.tagName)) return '';
  if (no.tagName === 'SELECT') return ` ${no.selectedOptions[0]?.textContent || ''} `;
  if (no.tagName === 'INPUT') return /^(button|submit)$/.test(no.type) ? ` ${no.value} ` : /^(checkbox|radio|hidden)$/.test(no.type) ? '' : ` ${no.value} `;
  const t = [...no.childNodes].map(n => textoDe(n, false, visto)).join('');
  return /^inline$/.test(win(no).getComputedStyle(no).display) ? t : ` ${t} `;
}
export function nomeDe(el) {
  const ref = limpa(refs(el, 'aria-labelledby').map(e => textoDe(e, true)).join(' ')); if (ref) return ref;
  const al = limpa(el.getAttribute('aria-label')); if (al) return al;
  const g = el.tagName.toUpperCase();
  if (g === 'IMG') { const a = el.getAttribute('alt'); return a != null ? limpa(a) : limpa(el.getAttribute('title')); }
  if (g === 'SVG') return limpa(el.querySelector(':scope > title')?.textContent);
  if (g === 'INPUT' && /^(button|submit|reset)$/.test(el.type)) return limpa(el.value) || (el.type === 'submit' ? L('Enviar', 'Submit') : el.type === 'reset' ? L('Limpar', 'Reset') : limpa(el.title));
  if (/^(INPUT|SELECT|TEXTAREA)$/.test(g)) { const r = limpa(rotulosDe(el).map(e => { const c = e.cloneNode(true); return e.contains(el) ? limpa([...e.childNodes].filter(n => n !== el).map(n => (n.nodeType === 1 && n.contains(el) ? [...n.childNodes].filter(x => x !== el).map(x => textoDe(x)).join('') : textoDe(n))).join('')) : (c, textoDe(e)); }).join(' ')); return r || limpa(el.title) || limpa(el.getAttribute('placeholder')); }
  if (g === 'FIELDSET') return limpa(textoDe(el.querySelector(':scope > legend') || el.ownerDocument.createTextNode(''))) || limpa(el.title);
  if (g === 'TABLE') { const c = el.querySelector(':scope > caption'); return c ? limpa(textoDe(c)) : limpa(el.title); }
  if (g === 'FIGURE') { const c = el.querySelector(':scope > figcaption'); return c ? limpa(textoDe(c)) : limpa(el.title); }
  const p = g === 'SUMMARY' ? 'button' : papelSeguro(el);
  if (DO_CONTEUDO.has(p)) return limpa([...el.childNodes].map(n => textoDe(n)).join('')) || limpa(el.title);
  return limpa(el.title);
}
const papelSeguro = el => (el.tagName.toLowerCase() === 'svg' ? 'img' : papelDe(el));
export function descricaoDe(el) { const r = limpa(refs(el, 'aria-describedby').map(e => textoDe(e, true)).join(' ')); if (r) return r; const d = limpa(el.getAttribute('aria-description')); if (d) return d; const ti = limpa(el.title); return ti && ti !== nomeDe(el) ? ti : ''; }

const nivelDe = el => +(el.getAttribute('aria-level') || el.tagName[1] || 2);
function estadosDe(el, p) {
  const e = [], a = n => el.getAttribute(n);
  const exp = a('aria-expanded') ?? (el.tagName === 'SUMMARY' ? String(el.parentElement.open) : null);
  if (exp === 'true') e.push(L('expandido', 'expanded')); if (exp === 'false') e.push(L('recolhido', 'collapsed'));
  if (['checkbox', 'radio', 'switch'].includes(p)) { const m = el.matches('input') ? el.checked : a('aria-checked') === 'true'; e.push(p === 'switch' ? (m ? L('ligado', 'on') : L('desligado', 'off')) : m ? L('marcado', 'checked') : L('não marcado', 'not checked')); }
  if (a('aria-pressed')) e.push(a('aria-pressed') === 'true' ? L('pressionado', 'pressed') : L('não pressionado', 'not pressed'));
  if (p === 'tab') e.push(a('aria-selected') === 'true' ? L('selecionada', 'selected') : L('não selecionada', 'not selected'));
  if (a('aria-current') && a('aria-current') !== 'false') e.push(a('aria-current') === 'page' ? L('página atual', 'current page') : L('item atual', 'current'));
  if (el.required || a('aria-required') === 'true') e.push(L('obrigatório', 'required'));
  if (a('aria-invalid') === 'true') e.push(L('valor inválido', 'invalid entry'));
  if (el.disabled || a('aria-disabled') === 'true') e.push(L('desativado', 'unavailable'));
  if (a('aria-haspopup') && a('aria-haspopup') !== 'false') e.push(L('abre outra janela ou menu', 'has pop-up'));
  return e;
}
const linguaDe = el => (el.closest('[lang]')?.getAttribute('lang') || '').toLowerCase().split('-')[0];
const NOME_LINGUA = { en: ['inglês', 'English'], pt: ['português', 'Portuguese'], es: ['espanhol', 'Spanish'], fr: ['francês', 'French'] };

// o que se ouve quando o foco chega num elemento
export function anuncioDe(el, { ordem = false } = {}) {
  const p = papelDe(el), n = nomeDe(el), partes = [];
  if (p === 'heading') partes.push(L(`título nível ${nivelDe(el)}`, `heading level ${nivelDe(el)}`), n);
  else if (p === 'img') partes.push(nomePapel(p), n || (el.tagName === 'IMG' ? L(`arquivo ${arquivo(el)}`, `file ${arquivo(el)}`) : ''));
  else if (!p && !ordem) partes.push(n || limpa(textoDe(el)) || L('(nada é dito)', '(nothing is said)'));
  else {
    const campo = ['textbox', 'searchbox', 'combobox', 'spinbutton', 'slider', 'date'].includes(p);
    partes.push(n || (campo ? L('(sem nome)', '(no name)') : ['button', 'link', 'checkbox', 'radio', 'switch'].includes(p) ? L('(sem nome)', '(no name)') : ''), p ? nomePapel(p) : '');
    if (campo) { const v = el.tagName === 'SELECT' ? el.selectedOptions[0]?.textContent : el.value; partes.push(limpa(v) || L('em branco', 'blank')); }
  }
  partes.push(...estadosDe(el, p)); const d = descricaoDe(el); if (d && p) partes.push(d);
  return partes.filter(Boolean).join(', ');
}
const arquivo = el => el.getAttribute('data-arquivo') || (el.getAttribute('src') || '').split('/').pop();

// a página inteira, em ordem: [{ texto, tipo, el, nivel }]
export function percorrer(doc) {
  const itens = [], base = linguaDe(doc.documentElement);
  const por = (texto, tipo, el, extra = {}) => { if (limpa(texto)) { const l = linguaDe(el), troca = l && base && l !== base ? NOME_LINGUA[l]?.[L(0, 1)] || l : ''; itens.push({ texto: limpa(texto), tipo, el, lingua: l, ...(troca ? { troca } : {}), ...extra }); } };
  let corrida = '', donoCorrida = null;
  const soltar = () => { if (limpa(corrida)) por(corrida, 'texto', donoCorrida); corrida = ''; donoCorrida = null; };
  const andar = no => {
    if (no.nodeType === 3) { if (no.nodeValue.trim()) donoCorrida ||= no.parentElement; corrida += no.nodeValue; return; }
    if (no.nodeType !== 1 || /^(STYLE|SCRIPT|DATALIST)$/.test(no.tagName)) return;
    const cs = win(no).getComputedStyle(no); if (no.getAttribute('aria-hidden') === 'true' || cs.display === 'none') return;
    if (no.parentElement?.tagName === 'DETAILS' && !no.parentElement.open && no.tagName !== 'SUMMARY') return;
    if (cs.visibility !== 'visible' && ![...no.querySelectorAll('*')].some(x => win(x).getComputedStyle(x).visibility === 'visible')) return;
    const p = no.tagName.toLowerCase() === 'svg' ? (nomeDe(no) ? 'img' : '') : papelDe(no), filhos = () => [...no.childNodes].forEach(andar);
    if (no.tagName === 'IMG' && no.getAttribute('alt') === '') return;
    if (no.tagName.toLowerCase() === 'svg' && !p) return;
    if (p === 'heading') { soltar(); por(anuncioDe(no), 'titulo', no, { nivel: nivelDe(no) }); return; }
    if (['button', 'link', 'checkbox', 'radio', 'switch', 'textbox', 'searchbox', 'combobox', 'listbox', 'spinbutton', 'slider', 'date', 'tab', 'menuitem'].includes(p)) { soltar(); por(anuncioDe(no), 'controle', no); return; }
    if (p === 'img') { soltar(); por(anuncioDe(no), 'imagem', no); return; }
    if (REGIOES[p] || ['dialog', 'alertdialog'].includes(p)) { soltar(); const n = nomeDe(no); por([nomePapel(p), n].filter(Boolean).join(', '), 'regiao', no); filhos(); soltar(); return; }
    if (['status', 'alert'].includes(p)) { soltar(); filhos(); soltar(); return; }
    if (p === 'list') { soltar(); const n = [...no.children].filter(x => papelDe(x) === 'listitem' && !escondido(x)).length; if (n) por(L(`lista com ${n} ${n === 1 ? 'item' : 'itens'}`, `list with ${n} item${n === 1 ? '' : 's'}`), 'lista', no); filhos(); soltar(); return; }
    if (p === 'table') { soltar(); tabela(no); return; }
    if (p === 'group' || p === 'radiogroup' || p === 'tablist') { soltar(); const n = nomeDe(no); if (n) por(`${nomePapel(p)}, ${n}`, 'grupo', no); [...no.childNodes].filter(x => x.tagName !== 'LEGEND').forEach(andar); soltar(); return; }
    if (p === 'figure') { soltar(); filhos(); soltar(); return; }
    if (no.tagName === 'LABEL' && no.control && !escondido(no.control) && [...no.childNodes].every(x => x.nodeType === 3 || x === no.control || !x.matches?.('a, button'))) { if (no.contains(no.control)) { soltar(); andar(no.control); return; } }
    const bloco = !/^inline/.test(cs.display) || no.tagName === 'BR'; if (bloco) soltar(); filhos(); if (bloco) soltar();
  };
  function tabela(tb) {
    const ls = [...tb.rows], col = Math.max(0, ...ls.map(r => r.cells.length)), n = nomeDe(tb); por([L('tabela', 'table'), n, L(`${ls.length} linhas e ${col} colunas`, `${ls.length} rows and ${col} columns`)].filter(Boolean).join(', '), 'tabela', tb);
    const cab = [...(ls[0]?.cells || [])].some(c => c.tagName === 'TH') && [...ls[0].cells].every((c, k) => c.tagName === 'TH' || (!k && !limpa(textoDe(c)))) ? [...ls[0].cells].map(c => limpa(textoDe(c))) : [];
    ls.forEach((r, i) => { const rot = r.cells[0]?.tagName === 'TH' && i ? limpa(textoDe(r.cells[0])) : ''; [...r.cells].forEach((c, k) => { const txt = limpa(textoDe(c)) || L('em branco', 'blank'), pre = c.tagName === 'TD' ? [rot, cab[k]].filter(Boolean).join(', ') : ''; por(pre ? `${pre}: ${txt}` : c.tagName === 'TH' && cab.length ? `${txt}, ${L(i ? 'cabeçalho de linha' : 'cabeçalho de coluna', i ? 'row header' : 'column header')}` : txt, 'celula', c); }); });
  }
  andar(doc.body); soltar();
  return itens;
}
// uma região viva só fala quando já estava na página e o texto dela muda
export const viva = el => { for (let n = el; n && n.nodeType === 1; n = n.parentElement) { const r = n.getAttribute('role'), a = n.getAttribute('aria-live'); if (a === 'off') return null; if (r === 'alert' || a === 'assertive') return 'alerta'; if (r === 'status' || r === 'log' || a === 'polite' || n.tagName === 'OUTPUT') return 'aviso'; } return null; };

// o que se ouve depois de uma ação: aviso de região viva, foco em outro lugar, mudança de estado ou silêncio
export function ouvir(registro, foco) {
  const falas = [];
  for (const r of registro) {
    if (r.escreveu && !r.nasceu && viva(r.escreveu) && !escondido(r.escreveu)) falas.push({ texto: limpa(textoDe(r.escreveu)), como: viva(r.escreveu) });
    if (r.mostrou && viva(r.mostrou) === 'alerta' && !escondido(r.mostrou)) falas.push({ texto: limpa(textoDe(r.mostrou)), como: 'alerta' });
    if (r.janela) falas.push({ texto: [nomeDe(r.janela) || L('(sem nome)', '(no name)'), nomePapel('dialog')].join(', '), como: 'janela' });
    if (r.foco && r.foco !== r.janela && r.foco.isConnected) falas.push({ texto: anuncioDe(r.foco), como: 'foco' });
    if (r.estado && r.estado === foco) falas.push({ texto: [nomeDe(r.estado), ...estadosDe(r.estado, papelDe(r.estado))].join(', '), como: 'estado' });
    if (r.fez === 'details') falas.push({ texto: estadosDe(r.el, 'button').join(', '), como: 'estado' });
  }
  return falas.filter(f => f.texto);
}
