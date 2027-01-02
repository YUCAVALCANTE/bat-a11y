// Bat.a11y: uma missão inteira em tela focada.
// Abertura (o caso e a ideia) → etapas → situação nova (transferência) → regra para o caderno → resultado e próxima missão.
import { t, tx, L, nomeMundo } from './i18n.js';
import { h, rico, ricoBlocos, fala, anunciar, faixa, limpar, cena, bicho } from './ui.js';
import * as E from './estado.js';
import { lerRascunho, guardarRascunho } from './rascunho.js';
import { abrirFoco } from './foco.js';
import { montarExercicio, contexto } from './exercicios.js';
import { guia } from './mascote.js';
import { som, vozDoBicho } from './sons.js';
import { ev } from './metricas.js';
import { dominio, liberada } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

const XP_ETAPA = 10, XP_TRANSF = 20, XP_MISSAO = 25, BONUS = { marca: 15, desafio: 20 };
const FALAS_OK = [
  () => L('Isso. E você sabe dizer por quê, que é a parte que conta.', 'That\'s it. And you can say why, which is the part that counts.'),
  () => L('Boa! Uma barreira a menos no caminho.', 'Nice! One barrier fewer on the way.'),
  () => L('Agora dá para terminar, e não só para entrar.', 'Now you can finish, not just get in.'),
  () => L('Uma passagem a mais aberta. Quem vem atrás agradece.', 'One more passage open. Whoever comes next will be glad.'),
  () => L('Consertou a página, e não a pessoa. É assim.', 'You fixed the page, not the person. That\'s the way.'),
  () => L('Ouviu o silêncio que tinha ali? Agora tem resposta.', 'Did you hear the silence that was there? Now there\'s an answer.'),
  () => L('Certo. Guarde o motivo: a próxima página vai ter outra cara.', 'Right. Keep the reason: the next page will look different.'),
  () => L('O Caio ia chegar ao fim dessa sem reclamar. Quase.', 'Caio would get through this one without complaining. Almost.'),
  () => L('A Íris levantou as orelhas. Bom sinal.', 'Íris pricked up her ears. Good sign.'),
  () => L('Simples e inteiro. A gruta gosta de conserto pequeno.', 'Simple and whole. The cave likes small fixes.'),
];
const FALAS_NAO = [
  () => L('Ainda tem alguém do lado de fora. Leia o motivo e tente outro caminho.', 'Someone is still outside. Read the reason and try another way.'),
  () => L('Bati na parede também. O motivo está logo ali.', 'I hit the wall too. The reason is right there.'),
  () => L('Essa porta range, mas ainda não abre. Releia com calma.', 'This door creaks, but it won\'t open yet. Read it again slowly.'),
  () => L('Errar aqui é barato. Na página de verdade, alguém perde a tarde.', 'Mistakes are cheap here. On a real page, someone loses an afternoon.'),
];
// quanto falta para o próximo nível, e a festa quando ele chega
function placarFim(antes) {
  const a = E.nivel(antes), d = E.nivel(E.estado().xp), pct = d.prox ? Math.round((E.estado().xp - d.atual) / (d.prox - d.atual) * 100) : 100;
  return h('div', { class: `fim-nivel${d.n > a.n ? ' subiu' : ''}` }, d.n > a.n ? h('p', { class: 'fn-novo' }, L('Você subiu de nível!', 'You levelled up!')) : null, h('p', {}, h('b', {}, L(`Nível ${d.n}: `, `Level ${d.n}: `)), t(`nivelNome${d.n}`)),
    h('progress', { class: 'fn-barra', max: 100, value: pct, 'aria-hidden': 'true' }), h('small', {}, d.prox ? L(`Faltam ${d.prox - E.estado().xp} XP para o próximo.`, `${d.prox - E.estado().xp} XP to the next one.`) : L('É o nível mais alto.', 'That\'s the top level.')));
}

