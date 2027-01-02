// Bat.a11y: contas de cor da WCAG 2.2 (luminância relativa e razão de contraste).
export function hex(s) {
  const m = String(s).trim().match(/^#?([0-9a-f]{3}|[0-9a-f]{6})$/i);
  if (!m) return null;
  const x = m[1].length === 3 ? [...m[1]].map(c => c + c).join('') : m[1];
  return [0, 2, 4].map(i => parseInt(x.slice(i, i + 2), 16));
}
export const paraHex = c => '#' + c.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
// "rgb(1, 2, 3)", "rgba(1, 2, 3, .5)" ou "color(srgb 1 1 1)", do jeito que o navegador devolve
export function ler(s) {
  const n = (String(s).match(/-?[\d.]+(e-?\d+)?/g) || []).map(Number);
  if (/^rgb/.test(s)) return [n[0], n[1], n[2], n[3] ?? 1];
  if (/^color\(srgb/.test(s)) return [n[0] * 255, n[1] * 255, n[2] * 255, n[3] ?? 1];
  return null;
}
export const sobre = (a, b) => { const k = a[3] ?? 1; return [0, 1, 2].map(i => a[i] * k + b[i] * (1 - k)).concat(1); };
export function luminancia(c) {
  const [r, g, b] = c.slice(0, 3).map(v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}
export function razao(a, b) { const x = luminancia(a), y = luminancia(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
// a tela mostra duas casas, sempre para baixo: 4,499 não vira 4,50
export const duas = r => (Math.floor(r * 100 + 1e-9) / 100).toFixed(2);

// fundo de verdade atrás de um elemento: soma as camadas transparentes; null quando há imagem no caminho
export function fundoDe(el) {
  const camadas = []; let n = el;
  for (; n && n.nodeType === 1; n = n.parentElement) {
    const cs = n.ownerDocument.defaultView.getComputedStyle(n);
    if (cs.backgroundImage !== 'none') return null;
    const c = ler(cs.backgroundColor);
    if (c && c[3] > 0) { camadas.push(c); if (c[3] === 1) break; }
  }
  return camadas.reverse().reduce((b, c) => sobre(c, b), [255, 255, 255, 1]);
}
export function contrasteDe(el) {
  const cs = el.ownerDocument.defaultView.getComputedStyle(el), b = fundoDe(el); if (!b) return null;
  const t = ler(cs.color); if (!t) return null;
  let op = 1; for (let n = el; n && n.nodeType === 1; n = n.parentElement) op *= +n.ownerDocument.defaultView.getComputedStyle(n).opacity;
  return razao(sobre([t[0], t[1], t[2], t[3] * op], b), b);
}
export function grande(el) { const cs = el.ownerDocument.defaultView.getComputedStyle(el), px = parseFloat(cs.fontSize); return px >= 24 || (px >= 18.66 && +cs.fontWeight >= 700); }
