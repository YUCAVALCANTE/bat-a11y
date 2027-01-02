// Bat.a11y: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Papel que dobra, uma porta de pedra que corre e os estalidos da morcega.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

const vezes = (n, f) => { for (let i = 0; i < n; i++) f(i); };
const mesa = (a, saida) => {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  return { tom, sopro, a, saida };
};
const VOLUME = { certo: 0.5, erro: 0.5, pagina: 0.7, fim: 0.34, bicho: 0.42 };
const SONS = {
  // uma folha grossa que dobra
  pagina: ({ sopro }, t) => { sopro(t, .12, .3, 1800, { ate: 3600, q: .8, ataque: .04 }); sopro(t + .11, .05, .34, 700, { q: 1.4, ataque: .003 }); return .22; },
  // o trinco cede, e o eco volta duas vezes, cada vez mais longe
  certo: ({ tom, sopro }, t) => { sopro(t, .03, .5, 1100, { q: 3, ataque: .001 }); [[0, .24], [.17, .12], [.34, .06]].forEach(([d, v]) => { tom(523, t + .05 + d, .2, v, 'triangle', { ataque: .003 }); tom(784, t + .12 + d, .3, v, 'triangle', { ataque: .003 }); }); return .9; },
  // batida numa porta que não abre
  erro: ({ tom, sopro }, t) => { [0, .16].forEach(d => { tom(128, t + d, .13, .5, 'sine', { ate: 84, ataque: .002 }); sopro(t + d, .05, .34, 420, { q: 1, ataque: .002 }); }); return .4; },
  // a porta de pedra corre, bate no fundo, e o salão inteiro responde
  fim: ({ tom, sopro }, t) => { sopro(t, .8, .34, 180, { ate: 420, q: 1.4, ataque: .25 }); tom(74, t + .8, .4, .8, 'sine', { ate: 46, ataque: .004 }); [[0, .2], [.5, .08], [.95, .035]].forEach(([e, v]) => [392, 523, 659, 784].forEach((f, i) => tom(f, t + 1 + e + i * .1, .7, v, 'triangle', { ataque: .01 }))); return 2.9; },
  // a morcega: estalidos bem rápidos, baixados para a faixa que a gente ouve, e a volta do eco
  bicho: ({ tom, sopro }, t) => { vezes(7, i => { const d = .42 * (1 - (1 - i / 7) ** 1.7); tom(5200 - i * 260, t + d, .022, .3, 'sine', { ate: 2600, ataque: .001 }); }); vezes(5, i => tom(4300 - i * 240, t + .62 + i * .05, .024, .09, 'sine', { ate: 2300, ataque: .001 })); sopro(t + .9, .07, .22, 900, { ate: 500, q: .8, ataque: .02 }); sopro(t + 1.02, .07, .2, 900, { ate: 500, q: .8, ataque: .02 }); return 1.15; },
};
function tocar(nome) {
  if (document.hidden || (navigator.userActivation && !navigator.userActivation.hasBeenActive)) return;
  try {
    a ||= new (window.AudioContext || window.webkitAudioContext)();
    if (a.state === 'suspended') a.resume();
    const g = a.createGain(); g.gain.value = VOLUME[nome]; g.connect(a.destination);
    SONS[nome](mesa(a, g), a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
// dois sons no mesmo instante viram um só
function efeito(nome) {
  if (!ligado || performance.now() - ultimo < 250) return;
  ultimo = performance.now(); tocar(nome);
}
export const som = { certo: () => efeito('certo'), erro: () => efeito('erro'), pagina: () => efeito('pagina'), fim: () => efeito('fim') };
let falou = 0;
export function vozDoBicho() {
  if (!voz || performance.now() - falou < 900) return;
  falou = performance.now(); tocar('bicho');
}