export function telaMissao(C, raiz, id) {
  const mi = C.missoes[id];
  if (!mi || !liberada(C, id)) { location.hash = '#/'; if (mi) faixa(L(`“${tx(mi.titulo)}” abre quando a missão anterior terminar.`, `“${tx(mi.titulo)}” opens once the previous mission is done.`)); return; }
  const mundo = C.mundos[mi.mundo - 1], nn = String(mundo.numero).padStart(2, '0');
  const reg = E.missao(id);
  const passos = ['abertura', ...mi.etapas.map((_, i) => i), 'transf', 'regra'], total = passos.length;
  let passo = Number.isInteger(reg.passo) ? Math.max(0, Math.min(reg.passo, total - 1)) : 0, xpGanho = 0;
  const retomou = passo > 0, ganhasAntes = idsGanhas(C, E.estado());
  const F = abrirFoco(raiz, { fechar: `#/mundo/${mundo.numero}` });
  const G = guia(limpar, rico), dizer = G.dizer, reagir = G.reagir;
  const palavras = mi.termos?.length ? h('details', { class: 'palavras' }, h('summary', {}, t('termos')), h('dl', {}, mi.termos.map(x => h('div', {}, h('dt', {}, tx(x.t)), h('dd', {}, rico(x.d, 'span')))))) : null;
  F.lado.append(G.el, palavras || '');
  const largo = () => matchMedia('(min-width: 1021px)').matches;
  ev('licao_inicio', { licao: id });

  const kicker = extra => h('p', { class: 'kicker' }, `${t('mundo', { n: nn })} · ${nomeMundo(mundo.numero)} · ${extra || tx(mi.titulo)}${mi.desafio ? ` · ${t('desafioAto')}` : ''}`);
  const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
  const focarTitulo = () => { F.corpo.querySelector('h1')?.focus({ preventScroll: true }); scrollTo({ top: 0 }); };
  const mostrar = el => el.scrollIntoView({ block: 'nearest', behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth' });

  const mostrarTopo = el => el.scrollIntoView({ block: 'start' });

  function ir(n) {
    passo = n; E.salvarPasso(id, Math.min(passo, total - 1));
    F.progresso(passo / total, { atual: passo + 1, total }); som.pagina();
    const p = passos[passo];
    F.pedirConfirmacao(p !== 'abertura');
    if (palavras) palavras.open = largo();
    if (p === 'abertura') abertura(); else if (p === 'transf') exercicio(mi.transf, true); else if (p === 'regra') regra(); else exercicio(mi.etapas[p], false, p);
  }

  function abertura() {
    limpar(F.corpo).append(h('div', { class: 'cena-topo' }, cena(mundo.numero, mundo.missoes.every(m => E.estado().missoes[m]?.concluida) ? 'pronto' : 'traco')), kicker(L(`missão ${mundo.missoes.indexOf(id) + 1}`, `mission ${mundo.missoes.indexOf(id) + 1}`)), h('h1', { tabindex: '-1' }, tx(mi.titulo)),
      fala(mi.quem, rico(mi.abertura)), mi.aparte ? fala(mi.aparte.quem, rico(mi.aparte.texto)) : null,
      h('section', { class: 'ideia' }, h('h2', {}, t('ideia')), ricoBlocos(mi.ideia)));
    dizer(retomou ? t('retomando') : L('Leia o caso com calma. Quando quiser, comece.', 'Read the case at your own pace. Start when you like.'));
    limpar(F.botoes).append(botao(t('comecarMissao'), 'tinta', () => ir(1)));
    focarTitulo();
  }

  function exercicio(ex, transf, indice) {
    const gaveta = `${id}.${transf ? 'T' : indice}`, x = montarExercicio(['corrigir', 'escrever'].includes(ex.tipo) ? { ...ex, rascunho: { ler: () => lerRascunho(gaveta), guardar: v => guardarRascunho(gaveta, v) } } : ex), lab = ex.tipo === 'corrigir';
    const retorno = h('div', { class: 'retorno', hidden: true });
    let pista = 0, pedidas = 0, erros = 0, demo = false, resolvido = false, certeza = null;
    const n = ex.pistas.length;
    const certezaEl = lab ? null : h('fieldset', { class: 'certeza', hidden: true }, h('legend', {}, t('certeza')),
      [1, 2, 3].map(k => { const i = `cz-${k}`; return h('label', { for: i, class: 'cz' }, h('input', { type: 'radio', name: 'certeza', id: i, value: String(k), class: 'visualmente-oculto', onchange: () => { certeza = k; } }), h('span', {}, t(`certeza${k}`))); }));
    limpar(F.corpo).append(ex.tipo === 'numero' ? h('div', { class: 'conta-cena' }, cena(mundo.numero, 'traco')) : h('span', { hidden: true }), kicker(transf ? t('casoNovo') : null), rico(ex.enunciado, 'h1', { tabindex: '-1' }), transf ? h('p', { class: 'sub' }, t('casoNovoTx')) : null,
      ex.apoio ? rico(ex.apoio, 'p', { class: 'apoio' }) : null, ...(ex.tipo === 'escrever' && (ex.contexto || []).some(c => c.tipo === 'figura') ? [h('div', { class: 'com-figura' }, h('div', {}, ex.contexto.map(contexto)), x.el)] : [...(ex.contexto || []).map(contexto), x.el]),
      certezaEl, retorno);
    // a pergunta de certeza só aparece depois que a pessoa mexe na resposta (uma coisa de cada vez)
    if (certezaEl) ['change', 'input', 'click'].forEach(e => x.el.addEventListener(e, () => { if (!resolvido) certezaEl.hidden = false; }));
    reagir(null);
    dizer(transf ? L('Página nova, mesma pergunta: dá para terminar a tarefa?', 'New page, same question: can you finish the task?') : ({
      corrigir: () => L('Percorra antes de mexer. Depois conserte do jeito mais simples e passe de novo pelas quatro.', 'Walk through before you touch it. Then fix it the simplest way and go through all four again.'),
      campos: () => L('O texto certo depende de para que a pessoa veio até aqui.', 'The right text depends on what the person came here to do.'),
      escrever: () => L('Escreva curto. Quem vai ler está com pressa.', 'Keep it short. Whoever reads this is in a hurry.'),
      orcamento: () => L('Primeiro quem não consegue terminar. Depois, o resto.', 'First the people who can\'t finish. Then the rest.'),
      contraste: () => L('Aqui quem decide é o número, e ele vale para todo mundo.', 'The number decides here, and it counts for everyone.'),
      numero: () => L('Sem pressa na conta.', 'Take your time with the sum.') }[ex.tipo] || (() => (ex.contexto || []).some(c => c.tipo === 'pagina') ? L('A página responde de verdade. Entre nela antes de escolher.', 'The page really responds. Go inside before you choose.') : L('Leia com calma. A dica está logo abaixo, se precisar.', 'Take your time. There\'s a hint just below if you need it.')))());

    const rotDica = () => (pista < n ? `${t('pedirDica')} ${pista + 1}/${n + 1}` : t('exemplo'));
    const dica = k => h('div', { class: 'retorno-dica' }, h('b', {}, L(`Dica ${k + 1}: `, `Hint ${k + 1}: `)), rico(ex.pistas[k], 'span'));
    const caixaDicas = h('div', { class: 'dicas', role: 'status' }); retorno.before(caixaDicas);
    const bDica = botao(rotDica(), 'vazado', () => {
      if (pista < n) { caixaDicas.append(dica(pista)); pista++; pedidas++; bDica.textContent = rotDica(); }
      else { demo = true; caixaDicas.append(h('div', { class: 'raciocinio' }, h('p', { class: 'rac-tit' }, t('exemplo')), ricoBlocos(ex.explica))); bDica.disabled = true; }
      mostrar(caixaDicas.lastElementChild);
    });
    const bVer = botao(t('verificar'), 'tinta', conferir);
    x.el.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('input[type=text]')) { e.preventDefault(); bVer.click(); } });
    limpar(F.botoes).append(bDica, lab ? x.recomecar : null, bVer);
    focarTitulo();

    let conferindo = false;
    async function conferir() {
      if (resolvido || conferindo) return;
      conferindo = true; bVer.disabled = true;
      let r; try { r = await x.conferir(); } finally { conferindo = false; bVer.disabled = false; }
      if (!retorno.isConnected) return; // a pessoa saiu durante a conferência
      retorno.hidden = false;
      if (r.vazio) { limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.vazio)); retorno.className = 'retorno aviso'; anunciar(r.vazio); mostrar(retorno); return; }
      ev('resposta', { licao: id, exercicio: `${id}.${transf ? 'T' : indice + 1}`, acertou: !!r.ok, detalhe: r.detalhe });
      if (certeza) E.registrarPrevisao(id, transf ? 'transf' : indice, { certeza, acertou: !!r.ok });
      if (r.ok) {
        resolvido = true; x.travar(); if (['corrigir', 'escrever'].includes(ex.tipo)) guardarRascunho(gaveta, null);
        if (certezaEl) { if (certeza) certezaEl.querySelectorAll('input').forEach(i => { i.disabled = true; }); else certezaEl.hidden = true; }
        const primeira = transf ? !reg.transf : !reg.etapas[indice];
        E.registrarEtapa(id, indice, { pista: pedidas, demo, transf, erros });
        if (primeira) { const g = (transf ? XP_TRANSF : XP_ETAPA) / (demo ? 2 : 1); xpGanho += g; E.ganharXp(g); }
        retorno.className = 'retorno ok';
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, t('certo')), certeza === 3 ? h('p', { class: 'calibra' }, t('calibrou')) : null, r.passagens ? h('p', { class: 'vitoria' }, r.passagens.map(x => h('span', {}, `${x} `, h('b', { 'aria-hidden': 'true' }, '✓'))), h('button', { type: 'button', class: 'btn vazado', onclick: () => mostrarTopo(r.ver) }, L('Ver a página consertada', 'See the fixed page'))) : null, r.porque ? rico(r.porque) : null, ricoBlocos(ex.explica));
        dizer(FALAS_OK[(C.ordem.indexOf(id) * 3 + (transf ? 2 : Number(indice) || 0)) % FALAS_OK.length]()); reagir('feliz'); som.certo();
        limpar(F.botoes).append(botao(t('seguir'), 'tinta', () => ir(passo + 1)));
        F.botoes.querySelector('button').focus({ preventScroll: true });
      } else {
        erros++; E.registrarErro(id, r.detalhe || '');
        retorno.className = 'retorno nao';
        const dar = pista === 0 && !['corrigir', 'escrever'].includes(ex.tipo); // nessas duas, a lista do que falta já é a dica
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.quase ? t('quase') : t('ainda')), certeza === 3 ? h('p', { class: 'calibra' }, t('surpresa')) : null,
          r.porque ? rico(r.porque) : null, r.msg ? h('p', {}, r.msg) : null, dar ? dica(0) : null);
        if (dar) { pista = 1; bDica.textContent = rotDica(); }
        dizer(FALAS_NAO[(C.ordem.indexOf(id) + erros - 1) % FALAS_NAO.length]()); reagir('preocupa'); som.erro();
      }
      mostrar(retorno); anunciar(retorno.textContent);
    }
  }

  function regra() {
    limpar(F.corpo).append(kicker(), h('h1', { tabindex: '-1' }, t('regraDiario')), h('div', { class: 'regra-cartao' }, h('p', { class: 'rc-tit' }, tx(mi.titulo)), rico(mi.regra, 'p', { class: 'rc-regra' })));
    dizer(L('Esta vai para o caderno. Serve para as suas páginas também.', 'This one goes in the notebook. It works for your own pages too.')); reagir('feliz');
    limpar(F.botoes).append(botao(L('Anotar e concluir', 'Write it down and finish'), 'tinta', concluir));
    focarTitulo();
  }

  function concluir() {
    const primeira = !E.estado().missoes[id]?.concluida;
    const xpAntes = E.estado().xp - xpGanho; E.concluirMissao(id); F.pedirConfirmacao(false);
    const d = dominio(C, id), bonus = primeira ? [d === 3 && [BONUS.marca, L('marca máxima', 'top mark')], mi.desafio && [BONUS.desafio, L('desafio', 'challenge')]].filter(Boolean) : [];
    if (primeira) { const g = XP_MISSAO + bonus.reduce((s, [v]) => s + v, 0); xpGanho += g; E.ganharXp(g); }
    ev('licao_fim', { licao: id });
    F.progresso(1, { atual: total, total, fim: true }); som.fim();
    setTimeout(() => { if (F.corpo.isConnected && F.corpo.querySelector('.fim')) vozDoBicho(); }, 2100); // depois da música, o bicho comemora
    const novas = novasDesde(C, E.estado(), ganhasAntes);
    const prox = C.ordem[C.ordem.indexOf(id) + 1], feitas = mundo.missoes.filter(m => E.estado().missoes[m]?.concluida).length;
    const pronto = feitas === mundo.missoes.length, falta = mundo.missoes.length - feitas;
    const quem = mi.quem === 'bat' ? ['iris', 'caio', 'mel', 'lume'][mundo.numero % 4] : mi.quem;
    limpar(F.corpo).append(h('div', { class: 'fim' },
      h('figure', { class: 'fim-cena', 'aria-hidden': 'true' }, cena(mundo.numero, pronto ? 'pronto' : 'traco'), bicho(quem, 'fim-bicho'), h('span', { class: 'pingos' }, [...'abcdef'].map(() => h('i')))),
      kicker(), h('h1', { tabindex: '-1' }, pronto ? L(`Porta aberta: ${nomeMundo(mundo.numero)}!`, `Door open: ${nomeMundo(mundo.numero)}!`) : t('fimTitulo')),
      h('p', { class: 'fim-xp' }, xpGanho ? t('fimXp', { n: xpGanho }) : L('Sem XP novo: esta você já tinha feito.', 'No new XP: you had done this one before.'), bonus.map(([v, r]) => h('small', {}, L(` ${r}: +${v}`, ` ${r}: +${v}`)))), avisoNovas(novas), placarFim(xpAntes),
      h('p', {}, pronto ? L('As três missões estão feitas. A porta desta sala abriu, e agora abre para todo mundo.', 'All three missions are done. This room\'s door is open, and now it opens for everyone.') : L(`${falta === 1 ? 'Falta uma missão' : `Faltam ${falta} missões`} para abrir esta sala de vez. Por enquanto, a porta está só encostada.`, `${falta} more mission${falta > 1 ? 's' : ''} until this room is fully open. For now the door is only ajar.`)),
      h('div', { class: `marca-missao d${d}` }, h('b', {}, t('fimNivel', { n: t(`nivel${d}`) })), h('p', {}, t(`nivelExp${d}`)))));
    if (palavras) palavras.open = false;
    dizer(prox ? L(`A próxima: “${tx(C.missoes[prox].titulo)}”`, `Up next: “${tx(C.missoes[prox].titulo)}”`) : L('As doze salas estão abertas. Falta reabrir a gruta!', 'All twelve rooms are open. Only reopening the cave is left!')); reagir('feliz');
    limpar(F.botoes).append(botao(t('paraEstante'), 'vazado', () => { location.hash = '#/'; }),
      prox ? botao(t('proxima'), 'tinta', () => { location.hash = `#/missao/${prox}`; }) : C.projeto ? botao(t('projeto'), 'tinta', () => { location.hash = '#/projeto'; }) : null);
    focarTitulo(); anunciar(`${t('fimTitulo')}. ${xpGanho ? t('fimXp', { n: xpGanho }) : ''}`);
  }
  ir(passo);
}
