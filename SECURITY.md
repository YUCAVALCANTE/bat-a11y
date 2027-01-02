# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório (aviso privado).

## O que o jogo faz para se proteger

- **Conta a partir da segunda missão.** Sem conta, o progresso fica só no navegador (`bat-a11y:v1`) e nada de login é carregado. Com conta (Supabase, PKCE), cada pessoa só lê e grava a própria linha em `progresso_a11y` (RLS).
- **O HTML da pessoa não roda código.** O que se escreve é limpo (sem script, sem `on…`, sem endereço de fora) e montado em `previa.html`, um quadro com política própria que bloqueia qualquer script. Os botões funcionam por uma lista curta de ações conhecidas, lida fora do quadro. O teste `testes/jogo.mjs` tenta passar um script e confere que ele não roda.
- **A sua página não sai do aparelho.** O que se cola na oficina livre fica só no navegador. O axe-core vem do próprio site e roda ali.
- **Certificado conferido no servidor**: o código `CF-BAT-…` exige as 36 missões e o projeto final (mínimo 37).
- **Métricas anônimas**: só eventos, nunca o que a pessoa digita. Dá para desligar; Do Not Track e Global Privacy Control são respeitados.
- **Content Security Policy** em todas as páginas, sem script ou estilo inline.
- **Biblioteca de login versionada** e conferida por SHA-256 no CI.
- **CI só de leitura**, com o teste de segurança comum da Code Fauna.
