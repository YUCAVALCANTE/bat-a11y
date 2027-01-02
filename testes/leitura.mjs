// A passagem de leitura (js/passagens/leitura.js) diz o mesmo que a árvore de acessibilidade do Chromium?
// Monta todas as páginas do jogo, como chegam e já corrigidas, nos dois idiomas, e compara papel, nome e o que fica escondido de cada elemento.
// É a árvore do navegador, que o leitor de tela consulta; nenhum leitor de tela é usado aqui.
// Uso: node testes/leitura.mjs http://localhost:8765/
import { createRequire } from 'module';
import { C } from './ajudante.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const casos = [];
for (const [id, m] of Object.entries(C.missoes)) [...m.etapas, m.transf].forEach((ex, i) => {
  if (ex.tipo === 'corrigir') casos.push([`${id}.${i + 1}`, ex]);
  (ex.contexto || []).filter(c => c.tipo === 'pagina').forEach(c => casos.push([`${id}.${i + 1}c`, c]));
});
C.projeto.decisoes.forEach((d, i) => { if (d.lab?.tipo === 'corrigir') casos.push([`projeto.${i + 1}`, d.lab]); });
// nomes de papel do Chromium que o jogo chama de outro jeito, ou de propósito não distingue
const IGUAL = { image: 'img', StaticText: '', generic: '', paragraph: '', Section: '', sectionheader: '', sectionfooter: '', LabelText: '', Legend: '', time: '', strong: '', emphasis: '', code: '', Date: 'date', DateTime: 'date', DisclosureTriangle: 'button', DisclosureTriangleGrouped: 'button', Details: '', layouttable: 'table', layouttablerow: 'row', layouttablecell: 'cell', gridcell: 'cell', Figcaption: '', figcaption: '', blockquote: '', term: '', definition: '', descriptionlist: '', DescriptionList: '', superscript: '', subscript: '', mark: '', LineBreak: '', separator: '', Abbr: '', none: '' };
const COMPARA = new Set(['button', 'link', 'heading', 'img', 'checkbox', 'radio', 'switch', 'textbox', 'searchbox', 'combobox', 'listbox', 'spinbutton', 'slider', 'date', 'banner', 'navigation', 'main', 'contentinfo', 'complementary', 'search', 'region', 'form', 'dialog', 'alertdialog', 'status', 'alert', 'tab', 'tablist', 'tabpanel', 'table', 'list', 'listitem', 'group', 'radiogroup', 'columnheader', 'rowheader']);
const SEM_NOME = new Set(['list', 'listitem', 'status', 'alert', 'columnheader', 'rowheader', 'tabpanel']); // o jogo não fala o nome destes
const b = await chromium.launch(), falhas = [], vistos = { paginas: 0, elementos: 0 };

async function turma(lista) {
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } }), cdp = await p.context().newCDPSession(p);
  await cdp.send('Accessibility.enable'); await cdp.send('DOM.enable'); await p.goto(`${BASE}404.html`);
  await p.evaluate(async base => { const bb = document.createElement('base'); bb.href = base; document.head.append(bb); const { Pagina } = await import(`${base}js/passagens/pagina.js`); const pg = window.PG = Pagina.criar(960, 'teste'); document.body.replaceChildren(pg.q); await pg.pronta; }, BASE);
  for (const [nome, ex] of lista) for (const l of ['pt', 'en']) for (const pronta of ex.trocas ? [false, true] : [false]) {
    const meus = await p.evaluate(async ({ ex, l, pronta, base }) => {
      const [{ aplicar }, { setLang }, R] = await Promise.all(['js/jogo/tipos.js', 'js/jogo/i18n.js', 'js/passagens/leitura.js'].map(x => import(base + x))); setLang(l);
      const v = o => (o == null ? '' : typeof o === 'string' ? o : o[l]), a = ex.trocas ? aplicar(ex, pronta ? ex.trocas.map((t, i) => (t.certa ? i : -1)).filter(i => i >= 0) : [], l) : { html: v(ex.html), css: v(ex.css) };
      window.PG.montar({ ...a, acoes: {}, lang: l === 'pt' ? 'pt-BR' : 'en' });
      return [...window.PG.doc.body.querySelectorAll('*')].map((el, i) => { el.setAttribute('data-n', i); const fora = R.escondido(el); return { i, html: el.outerHTML.replace(/ data-n="\d+"/g, '').slice(0, 110), papel: fora ? '' : R.papelDe(el), nome: fora ? '' : R.nomeDe(el) }; });
    }, { ex, l, pronta, base: BASE });
    const { root } = await cdp.send('DOM.getDocument', { depth: -1, pierce: true }), porId = new Map(); let quadro;
    (function andar(n) { const at = n.attributes || [], k = at.indexOf('data-n'); if (k >= 0) porId.set(n.backendNodeId, +at[k + 1]); if (n.nodeName === 'IFRAME' && n.frameId) quadro = n.frameId; [...(n.children || []), ...(n.contentDocument ? [n.contentDocument] : [])].forEach(andar); })(root);
    const { nodes } = await cdp.send('Accessibility.getFullAXTree', { frameId: quadro }), deles = new Map();
    for (const n of nodes) if (!n.ignored && porId.has(n.backendDOMNodeId)) deles.set(porId.get(n.backendDOMNodeId), { papel: IGUAL[n.role?.value] ?? n.role?.value, nome: (n.name?.value || '').replace(/\s+/g, ' ').trim() });
    vistos.paginas++;
    for (const m of meus) {
      const d = deles.get(m.i) || { papel: '', nome: '' }; if (!COMPARA.has(m.papel) && !COMPARA.has(d.papel)) continue; vistos.elementos++;
      const onde = `${nome} ${l}${pronta ? ' corrigida' : ''}`;
      if (!m.papel && !d.nome && ['img', 'form'].includes(d.papel)) continue; // svg e formulário sem nome: o navegador guarda o nó, mas não há o que anunciar
      if (m.papel !== d.papel) falhas.push(`papel: jogo "${m.papel}", navegador "${d.papel}" | ${onde} | ${m.html}`);
      else if (!SEM_NOME.has(m.papel) && m.nome !== d.nome) falhas.push(`nome: jogo "${m.nome}", navegador "${d.nome}" | ${onde} | ${m.html}`);
    }
  }
  await p.close();
}
const N = 4; await Promise.all(Array.from({ length: N }, (_, k) => turma(casos.filter((_, i) => i % N === k)))); await b.close();
falhas.slice(0, 60).forEach(f => console.log('  FALHOU', f));
console.log(`leitura: ${vistos.elementos} elementos de ${vistos.paginas} páginas comparados com a árvore do Chromium, ${falhas.length} diferenças`);
process.exit(falhas.length || !vistos.elementos ? 1 : 0);
