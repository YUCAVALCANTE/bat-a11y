# Acessibilidade · Bat.a11y

Meta: WCAG 2.2 nível AA no jogo, na ementa, nas aulas e na página 404. Este documento conta o que foi conferido e o que falta. **Não é uma declaração de conformidade**, e nenhuma pessoa com deficiência testou o jogo até agora.

## Conferido em 02/01/2027

- **Teste automático** (`testes/acessibilidade.mjs`, em todo pull request): axe-core com as regras WCAG 2.0 a 2.2, A e AA, mais boas práticas, em computador (1280 × 900), iPhone 13 emulado e 320 px, em português (com movimento reduzido) e inglês. Passa por início, mundo, caderno, selos, oficina livre, leitores de tela, fontes, certificado, revisão, projeto e cada tipo de pergunta, antes de responder, com aviso, com acerto, nas quatro passagens e na rota sem código. Resultado: zero problemas.
- O mesmo teste reprova rolagem lateral e alvo de toque menor que 24 × 24 px.
- **Passagem de leitura** (`testes/leitura.mjs`): papel, nome e o que fica escondido, comparados com a árvore de acessibilidade do Chromium em todas as páginas do jogo.
- **Jogo inteiro** (`testes/jogo.mjs`): as 36 missões, o projeto, a oficina livre e a falha de rede com "Tentar de novo".

Duas coisas têm barreira de propósito, porque são o exercício: as páginas dentro da prévia e a amostra do exercício de contraste. A amostra fica escondida do leitor de tela, e o número da razão está escrito ao lado.

## O que o jogo faz

- Tudo funciona por teclado; nada exige arrastar. A ordem se muda com botões Subir e Descer.
- Toda página de exercício tem "A tela em palavras", com o que se vê nela, para quem não enxerga a prévia.
- Contraste se acerta pelo número, sem precisar perceber a diferença entre as cores.
- O editor de HTML e CSS é um campo de texto comum: Tab sai do campo, e o recuo tem botão próprio.
- Quem não escreve código resolve os mesmos exercícios escolhendo as mudanças.
- Acerto, erro e meta cumprida têm símbolo e texto, além da cor.
- Texto maior, mais contraste, animações e sons nos ajustes. "Reduzir movimento" do sistema é respeitado.
- Sem tempo, ranking ou perda por ficar dias sem jogar.
- As aulas funcionam sem JavaScript.

## Falta

- Testar com pessoas com deficiência.
- Testar com leitores de tela de verdade (NVDA, JAWS, VoiceOver e TalkBack).
- Testar em celulares reais, com zoom de 200%, e com comando de voz.
- Versão em Libras. O jogo explica quando ela é necessária e por que precisa ser feita com pessoas surdas, mas ainda não tem nenhum vídeo em Libras.

Encontrou uma barreira? Abra uma issue contando o aparelho, o navegador, a tecnologia assistiva e a tela.
