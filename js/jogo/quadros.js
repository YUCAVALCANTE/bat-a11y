// Bat.a11y: os quadros de leitura (código e saída) e o exercício de caçar, que marca no código as linhas que respondem à pergunta.
import { tx, L } from './i18n.js';
import { h } from './ui.js';
import { trecho, colorir } from './editor.js';

let serie = 0;
const LING = a => (/\.css$/.test(a) ? 'CSS' : 'HTML');
export const quadroSaida = (txt, titulo) => h('div', { class: 'quadro q-saida' }, h('p', { class: 'q-tit' }, titulo ? tx(titulo) : L('Saída', 'Output')), h('pre', { class: 'saida', tabindex: '0', role: 'region', 'aria-label': L('Saída', 'Output') }, tx(txt)));
export const quadroCodigo = c => h('figure', { class: 'quadro q-codigo' }, h('figcaption', {}, h('code', {}, tx(c.arquivo))), trecho(tx(c.codigo), L(`${LING(tx(c.arquivo))}: ${tx(c.arquivo)}`, `${LING(tx(c.arquivo))}: ${tx(c.arquivo)}`), LING(tx(c.arquivo))));

// ---------- caçar no código ----------
export function cacar(ex) {
  const n = ++serie, caixas = {}, arq = tx(ex.arquivo), certo = new Set(ex.alvos);
  const lista = h('div', { class: 'df df-cacar', role: 'group', tabindex: '0', 'aria-label': L(`Linhas de ${arq}: marque`, `Lines of ${arq}: mark`) }, ex.linhas.map((o, i) => {
    const l = tx(o), corpo = h('code', {}, colorir(l || ' ', LING(arq)));
    if (!l.trim()) return h('div', { class: 'df-l' }, h('span', { class: 'df-c' }), corpo);
    const id = `dl${n}-${i}`, c = h('input', { type: 'checkbox', id, onchange: () => lista.querySelectorAll('.certa,.errada').forEach(x => x.classList.remove('certa', 'errada')) }); caixas[i] = c;
    return h('div', { class: 'df-l df-m' }, h('span', { class: 'df-c' }, c), h('label', { for: id }, corpo));
  }));
  return {
    el: h('div', { class: 'cacar' }, h('p', { class: 'instrucao' }, ex.alvos.length === 1 ? L('Marque uma linha.', 'Mark one line.') : L(`Marque ${ex.alvos.length} linhas.`, `Mark ${ex.alvos.length} lines.`)), h('figure', { class: 'quadro q-codigo' }, h('figcaption', {}, h('code', {}, arq)), lista)),
    focar: () => Object.values(caixas)[0],
    conferir() {
      const m = Object.keys(caixas).map(Number).filter(i => caixas[i].checked); if (!m.length) return { vazio: L('Marque pelo menos uma linha.', 'Mark at least one line.') };
      const sobra = m.filter(i => !certo.has(i)), falta = ex.alvos.filter(i => !caixas[i].checked);
      m.forEach(i => caixas[i].closest('.df-l').classList.add(certo.has(i) ? 'certa' : 'errada'));
      if (!sobra.length && !falta.length) return { ok: true, detalhe: 'linhas' };
      return { ok: false, quase: sobra.length + falta.length === 1, porque: sobra.length ? ex.porques?.[sobra[0]] : null, detalhe: `sobra ${sobra.length} falta ${falta.length}`,
        msg: [sobra.length ? L(`${sobra.length === 1 ? 'Uma linha marcada não é' : `${sobra.length} linhas marcadas não são`} o que se procura (com ✕).`, `${sobra.length === 1 ? 'One marked line isn\'t' : `${sobra.length} marked lines aren't`} what you're after (with ✕).`) : '', falta.length ? L(`Falta marcar ${falta.length}.`, `${falta.length} still to mark.`) : ''].join(' ').trim() };
    },
    travar() { Object.values(caixas).forEach(c => { c.disabled = true; }); },
  };
}
