// Bat.a11y: as provas das quatro passagens. Cada meta é conferida na página montada, com as mesmas regras para quem
// escreve o código e para quem escolhe as mudanças prontas. p = visual, teclado, leitura ou ampliada.
import { L, tx } from '../jogo/i18n.js';
import { grande, contrasteDe, ler, razao, fundoDe, sobre, duas } from './cor.js';
import { percorrer, papelDe, nomeDe, descricaoDe, escondido, ouvir, textoDe, anuncioDe } from './leitura.js';

const re = x => new RegExp(tx(x), 'i');
const todos = doc => [...doc.body.querySelectorAll('*')];
// acha um elemento pelo que ele é para quem navega: papel e nome. Um alvo também pode ser um seletor.
export function achar(doc, a) { return acharTodos(doc, a)[0] || null; }
export function acharTodos(doc, a) {
  if (typeof a === 'string') { try { return [...doc.querySelectorAll(a)]; } catch { return []; } }
  const papeis = a.papel ? [].concat(a.papel) : null, r = a.nome && re(a.nome);
  return (a.em ? [...doc.querySelectorAll(a.em)] : todos(doc)).filter(e => !escondido(e) && (!papeis || papeis.includes(papelDe(e))) && (!r || r.test(nomeDe(e))));
}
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
const COND = {
  fez: (c, pg) => pg.log.some(r => r.fez === c.fez) || L('Nada aconteceu.', 'Nothing happened.'),
  naoFez: (c, pg) => !pg.log.some(r => r.fez === c.naoFez) || L('Aconteceu o que não devia.', 'Something happened that shouldn\'t.'),
  foco: (c, pg) => { const e = achar(pg.doc, c.foco); return (e && e === pg.foco) || (pg.foco ? L(`O foco foi parar em: ${anuncioDe(pg.foco)}.`, `Focus ended up on: ${anuncioDe(pg.foco)}.`) : L('O foco se perdeu: voltou para o começo da página.', 'Focus was lost: it went back to the top of the page.')); },
  focoDentro: (c, pg) => !!pg.foco?.closest(c.focoDentro) || L('O foco ficou do lado de fora.', 'Focus stayed outside.'),
  ouve: (c, pg) => { const f = ouvir(pg.log, pg.foco).map(x => x.texto).join(' | '); return re(c.ouve).test(f) || (f ? L(`O que se ouve é: “${f}”.`, `What you hear is: “${f}”.`) : L('Quem escuta a página não ouve nada depois da ação.', 'Someone listening to the page hears nothing after the action.')); },
  ve: (c, pg) => { const e = achar(pg.doc, c.ve); return (!!e && pg.visivel(e)) || L('O que devia aparecer não apareceu.', 'What should show up did not.'); },
  naoVe: (c, pg) => { const e = achar(pg.doc, c.naoVe); return !(e && pg.visivel(e)) || L('O que devia sumir continua na tela.', 'What should go away is still on screen.'); },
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
const regras = (folhas, media, f) => { for (const s of folhas) for (const r of s.cssRules || []) { if (r.media && r.cssRules) { if (media.test(r.conditionText || r.media.mediaText)) for (const x of r.cssRules) f(x); } } };

const TIPOS = {
  existe: (m, { largo }) => { const n = acharTodos(largo.doc, m.existe).length; return (m.n ? n >= m.n : n > 0) || L(`Ainda não há “${nomeCurto(m.existe)}” para quem navega pela estrutura.`, `There's still no “${nomeCurto(m.existe)}” for people who navigate by structure.`); },
  nao: (m, { largo }) => { const e = acharTodos(largo.doc, m.nao); return !e.length || L(`${mostra(e[0])} continua ali.`, `${mostra(e[0])} is still there.`); },
  nomes: (m, { largo }) => { const ruim = acharTodos(largo.doc, m.nomes).find(e => !nomeDe(e) || (m.vago && re(m.vago).test(nomeDe(e)))); return !ruim || (nomeDe(ruim) ? L(`“${nomeDe(ruim)}” não diz para que serve.`, `“${nomeDe(ruim)}” doesn't say what it's for.`) : L(`${mostra(ruim)} está sem nome.`, `${mostra(ruim)} has no name.`)); },
  foco: (m, { largo }) => { const e = achar(largo.doc, m.foco); return (e && largo.focaveis().includes(e)) || L(`O Tab passa direto por “${nomeCurto(m.foco)}”.`, `Tab walks right past “${nomeCurto(m.foco)}”.`); },
  ordem: (m, { largo }) => { const f = largo.focaveis().map(nomeDe), pos = m.ordem.map(x => f.findIndex(n => re(x).test(n))); return (pos.every(p => p >= 0) && pos.every((p, i) => !i || p > pos[i - 1])) || L(`A ordem do Tab é: ${f.map(x => x || '(sem nome)').join(' → ')}.`, `Tab order is: ${f.map(x => x || '(no name)').join(' → ')}.`); },
  semTabindexPositivo: (m, { largo }) => !largo.doc.querySelector('[tabindex]:not([tabindex^="-"]):not([tabindex="0"])') || L('Há um tabindex maior que zero, que fura a fila do Tab.', 'There\'s a tabindex above zero, which jumps the Tab queue.'),
  focoVisivel: (m, { largo }) => { const ruim = (m.focoVisivel === true ? largo.focaveis() : acharTodos(largo.doc, m.focoVisivel)).find(e => !focoVisivel(largo, e)); return !ruim || L(`Quando o foco chega em “${nomeDe(ruim) || mostra(ruim)}”, não dá para ver.`, `When focus lands on “${nomeDe(ruim) || mostra(ruim)}”, you can't see it.`); },
  tarefa: (m, { largo, monta }) => { monta(); const e = fazer(largo, m.tarefa); if (e) return e; for (const c of [].concat(m.entao)) { const r = COND[Object.keys(c)[0]](c, largo); if (r !== true) return r || false; } return true; },
  contraste: (m, { largo }) => { const es = acharTodos(largo.doc, m.contraste).filter(e => e.textContent.trim()); if (!es.length) return L('O texto sumiu da página.', 'The text is gone from the page.'); const v = es.map(contrasteDe); const k = v.findIndex((x, i) => x == null || x < (m.grande && grande(es[i]) ? 3 : m.min || 4.5)); return k < 0 || (v[k] == null ? L('O texto está em cima de uma imagem: não dá para garantir o contraste.', 'The text sits on an image: contrast can\'t be guaranteed.') : L(`${duas(v[k]).replace('.', ',')} para 1. O mínimo aqui é ${String(m.min || 4.5).replace('.', ',')}.`, `${duas(v[k])} to 1. The minimum here is ${m.min || 4.5}.`)); },
  contrasteBorda: (m, { largo }) => { const e = achar(largo.doc, m.contrasteBorda); if (!e) return false; const cs = largo.win.getComputedStyle(e), b = parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none' ? razao(sobre(ler(cs.borderTopColor), fundoDe(e.parentElement)), fundoDe(e.parentElement)) : 0, f = razao(fundoDe(e) || [255, 255, 255], fundoDe(e.parentElement)); return Math.max(b, f) >= 3 || L(`O contorno tem ${duas(Math.max(b, f)).replace('.', ',')} para 1. Precisa de 3.`, `The outline is ${duas(Math.max(b, f))} to 1. It needs 3.`); },
  titulos: (m, { largo }) => { const n = niveis(largo.doc); if (Array.isArray(m.titulos)) return n.join() === m.titulos.join() || L(`Os níveis agora são: ${n.join(', ') || 'nenhum título'}.`, `Levels are now: ${n.join(', ') || 'no headings'}.`); return (n.length && n[0] === 1 && n.filter(x => x === 1).length === 1 && n.every((x, i) => !i || x <= n[i - 1] + 1)) || L(`Os níveis agora são: ${n.join(', ') || 'nenhum título'}.`, `Levels are now: ${n.join(', ') || 'no headings'}.`); },
  idioma: (m, { largo }) => (largo.inteira && re(`^${tx(m.idioma)}`).test(largo.doc.documentElement.lang)) || L('O idioma da página não está declarado, ou é outro.', 'The page language isn\'t declared, or it\'s a different one.'),
  tituloDaAba: (m, { largo }) => re(m.tituloDaAba).test(largo.titulo) || L(`O título da aba é “${largo.titulo || 'vazio'}”.`, `The tab title is “${largo.titulo || 'empty'}”.`),
  descricao: (m, { largo }) => { const e = achar(largo.doc, m.descricao[0]); return (e && re(m.descricao[1]).test(descricaoDe(e))) || L('Ao chegar no campo, a mensagem não é lida.', 'On reaching the field, the message isn\'t read.'); },
  atributo: (m, { largo }) => { const [a, n, v] = m.atributo, e = achar(largo.doc, a); return (e && (v === undefined ? e.hasAttribute(n) : re(v).test(e.getAttribute(n) || ''))) || L(`Falta ${n} no lugar certo.`, `${n} is missing where it belongs.`); },
  texto: (m, { largo }) => { const [a, r] = [].concat(m.texto).length > 1 ? m.texto : ['body', m.texto], e = achar(largo.doc, a); return (e && re(r).test(textoDe(e))) || L('Um texto de que a pessoa precisa sumiu da página.', 'A text people need is gone from the page.'); },
  le: (m, { largo }) => { const t = percorrer(largo.doc).map(i => i.texto).join(' ¦ '); return re(m.le).test(t) || L('Na leitura, essa informação não aparece.', 'The reading passage doesn\'t carry that information.'); },
  naoLe: (m, { largo }) => { const t = percorrer(largo.doc).map(i => i.texto).join(' ¦ '); return !re(m.naoLe).test(t) || L('A leitura ainda repete ou traz o que só atrapalha.', 'The reading still repeats or carries noise.'); },
  refluxo: (m, { estreito }) => { const p = problemasNoZoom(estreito); return !p.length || (p[0].tipo === 'fora' ? L(`${mostra(p[0].el)} não cabe em 320 px: a pessoa rola para o lado a cada linha.`, `${mostra(p[0].el)} doesn't fit in 320 px: people scroll sideways on every line.`) : p[0].tipo === 'cobre' ? L('O que fica preso na tela cobre mais da metade dela.', 'What is pinned to the screen covers more than half of it.') : L(`O texto de ${mostra(p[0].el)} é cortado.`, `The text in ${mostra(p[0].el)} gets cut.`)); },
  alvo: (m, { largo }) => { const r = acharTodos(largo.doc, m.alvo).map(e => e.getBoundingClientRect()).find(q => q.width < (m.min || 24) || q.height < (m.min || 24)); return !r || L(`Há um alvo de ${Math.round(r.width)} × ${Math.round(r.height)} px.`, `One target is ${Math.round(r.width)} × ${Math.round(r.height)} px.`); },
  parado: (m, { largo }) => { const es = acharTodos(largo.doc, m.parado); if (!es.length) return false; const anda = es.filter(e => { const cs = largo.win.getComputedStyle(e); return cs.animationName !== 'none' && parseFloat(cs.animationDuration) > 0; }); if (!anda.length) return true; let ok = false; regras(largo.doc.styleSheets, /prefers-reduced-motion:\s*reduce/, r => { if (r.selectorText && anda.every(e => e.matches(r.selectorText) || r.selectorText === '*') && (r.style.animationName === 'none' || /^0s|^0?\.0+\d*m?s/.test(r.style.animationDuration) || r.style.animationPlayState === 'paused')) ok = true; }); return ok || L('Quem pediu menos movimento no aparelho ainda vê a animação.', 'People who asked their device for less motion still get the animation.'); },
  entrelinha: (m, { largo }) => { const e = achar(largo.doc, m.entrelinha), cs = e && largo.win.getComputedStyle(e); return (cs && parseFloat(cs.lineHeight) / parseFloat(cs.fontSize) >= (m.min || 1.5) - 0.01) || L('As linhas ainda estão coladas.', 'The lines are still packed together.'); },
  coluna: (m, { largo }) => { const e = achar(largo.doc, m.coluna), cs = e && largo.win.getComputedStyle(e); return (cs && e.getBoundingClientRect().width / parseFloat(cs.fontSize) <= (m.max || 42)) || L('A linha ainda é comprida demais.', 'The line is still too long.'); },
  alinhado: (m, { largo }) => { const e = achar(largo.doc, m.alinhado), a = e && largo.win.getComputedStyle(e).textAlign; return ['start', 'left', '-webkit-auto'].includes(a) || L('O texto continua justificado: os espaços mudam de tamanho a cada linha.', 'The text is still justified: gaps change size on every line.'); },
  codigo: (m, { html, css }) => re(m.codigo).test(`${html}\n${css}`) || false,
  semCodigo: (m, { html, css }) => !re(m.semCodigo).test(`${html}\n${css}`) || false,
};
export const tipoDe = m => Object.keys(m).find(k => TIPOS[k]);

// roda todas as metas; quadros = { largo, estreito } já abertos
export function conferirMetas(metas, { html, css, acoes, lang }, quadros) {
  const f = { html, css, acoes, lang }, monta = () => quadros.largo.montar(f); monta(); quadros.estreito.montar(f);
  return metas.map(m => {
    let r; try { r = TIPOS[tipoDe(m)](m, { ...quadros, monta, html, css }); } catch (e) { console.error(e); r = false; }
    if (m.tarefa) monta();
    return { m, ok: r === true, porque: typeof r === 'string' ? r : '' };
  });
}
