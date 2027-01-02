// Bat.a11y: a página do exercício. O HTML da pessoa é limpo (nada de script) e montado dentro de previa.html,
// que tem uma política própria: lá dentro nenhum código roda. Quem faz os botões funcionarem é este arquivo,
// com uma lista curta de ações conhecidas.
const TIRAR = 'script, iframe, frame, object, embed, link, meta, base, noscript, template, applet, portal';
const URLS = ['href', 'src', 'srcset', 'action', 'formaction', 'poster', 'data', 'background', 'ping', 'xlink:href'];

export function sanear(html) {
  const d = new DOMParser().parseFromString(html, 'text/html');
  // <input name="attributes"> dentro de um <form> esconderia a propriedade do formulário e travaria a conferência
  for (const n of ['name', 'id']) d.querySelectorAll(`[${n}]`).forEach(e => { const v = e.getAttribute(n); if (v !== 'id' && v in Element.prototype) e.removeAttribute(n); });
  d.querySelectorAll(TIRAR).forEach(e => e.remove());
  d.querySelectorAll('*').forEach(el => {
    for (const a of [...el.attributes]) {
      const n = a.name.toLowerCase();
      if (/^on/.test(n)) { el.setAttribute(`data-${n}`, a.value); el.removeAttribute(a.name); }
      else if (URLS.includes(n)) {
        const v = a.value.trim();
        if (n === 'href' && /^#/.test(v)) continue;
        if (n === 'src' && /^(img\/pagina\/[\w-]+\.webp|data:image\/(png|webp|gif|jpeg);)/.test(v)) continue;
        if (n === 'src') { el.setAttribute('data-arquivo', v.split(/[\\/]/).pop().slice(0, 80)); el.removeAttribute('src'); }
        else if (n === 'href') el.setAttribute('href', '#'); // continua sendo um link, mas não sai da página
        else el.removeAttribute(a.name);
      } else if (n === 'style' && /url\s*\(/i.test(a.value)) el.removeAttribute('style');
    }
  });
  return d;
}
// o foco simulado (botão Tab da tela) usa uma classe; aqui o :focus da pessoa passa a valer também para ela
export const focoNoCss = css => String(css).replace(/@import[^;]*;?/gi, '').replace(/url\s*\([^)]*\)/gi, 'none')
  .replace(/:focus-within/g, ':is(:focus-within, :has(.sim-foco))').replace(/:focus-visible/g, ':is(:focus-visible, .sim-foco)').replace(/:focus(?![-\w])/g, ':is(:focus, .sim-foco)');

const BASE = `:where(.sim-foco){outline:2px solid #1b57b0;outline-offset:1px}
:where(html){font:400 16px/1.5 Atkinson,system-ui,sans-serif;color:#1c222d;background:#fff}:where(body){margin:0;padding:20px}
:where(h1){font-size:1.7em;line-height:1.2;margin:.2em 0 .5em}:where(h2){font-size:1.3em;line-height:1.25;margin:1em 0 .4em}:where(h3){font-size:1.1em;margin:1em 0 .3em}
:where(button,input,select,textarea){font:inherit}:where(img){max-width:100%}:where(a){color:#1b57b0}
:where([hidden]){display:none!important}:where(dialog){border:2px solid #22324f;padding:20px;max-width:90vw}
:where(table){border-collapse:collapse}:where(img[data-arquivo]){display:inline-block;min-width:60px;min-height:40px;border:1px solid #777}`;
const FONTE = [[400, 'normal'], [700, 'normal'], [400, 'italic']].map(([p, e]) => `@font-face{font-family:Atkinson;src:url(fontes/atkinson-hyperlegible-latin-${p}-${e}.woff2);font-weight:${p};font-style:${e};font-display:swap}`).join('');

const chamadas = s => [...String(s).matchAll(/([a-zA-Z_]\w*)\(([^()]*)\)/g)].filter(m => !['if', 'return'].includes(m[1])).map(m => ({ nome: m[1], args: m[2].match(/'[^']*'|"[^"]*"|[^,\s]+/g) || [] }));

export class Pagina {
  constructor(quadro) { this.q = quadro; }
  static criar(largura, titulo) {
    const f = document.createElement('iframe'); f.src = 'previa.html'; f.title = titulo; if (largura) f.style.width = `${largura}px`;
    const p = new Pagina(f); p.pronta = new Promise(ok => f.addEventListener('load', () => { p.carregou = true; ok(p); }, { once: true }));
    return p;
  }
  get aberta() { return !!this.carregou && !!this.doc; } // fora da tela, o quadro perde o documento
  get doc() { return this.q.contentDocument; }
  get win() { return this.q.contentWindow; }
  montar({ html, css = '', acoes = {}, lang = 'pt-BR' }) {
    this.fonte = { html, css, acoes, lang }; this.acoes = acoes; this.foco = null; this.modal = null; this.log = [];
    const novo = sanear(html), d = this.doc, raiz = d.documentElement, inteira = /<html[\s>]/i.test(html);
    for (const a of [...raiz.attributes]) raiz.removeAttribute(a.name);
    for (const a of novo.documentElement.attributes) raiz.setAttribute(a.name, a.value);
    if (!inteira) raiz.setAttribute('lang', lang);
    this.inteira = inteira; this.titulo = novo.title || '';
    d.querySelectorAll('head style, head title').forEach(s => s.remove());
    const st = txt => { const s = d.createElement('style'); s.textContent = txt; return s; };
    novo.querySelectorAll('style').forEach(s => { s.textContent = focoNoCss(s.textContent); });
    d.head.append(st(FONTE + BASE), ...[...novo.head.querySelectorAll('style')].map(s => st(s.textContent)), st(focoNoCss(css)));
    if (novo.title) { const t = d.createElement('title'); t.textContent = novo.title; d.head.append(t); }
    d.body.replaceWith(d.importNode(novo.body, true));
    return this;
  }
  // ---------- foco ----------
  visivel(el) {
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) { const cs = this.win.getComputedStyle(n); if (cs.display === 'none' || (n === el && cs.visibility !== 'visible')) return false; if (n.parentElement?.tagName === 'DETAILS' && !n.parentElement.open && n.tagName !== 'SUMMARY') return false; }
    return true;
  }
  focaveis() {
    const raiz = this.modal || this.doc, l = [...raiz.querySelectorAll('a[href], button, input, select, textarea, summary, audio[controls], video[controls], [tabindex], [contenteditable=""], [contenteditable="true"]')]
      .filter(e => !e.disabled && e.type !== 'hidden' && !e.closest('[inert]') && !e.closest('fieldset[disabled]') && e.tabIndex >= 0 && this.visivel(e));
    const radios = {};
    const f = l.filter(e => { if (e.type !== 'radio' || !e.name) return true; const k = e.name; const g = l.filter(x => x.type === 'radio' && x.name === k); const m = g.find(x => x.checked) || g[0]; radios[k] = m; return m === e; });
    return [...f.filter(e => e.tabIndex > 0).sort((a, b) => a.tabIndex - b.tabIndex), ...f.filter(e => e.tabIndex === 0)];
  }
  focar(el) { this.doc.querySelectorAll('.sim-foco').forEach(e => { e.classList.remove('sim-foco'); if (!e.className) e.removeAttribute('class'); }); this.foco = el || null; if (el) { el.classList.add('sim-foco'); el.scrollIntoView?.({ block: 'nearest', inline: 'nearest' }); } return el; }
  tab(d = 1) { const f = this.focaveis(); if (!f.length) return this.focar(null); let i = f.indexOf(this.foco); if (i < 0) i = this.perto(f, d); else i += d; return this.focar(f[i] || null); } // depois do último, o foco sai da página
  perto(f, d) { // o foco estava num lugar que não entra no Tab (ou sumiu): segue dali
    if (!this.foco?.isConnected) return d > 0 ? 0 : f.length - 1;
    const i = f.findIndex(e => this.foco.compareDocumentPosition(e) & 4); return d > 0 ? (i < 0 ? f.length : i) : (i < 0 ? f.length : i) - 1;
  }
  // ---------- agir ----------
  tecla(k, el = this.foco) {
    if (k === 'Escape' && this.modal) { this.chamar('fechar', [`'${this.modal.id}'`]); return true; }
    if (!el) return false;
    const tag = el.tagName, botao = tag === 'BUTTON' || tag === 'SUMMARY' || (tag === 'INPUT' && /^(submit|button|reset|image)$/.test(el.type));
    let agiu = false;
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const c = n.getAttribute('data-onkeydown') || n.getAttribute('data-onkeyup') || n.getAttribute('data-onkeypress'); if (!c) continue;
      const nomes = [...c.matchAll(/['"](Enter|Escape| |Space|ArrowDown|ArrowUp)['"]/g)].map(m => (m[1] === 'Space' ? ' ' : m[1]));
      if (!nomes.length || nomes.includes(k)) { this.rodar(c, n); agiu = true; }
    }
    if (agiu && !botao) return true;
    if (k === 'Enter' && (botao || (tag === 'A' && el.hasAttribute('href')))) return this.clicar(el);
    if (k === 'Enter' && tag === 'INPUT' && el.form) return this.enviar(el.form);
    if (k === ' ' && (botao || /^(checkbox|radio)$/.test(el.type))) return this.clicar(el);
    return agiu;
  }
  clicar(el) {
    if (!el || el.disabled) return false;
    let agiu = false; const rot = el.closest('label'), campo = rot?.control;
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) { const c = n.getAttribute('data-onclick'); if (c) { this.rodar(c, n); agiu = true; } }
    if (!el.isConnected) return true;
    const t = campo && campo !== el ? campo : el;
    if (t.type === 'checkbox') { t.checked = !t.checked; agiu = true; } else if (t.type === 'radio') { t.checked = true; agiu = true; }
    if (campo && campo !== el) this.focar(campo);
    if (el.tagName === 'SUMMARY' && el.parentElement.tagName === 'DETAILS') { el.parentElement.open = !el.parentElement.open; this.log.push({ fez: 'details', el }); agiu = true; }
    const a = el.closest('a[href]');
    if (a) { agiu = true; const h = a.getAttribute('href'), alvo = h.length > 1 && this.doc.getElementById(h.slice(1)); this.log.push({ fez: 'link', el: a, alvo }); if (alvo) { if (alvo.matches('a[href], button, input, select, textarea, [tabindex]')) this.focar(alvo); else { this.focar(null); this.foco = alvo; } this.log.push({ foco: alvo }); } }
    if (/^submit$/.test(el.type) && el.form) { this.enviar(el.form); agiu = true; }
    return agiu;
  }
  enviar(form) { const c = form.getAttribute('data-onsubmit'); this.log.push({ fez: 'submit', el: form }); if (c) this.rodar(c, form); return true; }
  rodar(codigo, el) { chamadas(codigo).forEach(c => this.chamar(c.nome, c.args, el)); }
  chamar(nome, args = [], el = null) {
    const v = args.map(a => (a === 'this' ? el : /^['"]/.test(a) ? a.slice(1, -1) : a)), id = x => (typeof x === 'string' ? this.doc.getElementById(x) : x), mudou = (e, tipo) => e && this.log.push({ [tipo]: e });
    this.log.push({ fez: nome, el });
    const F = {
      mostrar: x => { const e = id(x); if (e) { e.hidden = false; mudou(e, 'mostrou'); } },
      esconder: x => { const e = id(x); if (e) e.hidden = true; },
      avisar: (x, txt) => { const e = id(x); if (e) { const nasceu = !this.visivel(e) && e.getAttribute('role') !== 'alert'; e.hidden = false; e.textContent = txt; this.log.push({ escreveu: e, nasceu }); } },
      atributo: (x, a, val) => { const e = id(x); if (e && /^(aria-[a-z]+|class|disabled|hidden)$/.test(a)) { e.setAttribute(a, val); mudou(e, 'estado'); } },
      focar: x => { const e = id(x); if (e && this.visivel(e) && e.matches('a[href], button, input, select, textarea, summary, [tabindex]')) { this.focar(e); this.log.push({ foco: e }); } },
      alternar: x => {
        const e = id(x); if (!e) return; const alvo = this.doc.getElementById(e.getAttribute('aria-controls')) || e.nextElementSibling, antes = alvo && this.visivel(alvo);
        if (e.hasAttribute('aria-expanded')) { e.setAttribute('aria-expanded', String(e.getAttribute('aria-expanded') !== 'true')); mudou(e, 'estado'); }
        if (alvo && this.visivel(alvo) === antes) alvo.hidden = antes; // o CSS da pessoa pode já ter aberto pelo aria-expanded
      },
      ligar: x => { const e = id(x); for (const a of ['aria-pressed', 'aria-checked']) if (e?.hasAttribute(a)) { e.setAttribute(a, String(e.getAttribute(a) !== 'true')); mudou(e, 'estado'); } e?.classList.toggle('ligado'); },
      abrir: x => { // um <dialog> aberto como janela modal leva o foco, prende o Tab e fecha com Escape; uma <div> só aparece
        const e = id(x); if (!e) return; e.hidden = false;
        if (e.tagName === 'DIALOG') { this.volta = this.foco || el; e.setAttribute('open', ''); this.modal = e; const f = this.focaveis(); this.focar(e.querySelector('[autofocus]') || f[0]); this.log.push({ foco: this.foco || e, janela: e }); } else mudou(e, 'mostrou');
      },
      fechar: x => { const e = id(x) || el?.closest('dialog, [role=dialog]'); if (!e) return; if (e.tagName === 'DIALOG') { const m = this.modal === e; e.removeAttribute('open'); if (m) { this.modal = null; this.focar(this.volta?.isConnected ? this.volta : null); this.log.push({ foco: this.foco }); } } else { const dentro = e.contains(this.foco); e.hidden = true; if (dentro) { this.focar(null); this.log.push({ perdeu: true }); } } },
      remover: x => { const e = id(x); if (e) { if (e.contains(this.foco)) { this.foco = null; this.log.push({ perdeu: true }); } e.remove(); } },
    };
    if (this.acoes[nome]) this.rodar(this.acoes[nome], el); else F[nome]?.(...v);
  }
}
