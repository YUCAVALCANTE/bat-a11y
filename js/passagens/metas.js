// Bat.a11y: as provas das quatro passagens. Cada meta é conferida na página montada, com as mesmas regras para quem
// escreve o código e para quem escolhe as mudanças prontas. p = visual, teclado, leitura ou ampliada.
import { L, tx } from '../jogo/i18n.js';
import { grande, contrasteDe, ler, razao, fundoDe, sobre, duas } from './cor.js';
import { percorrer, papelDe, nomeDe, descricaoDe, escondido, ouvir, textoDe, anuncioDe, viva } from './leitura.js';

const re = x => new RegExp(tx(x), 'i');
const todos = doc => [...doc.body.querySelectorAll('*')];
// acha um elemento pelo que ele é para quem navega: papel e nome. Um alvo também pode ser um seletor.
export function achar(doc, a) { return acharTodos(doc, a)[0] || null; }
export function acharTodos(doc, a) {
  if (typeof a === 'string') { try { return [...doc.querySelectorAll(a)]; } catch { return []; } }
  const papeis = a.papel ? [].concat(a.papel) : null, r = a.nome && re(a.nome);
  return (a.em ? [...doc.querySelectorAll(a.em)] : todos(doc)).filter(e => !escondido(e) && (!papeis || papeis.includes(papelDe(e))) && (!r || r.test(nomeDe(e))) && (!a.rotulo || rotuladoNaTela(e)));
}
const win = el => el.ownerDocument.defaultView;
// o que a pessoa enxerga: tem tamanho, está dentro da página, não é transparente nem foi recortado
export function naTela(el) {
  for (let n = el, op = 1; n && n.nodeType === 1; n = n.parentElement) {
    const cs = win(el).getComputedStyle(n), b = n.getBoundingClientRect(); op *= +cs.opacity;
    if (cs.display === 'none' || (n === el && cs.visibility !== 'visible') || op < .1 || /inset\((50|100)%|circle\(0/.test(cs.clipPath)) return false;
    if ((n === el || /hidden|clip/.test(cs.overflowX + cs.overflowY)) && cs.display !== 'inline' && cs.display !== 'contents' && (b.width <= 2 || b.height <= 2)) return false;
    if (n.parentElement?.tagName === 'DETAILS' && !n.parentElement.open && n.tagName !== 'SUMMARY') return false;
  }
  const r = el.getBoundingClientRect(), y = win(el).scrollY, x = win(el).scrollX; return r.right + x > 1 && r.bottom + y > 1;
}
const comTexto = el => [el, ...el.querySelectorAll('*')].filter(e => (/^(button|submit|reset)$/.test(e.type) && e.tagName === 'INPUT' && e.value) || [...e.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim()));
const pintado = e => naTela(e) && !/, 0\)$|^transparent/.test(win(e).getComputedStyle(e).color);
export function textoVisto(el) { // na ordem da página
  const out = [], w = el.ownerDocument.createTreeWalker(el, 5), por = n => { if (n.nodeType === 3) { if (n.nodeValue.trim() && pintado(n.parentElement)) out.push(n.nodeValue); } else if (n.tagName === 'INPUT' && /^(button|submit|reset)$/.test(n.type) && naTela(n)) out.push(n.value); };
  por(el); while (w.nextNode()) por(w.currentNode); return out.join(' ').replace(/\s+/g, ' ').trim();
}
function rotuladoNaTela(e) { const ids = (e.getAttribute('aria-labelledby') || '').split(/\s+/).filter(Boolean).map(i => e.ownerDocument.getElementById(i)); return [...(e.labels || []), ...ids].some(l => l && textoVisto(l)); }
const mostra = el => `<${el.tagName.toLowerCase()}>`;
const nomeCurto = a => (typeof a === 'string' ? a : tx(a.rot) || tx(a.nome) || [].concat(a.papel).join('/'));

function estiloFoco(pg, el) { const cs = pg.win.getComputedStyle(el), g = k => cs[k]; return { o: g('outlineStyle') !== 'none' && parseFloat(g('outlineWidth')) > 0 ? [g('outlineColor'), parseFloat(g('outlineWidth'))] : null, b: g('borderTopColor') + g('borderTopWidth') + g('borderBottomWidth') + g('borderBottomColor'), f: g('backgroundColor'), s: g('boxShadow'), t: g('textDecorationLine') + g('color') }; }
export function focoVisivel(pg, el) {
  const antes = pg.foco; pg.focar(null); const a = estiloFoco(pg, el); pg.focar(el); const d = estiloFoco(pg, el); pg.focar(null); if (antes) pg.focar(antes);
  const atras = el.parentElement ? fundoDe(el.parentElement) : null, bom = c => { const k = ler(c); return k && (!atras || razao(sobre(k, atras), atras) >= 3); };
  if (d.o && d.o[1] >= 2 && bom(d.o[0])) return true;
  if (d.s !== a.s && d.s !== 'none') { const c = d.s.match(/(rgba?\([^)]*\)|color\([^)]*\))/g) || [], px = Math.max(0, ...(d.s.replace(/(rgba?|color)\([^)]*\)/g, '').match(/-?[\d.]+(?=px)/g) || []).map(Number)); if (px >= 2 && c.some(bom)) return true; }
  if (d.b !== a.b && parseFloat(pg.win.getComputedStyle(el).borderBottomWidth) >= 2) return true;
  if (d.f !== a.f) { const x = ler(d.f), y = ler(a.f); const base = atras || [255, 255, 255, 1]; if (x && y && razao(sobre(x, base), sobre(y, base)) >= 3) return true; }
  return false;
}
export const niveis = doc => percorrer(doc).filter(i => i.tipo === 'titulo').map(i => i.nivel);

