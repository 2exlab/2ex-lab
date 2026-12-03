## 2026-12-03 — Baseline de segurança do repositório (D-009)
- Preparada branch `security/github-native-baseline-2026-12-03` a partir de `main`.
- Adicionados SECURITY.md e configuração semanal do Dependabot para GitHub Actions (limite de três PRs abertos).
- Dependabot npm, `npm audit` e `npm ci` permanecem adiados: a `main` não contém package-lock.json; não será criado lockfile artificial.
- Nenhuma configuração da conta GitHub foi alterada pelo agente; estado de recursos globais e do repositório permanece pendente de confirmação.
- Nenhuma alteração no site, deploy, hospedagem ou serviço externo foi realizada nesta etapa.
- PR e validação automatizada ainda pendentes.

# CHANGELOG — Operação do projeto

## 2026-12-03 — Posicionamento editorial ampliado (D-008)
- O fundador aprovou ampliar o posicionamento para a interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, mantendo 2e e neurodivergências como foco.
- Ciência permanece como fundamento metodológico; tecnologia, UX e acessibilidade passam a ser frentes editoriais e de investigação.
- Limites clínicos explícitos: sem diagnóstico, avaliação clínica individual, prescrição ou tratamento; não declarar eficácia clínica sem evidência apropriada.
- Implementação documental isolada no PR #34, branch `docs/editorial-positioning-2026-12-03`.
- Revisão técnica interna realizada; missão e hierarquia do protocolo mestre refinadas para consistência.
- Revisão humana do fundador e autorização para integração permanecem pendentes. Nenhuma alteração do site, artigo, categoria ou publicação em produção está incluída nesta etapa.

## 2026-12-02 — Privacidade do contato institucional
- Removido o endereço de e-mail pessoal da página Sobre; o único contato público exibido é 2exlab.br@gmail.com.
- Alteração isolada em `src/pages/sobre/index.astro`; apresentação editorial, Pix e demais conteúdos preservados.
- Implementação em branch `fix/email-contato-publico`, aguardando validação automatizada e revisão antes da integração.

Este arquivo registra mudanças relevantes de processo, arquitetura e documentação. Mudanças de código do site devem continuar seguindo o histórico de commits.

## 2026-12-02 — Sistema operacional de agentes integrado
- Criados MASTER_PROMPT.md e AGENTS.md.
- Criados PROJECT_CONTEXT.md, DECISIONS.md, TASKS.md e CHANGELOG.md.
- PR #29 integrado à main no commit `7362dd52c0504e9ba46dfa13ae2b4f7f65dacd29`.
- Build e deploy de GitHub Pages no push da main concluíram com sucesso.

## 2026-12-02 — Auditoria UX, acessibilidade e integridade editorial
- Inspecionados layout compartilhado, páginas editoriais, navegação, SEO técnico e workflows.
- Calculados contrastes das paletas claro, preto e sépia; todos os pares de texto excedem WCAG AA.
- Conferidos o payload Pix copiado e o CRC16 (checksum `1A9E`).
- Conferidos títulos, DOIs e tipos editoriais das fontes centrais dos dez artigos publicados e referências adicionais; resultados e limites registrados em `docs/ux-audit-2026-12-02.md`.
- Confirmada a presença dos metadados de revisão humana nos dez artigos; isso não substitui revisão crítica do texto integral.
- Build e validador automatizado do site no PR #30 concluíram com sucesso.
- Permanecem pendentes apenas testes físicos do site/QR, decisão do editor sobre e-mail pessoal público e consulta direta à cobertura de indexação.
- Removido `.github/workflows/preview.yml`, que apenas gerava artefatos de preview de PR; o workflow `build.yml` permanece executando testes e build.
- Nenhuma alteração de CSS, conteúdo publicado ou configuração de produção foi feita nesta auditoria.
