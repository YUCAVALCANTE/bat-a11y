// Bat.a11y: as duas páginas escondidas que fazem as medidas (uma larga, outra de 320 px, que é 400% de 1280).
import { Pagina } from './pagina.js';
let medidor = null;
export function medidores() {
  if (medidor) return medidor;
  const caixa = document.createElement('div'); caixa.className = 'medidores'; caixa.setAttribute('aria-hidden', 'true'); caixa.inert = true;
  const largo = Pagina.criar(960, ''), estreito = Pagina.criar(320, '');
  estreito.q.style.height = '256px'; // 1280 × 1024 a 400%
  caixa.append(largo.q, estreito.q); document.body.append(caixa);
  medidor = Promise.all([largo.pronta, estreito.pronta]).then(() => ({ largo, estreito }));
  return medidor;
}
// nota da ferramenta automática (axe-core), carregada só quando alguém pede
let verificador = null;
export async function passarFerramenta({ html, css, acoes, lang }) {
  if (!verificador) verificador = new Promise((ok, no) => {
    const caixa = document.createElement('div'); caixa.className = 'medidores'; caixa.setAttribute('aria-hidden', 'true'); caixa.inert = true;
    const f = document.createElement('iframe'); f.src = 'verificador.html'; f.style.width = '960px'; f.title = ''; const p = new Pagina(f);
    f.addEventListener('load', () => (f.contentWindow.axe ? ok(p) : no(new Error('axe')))); caixa.append(f); document.body.append(caixa);
  }).catch(e => { verificador = null; throw e; });
  const p = await verificador; p.montar({ html, css, acoes, lang }); await new Promise(ok => { requestAnimationFrame(ok); });
  // num pedaço de página não há <title> para cobrar
  const r = await p.win.axe.run(p.doc, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'], resultTypes: ['violations'] });
  return r.violations.filter(v => p.inteira || v.id !== 'document-title').map(v => ({ id: v.id, ajuda: v.help, impacto: v.impact, n: v.nodes.length, onde: v.nodes.slice(0, 3).map(n => n.html.slice(0, 120)) }));
}