// roda uma sequência: ['tab', 2], ['ate', alvo], ['Enter'], [' '], ['Escape'], ['clicar', alvo], ['escrever', alvo, texto]
export function fazer(pg, passos) {
  for (const [q, a, b] of passos) {
    if (q === 'tab') for (let i = 0; i < (a || 1); i++) pg.tab(1);
    else if (q === 'ate') { const alvo = achar(pg.doc, a); pg.focar(null); let ok = false; for (let i = 0, n = pg.focaveis().length; alvo && i < n; i++) if (pg.tab(1) === alvo) { ok = true; break; } if (!ok) return L(`O Tab não chega em “${nomeCurto(a)}”.`, `Tab never reaches “${nomeCurto(a)}”.`); }
    else if (q === 'clicar') { const alvo = achar(pg.doc, a); if (!alvo) return L(`Não achei “${nomeCurto(a)}” na página.`, `“${nomeCurto(a)}” isn't on the page.`); pg.clicar(alvo); }
    else if (q === 'escrever') { const alvo = achar(pg.doc, a); if (alvo) alvo.value = tx(b); }
    else if (q === 'marco') pg.log.length = 0;
    else pg.tecla(q);
  }
  return null;
}
const anda = e => { const cs = win(e).getComputedStyle(e); return cs.animationName !== 'none' && parseFloat(cs.animationDuration) > 0.01 && cs.animationPlayState !== 'paused'; };
const COND = {
  fez: (c, pg) => pg.log.some(r => r.fez === c.fez) || L('Nada aconteceu.', 'Nothing happened.'),
  fezEmOrdem: (c, pg) => pg.log.map(r => r.fez).filter(f => c.fezEmOrdem.includes(f)).join() === c.fezEmOrdem.join() || L('Um botão faz o que o outro promete.', 'One button does what the other promises.'),
  naoFez: (c, pg) => !pg.log.some(r => r.fez === c.naoFez) || L('Aconteceu o que não devia.', 'Something happened that shouldn\'t.'),
  foco: (c, pg) => { return (pg.foco && acharTodos(pg.doc, c.foco).includes(pg.foco)) || (pg.foco ? L(`O foco foi parar em: ${anuncioDe(pg.foco)}.`, `Focus ended up on: ${anuncioDe(pg.foco)}.`) : L('O foco se perdeu: voltou para o começo da página.', 'Focus was lost: it went back to the top of the page.')); },
  focoDentro: (c, pg) => !!pg.foco?.closest(c.focoDentro) || L('O foco ficou do lado de fora.', 'Focus stayed outside.'),
  ouve: (c, pg) => { const f = ouvir(pg.log, pg.foco).map(x => x.texto).join(' | '); return re(c.ouve).test(f) || (f ? L(`O que se ouve é: “${f}”.`, `What you hear is: “${f}”.`) : L('Quem escuta a página não ouve nada depois da ação.', 'Someone listening to the page hears nothing after the action.')); },
  ve: (c, pg) => { const e = achar(pg.doc, c.ve); return (!!e && naTela(e)) || L('O que devia aparecer não apareceu.', 'What should show up did not.'); },
  naoVe: (c, pg) => { const e = achar(pg.doc, c.naoVe); return !(e && pg.visivel(e)) || L('O que devia sumir continua na tela.', 'What should go away is still on screen.'); },
  naoTab: (c, pg) => { const e = achar(pg.doc, c.naoTab); return !(e && pg.focaveis().includes(e)) || L('O Tab entra em algo que não está à vista.', 'Tab goes into something that isn\'t in view.'); },
  diz: (c, pg) => { const e = achar(pg.doc, c.diz[0]), t = e ? textoVisto(e) : ''; return re(c.diz[1]).test(t) || (t ? L(`A mensagem é “${t}”. Ela ainda não conta o que escrever.`, `The message is “${t}”. It still doesn't say what to type.`) : L('O que devia aparecer não apareceu.', 'What should show up did not.')); },
  marcado: (c, pg) => { const e = achar(pg.doc, c.marcado); return (e && (e.tagName === 'SELECT' || (e.tagName === 'INPUT' ? e.checked : e.getAttribute('aria-checked') === 'true' && pg.log.some(x => x.estado === e)))) || L('O Espaço não marcou a opção.', 'Space didn\'t select the option.'); },
  quieto: (c, pg) => { const e = achar(pg.doc, c.quieto); return !(e && anda(e)) || L('Depois do botão, ela continua se mexendo.', 'After the button, it keeps moving.'); },
  estado: (c, pg) => { const e = achar(pg.doc, c.estado[0]); return (e && e.getAttribute(c.estado[1]) === c.estado[2]) || L(`O estado ${c.estado[1]} não mudou para ${c.estado[2]}.`, `The ${c.estado[1]} state did not change to ${c.estado[2]}.`); },
};
// o que saiu da tela de 320 px ou foi cortado dentro de uma caixa
export function problemasNoZoom(pg) {
  const d = pg.doc, w = pg.win.innerWidth, out = [], rola = e => { for (let n = e.parentElement; n && n !== d.documentElement; n = n.parentElement) if (/auto|scroll/.test(pg.win.getComputedStyle(n).overflowX) && n.querySelector('table, pre, svg, [data-mapa]')) return true; return false; };
  for (const e of todos(d)) {
    if (!pg.visivel(e)) continue; const r = e.getBoundingClientRect(), cs = pg.win.getComputedStyle(e); if (!r.width && !r.height) continue;
    if (r.right > w + 1 && !rola(e) && r.width > 1) { if (!out.some(o => o.el.contains(e))) out.push({ el: e, tipo: 'fora' }); } else if (/hidden|clip/.test(cs.overflowY + cs.overflowX) && e.textContent.trim() && r.width > 2 && (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2)) out.push({ el: e, tipo: 'cortado' });
  }
  const fixos = todos(d).filter(e => pg.win.getComputedStyle(e).position === 'fixed' || pg.win.getComputedStyle(e).position === 'sticky').reduce((s, e) => s + e.getBoundingClientRect().height, 0);
  if (fixos > 256 * 0.5) out.push({ el: todos(d).find(e => /fixed|sticky/.test(pg.win.getComputedStyle(e).position)), tipo: 'cobre' }); // 400% numa tela de 1280 × 1024 deixa 320 × 256
  return out;
}
// como a página fica para quem pediu menos movimento: as condições viram sempre verdadeiras ou sempre falsas
const menosMovimento = x => String(x).replace(/\(\s*prefers-reduced-motion\s*:\s*no-preference\s*\)/gi, '(max-width: 0px)').replace(/\(\s*prefers-reduced-motion\s*(:\s*reduce\s*)?\)/gi, '(min-width: 0px)');
const PONTOS = new Set(['main', 'navigation', 'banner', 'contentinfo', 'region', 'heading', 'group', 'radiogroup']);
const alturaDaBarra = pg => Math.max(0, ...todos(pg.doc).filter(e => { const cs = pg.win.getComputedStyle(e); return /fixed|sticky/.test(cs.position) && cs.bottom !== 'auto' && (cs.position === 'sticky' || parseFloat(cs.bottom) < 20) && naTela(e); }).map(e => e.getBoundingClientRect().height));
const reserva = (v, pg) => (/%$/.test(v) ? parseFloat(v) / 100 * pg.win.innerHeight : parseFloat(v) || 0);

const TIPOS = {
  existe: (m, { largo }) => { const n = acharTodos(largo.doc, m.existe).filter(e => !PONTOS.has(papelDe(e)) || e.textContent.trim() || e.querySelector('img, input')).length; return (m.n ? n >= m.n : n > 0) || L(`Ainda não há “${nomeCurto(m.existe)}” para quem navega pela estrutura.`, `There's still no “${nomeCurto(m.existe)}” for people who navigate by structure.`); },
  nao: (m, { largo }) => { const e = acharTodos(largo.doc, m.nao); return !e.length || L(`${mostra(e[0])} continua ali.`, `${mostra(e[0])} is still there.`); },
  nomes: (m, { largo }) => { const ruim = acharTodos(largo.doc, m.nomes).find(e => !nomeDe(e) || (m.vago && re(m.vago).test(nomeDe(e)))); return !ruim || (nomeDe(ruim) ? L(`“${nomeDe(ruim)}” não diz para que serve.`, `“${nomeDe(ruim)}” doesn't say what it's for.`) : L(`${mostra(ruim)} está sem nome.`, `${mostra(ruim)} has no name.`)); },
  foco: (m, { largo }) => { const e = achar(largo.doc, m.foco); return (e && largo.focaveis().includes(e)) || L(`O Tab passa direto por “${nomeCurto(m.foco)}”.`, `Tab walks right past “${nomeCurto(m.foco)}”.`); },
  ordem: (m, { largo }) => { const f = largo.focaveis().map(nomeDe), pos = m.ordem.map(x => f.findIndex(n => re(x).test(n))); return (pos.every(p => p >= 0) && pos.every((p, i) => !i || p > pos[i - 1])) || L(`A ordem do Tab é: ${f.map(x => x || '(sem nome)').join(' → ')}.`, `Tab order is: ${f.map(x => x || '(no name)').join(' → ')}.`); },
  semTabindexPositivo: (m, { largo }) => !largo.doc.querySelector('[tabindex]:not([tabindex^="-"]):not([tabindex="0"])') || L('Há um tabindex maior que zero, que fura a fila do Tab.', 'There\'s a tabindex above zero, which jumps the Tab queue.'),
  focoVisivel: (m, { largo }) => { const ruim = (m.focoVisivel === true ? largo.focaveis() : acharTodos(largo.doc, m.focoVisivel)).find(e => !focoVisivel(largo, e)); return !ruim || L(`Quando o foco chega em “${nomeDe(ruim) || mostra(ruim)}”, não dá para ver.`, `When focus lands on “${nomeDe(ruim) || mostra(ruim)}”, you can't see it.`); },
  tarefa: (m, { largo, monta }) => { monta(); const e = fazer(largo, m.tarefa); if (e) return e; for (const c of [].concat(m.entao)) { const r = COND[Object.keys(c)[0]](c, largo); if (r !== true) return r || false; } return true; },
  contraste: (m, { largo }) => {
    const es = acharTodos(largo.doc, m.contraste).flatMap(comTexto); if (!es.length) return L('O texto sumiu da página.', 'The text is gone from the page.');
    if (es.some(e => !naTela(e) && !e.closest('[hidden]'))) return L('O texto não está à vista na tela.', 'The text isn\'t in view on the screen.');
    const v = es.map(contrasteDe), k = v.findIndex((x, i) => x == null || x < (m.grande && grande(es[i]) ? 3 : m.min || 4.5));
    return k < 0 || (v[k] == null ? L('O texto está em cima de uma imagem: não dá para garantir o contraste.', 'The text sits on an image: contrast can\'t be guaranteed.') : L(`${duas(v[k]).replace('.', ',')} para 1. O mínimo aqui é ${String(m.min || 4.5).replace('.', ',')}.`, `${duas(v[k])} to 1. The minimum here is ${m.min || 4.5}.`));
  },
  contrasteBorda: (m, { largo }) => { const e = achar(largo.doc, m.contrasteBorda); if (!e) return false; const cs = largo.win.getComputedStyle(e), b = parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none' ? razao(sobre(ler(cs.borderTopColor), fundoDe(e.parentElement)), fundoDe(e.parentElement)) : 0, f = razao(fundoDe(e) || [255, 255, 255], fundoDe(e.parentElement)); return Math.max(b, f) >= 3 || L(`O contorno tem ${duas(Math.max(b, f)).replace('.', ',')} para 1. Precisa de 3.`, `The outline is ${duas(Math.max(b, f))} to 1. It needs 3.`); },
  titulos: (m, { largo }) => { const n = niveis(largo.doc); if (acharTodos(largo.doc, { papel: 'heading' }).some(e => !nomeDe(e))) return L('Há um título vazio: ele é lido, e não diz nada.', 'There\'s an empty heading: it\'s read out and says nothing.'); if (Array.isArray(m.titulos)) return n.join() === m.titulos.join() || L(`Os níveis agora são: ${n.join(', ') || 'nenhum título'}.`, `Levels are now: ${n.join(', ') || 'no headings'}.`); return (n.length && n[0] === 1 && n.filter(x => x === 1).length === 1 && n.every((x, i) => !i || x <= n[i - 1] + 1)) || L(`Os níveis agora são: ${n.join(', ') || 'nenhum título'}.`, `Levels are now: ${n.join(', ') || 'no headings'}.`); },
  idioma: (m, { largo }) => (largo.inteira && re(`^${tx(m.idioma)}(-[a-z0-9]{2,8})*$`).test(largo.doc.documentElement.lang)) || L('O idioma da página não está declarado, ou é outro.', 'The page language isn\'t declared, or it\'s a different one.'),
  tituloDaAba: (m, { largo }) => re(m.tituloDaAba).test(largo.titulo) || L(`O título da aba é “${largo.titulo || 'vazio'}”.`, `The tab title is “${largo.titulo || 'empty'}”.`),
  descricao: (m, { largo }) => { const e = achar(largo.doc, m.descricao[0]); return (e && re(m.descricao[1]).test(descricaoDe(e))) || L('Ao chegar no campo, a mensagem não é lida.', 'On reaching the field, the message isn\'t read.'); },
  atributo: (m, { largo }) => { const [a, n, v] = m.atributo, e = achar(largo.doc, a), ns = [].concat(n); return (e && ns.some(x => (v === undefined ? e.hasAttribute(x) : e.hasAttribute(x) && re(v).test(e.getAttribute(x))))) || L(`Falta ${ns[0]} no lugar certo.`, `${ns[0]} is missing where it belongs.`); },
  preenche: (m, { largo }) => { const ruim = m.preenche.find(([a, v]) => !(achar(largo.doc, a)?.getAttribute('autocomplete') || '').toLowerCase().split(/\s+/).includes(v)); return !ruim || L(`Falta autocomplete="${ruim[1]}" no campo certo.`, `autocomplete="${ruim[1]}" is missing on the right field.`); },
  colar: (m, { largo }) => !largo.doc.querySelector('[data-onpaste]') || L('Um onpaste ainda impede de colar.', 'An onpaste still blocks pasting.'),
  espera: (m, { largo }) => { const e = achar(largo.doc, m.espera), v = e && viva(e); return v === 'aviso' || (v ? L('Ele interrompe o que a pessoa está ouvindo.', 'It interrupts what the person is hearing.') : L('Esse texto muda em silêncio: a região não é viva.', 'That text changes in silence: the region isn\'t live.')); },
  anunciado: (m, { largo }) => { const e = achar(largo.doc, m.anunciado); return !!(e && viva(e)) || L('Esse texto deixou de ser anunciado.', 'That text is no longer announced.'); },
  decorativa: (m, { largo }) => { const ruim = acharTodos(largo.doc, m.decorativa).filter(e => !escondido(e) && !/none|presentation/.test(e.getAttribute('role') || '')).find(e => nomeDe(e) || !e.hasAttribute('alt')); return !ruim || L(`O enfeite ainda é lido: “${nomeDe(ruim) || 'nome do arquivo'}”.`, `The ornament is still read: “${nomeDe(ruim) || 'file name'}”.`); },
  texto: (m, { largo }) => { const [a, r] = [].concat(m.texto).length > 1 ? m.texto : ['body', m.texto]; return acharTodos(largo.doc, a).some(e => re(r).test(textoVisto(e))) || L('Um texto de que a pessoa precisa não está à vista.', 'A text people need isn\'t in view.'); },
  // visto: a informação tem de estar na leitura e também na tela
  le: (m, { largo }) => { const t = percorrer(largo.doc).map(i => i.texto).join(' ¦ '); return re(m.le).test(t) ? !m.visto || re(m.le).test(textoVisto(largo.doc.body)) || L('Quem ouve recebe a informação, e quem olha a tela não.', 'Listeners get the information, and people looking at the screen don\'t.') : L('Na leitura, essa informação não aparece.', 'The reading passage doesn\'t carry that information.'); },
  naoLe: (m, { largo }) => { const t = percorrer(largo.doc).map(i => i.texto).join(' ¦ '); return re(m.naoLe).test(t) ? L('A leitura ainda repete ou traz o que só atrapalha.', 'The reading still repeats or carries noise.') : !m.visto || !re(m.naoLe).test(textoVisto(largo.doc.body)) || L('Saiu da leitura, mas continua na tela.', 'It\'s gone from the reading, but still on screen.'); },
  focoNaTela: (m, { largo }) => { const e = achar(largo.doc, m.focoNaTela); if (!e) return false; largo.focar(e); const b = e.getBoundingClientRect(), x = largo.doc.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2), ok = naTela(e) && b.left >= -1 && b.right <= largo.win.innerWidth + 1 && !!x && (e === x || e.contains(x)); largo.focar(null); return ok || L('O foco chega nele, e ele continua fora da tela.', 'Focus reaches it, and it stays off screen.'); },
  ordemNaTela: (m, { largo }) => { const fundo = x => { const es = todos(largo.doc).filter(e => re(x).test(e.textContent)); return es.find(e => !es.some(o => o !== e && e.contains(o))); }, rs = m.ordemNaTela.map(x => fundo(x)?.getBoundingClientRect()); return rs.every((q, i) => q && (!i || q.top >= rs[i - 1].bottom - 1 || (q.left >= rs[i - 1].right - 1 && q.bottom > rs[i - 1].top))) || L('Na tela, a ordem ainda é outra.', 'On screen, the order is still different.'); },
  destacado: (m, { largo }) => { const ruim = acharTodos(largo.doc, m.destacado).find(e => { const cs = win(e).getComputedStyle(e), pai = win(e).getComputedStyle(e.parentElement); return !(/underline/.test(cs.textDecorationLine) || (parseFloat(cs.borderBottomWidth) >= 1 && cs.borderBottomStyle !== 'none') || +cs.fontWeight >= +pai.fontWeight + 300); }); return !ruim || L('Sem a cor, ele fica igual ao texto em volta.', 'Without colour, it looks like the text around it.'); },
  naoPresa: (m, { estreito }) => !acharTodos(estreito.doc, m.naoPresa).some(e => /fixed|sticky/.test(win(e).getComputedStyle(e).position)) || L('Numa janela de 320 × 256, ela continua presa.', 'In a 320 × 256 window, it stays pinned.'),
  letra: (m, { largo, estreito }) => { const t = [largo, estreito].flatMap(q => acharTodos(q.doc, m.letra).flatMap(comTexto)).map(e => parseFloat(win(e).getComputedStyle(e).fontSize)), x = Math.min(...t); return x >= (m.min || 12) || L(`Há letra de ${Math.round(x)} px.`, `Some text is ${Math.round(x)} px.`); },
  focoLivre: (m, { largo }) => { const h = alturaDaBarra(largo); if (!h) return true; const raiz = reserva(largo.win.getComputedStyle(largo.doc.documentElement).scrollPaddingBottom, largo), fora = largo.focaveis().filter(e => { for (let n = e; n && n.nodeType === 1; n = n.parentElement) if (/fixed|sticky/.test(win(n).getComputedStyle(n).position)) return false; return true; }), cada = fora.length ? Math.min(...fora.map(e => reserva(win(e).getComputedStyle(e).scrollMarginBottom, largo))) : 0, q = Math.round(Math.max(raiz, cada)); return q >= h - 1 || L(`A barra tem ${Math.round(h)} px de altura, e a página reserva ${q}.`, `The bar is ${Math.round(h)} px tall, and the page reserves ${q}.`); },
  refluxo: (m, { estreito }) => { const p = problemasNoZoom(estreito); return !p.length || (p[0].tipo === 'fora' ? L(`${mostra(p[0].el)} não cabe em 320 px: a pessoa rola para o lado a cada linha.`, `${mostra(p[0].el)} doesn't fit in 320 px: people scroll sideways on every line.`) : p[0].tipo === 'cobre' ? L('O que fica preso na tela cobre mais da metade dela.', 'What is pinned to the screen covers more than half of it.') : L(`O texto de ${mostra(p[0].el)} é cortado.`, `The text in ${mostra(p[0].el)} gets cut.`)); },
  alvo: (m, { largo }) => { const r = acharTodos(largo.doc, m.alvo).map(e => e.getBoundingClientRect()).find(q => q.width < (m.min || 24) || q.height < (m.min || 24)); return !r || L(`Há um alvo de ${Math.round(r.width)} × ${Math.round(r.height)} px.`, `One target is ${Math.round(r.width)} × ${Math.round(r.height)} px.`); },
  parado: (m, { monta, largo }) => { monta(menosMovimento); const e = acharTodos(largo.doc, m.parado).find(anda); monta(); return !e || L('Quem pediu menos movimento no aparelho ainda vê a animação.', 'People who asked their device for less motion still get the animation.'); },
  entrelinha: (m, { largo }) => { const e = achar(largo.doc, m.entrelinha), cs = e && largo.win.getComputedStyle(e); return (cs && parseFloat(cs.lineHeight) / parseFloat(cs.fontSize) >= (m.min || 1.5) - 0.01) || L('As linhas ainda estão coladas.', 'The lines are still packed together.'); },
  coluna: (m, { largo }) => { const e = achar(largo.doc, m.coluna), cs = e && largo.win.getComputedStyle(e); return (cs && e.getBoundingClientRect().width / parseFloat(cs.fontSize) <= (m.max || 42)) || L('A linha ainda é comprida demais.', 'The line is still too long.'); },
  alinhado: (m, { largo }) => { const e = achar(largo.doc, m.alinhado), a = e && largo.win.getComputedStyle(e).textAlign; return ['start', 'left', '-webkit-auto'].includes(a) || L('O texto continua justificado: os espaços mudam de tamanho a cada linha.', 'The text is still justified: gaps change size on every line.'); },
};
// vale em toda página, mesmo sem estar na lista do exercício: consertos que criam outra barreira
const limpo = s => s.toLowerCase().normalize('NFD').replace(/[^\p{L}\p{N}]+/gu, '');
const SEMPRE = [
  { tipo: 'semTabindexPositivo', m: { p: 'teclado', t: { pt: 'Ninguém fura a fila do Tab', en: 'Nothing jumps the Tab queue' } }, ver: q => TIPOS.semTabindexPositivo({}, q) },
  { m: { p: 'leitura', t: { pt: 'O nome lido contém o texto que se vê', en: 'The name that is read contains the visible text' } }, ver: ({ largo }) => { const e = acharTodos(largo.doc, { papel: ['button', 'link'] }).find(x => { const v = limpo(textoVisto(x)); return v.length > 1 && !limpo(nomeDe(x)).includes(v); }); return !e || L(`Na tela está escrito “${textoVisto(e)}”, e o que se ouve é “${nomeDe(e)}”.`, `The screen says “${textoVisto(e)}”, and what you hear is “${nomeDe(e)}”.`); } },
];
export const tipoDe = m => Object.keys(m).find(k => TIPOS[k]);

// roda todas as metas; quadros = { largo, estreito } já abertos. O que SEMPRE reprovar entra no fim da lista.
const MEDIDA = '*,*::before,*::after{transition:none!important;forced-color-adjust:none!important}'; // mede o estado final, com as cores da página
export function conferirMetas(metas, { html, css, acoes, lang }, quadros) {
  const abrir = (q, muda = x => x) => { q.montar({ html: muda(html), css: muda(css), acoes, lang }); const s = q.doc.createElement('style'); s.textContent = MEDIDA; q.doc.head.append(s); };
  const monta = muda => abrir(quadros.largo, muda); monta(); abrir(quadros.estreito);
  const rs = metas.map(m => {
    let r; try { r = TIPOS[tipoDe(m)](m, { ...quadros, monta }); } catch (e) { console.error(e); r = false; }
    if (m.tarefa) monta();
    return { m, ok: r === true, porque: typeof r === 'string' ? r : '' };
  });
  for (const x of SEMPRE) { if (metas.some(m => m[x.tipo])) continue; const r = x.ver(quadros); if (r !== true) rs.push({ m: { ...x.m, cuida: true }, ok: false, porque: r || '', extra: true }); }
  return rs;
}
