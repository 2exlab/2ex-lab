# DECISIONS — Registro de decisões do 2ex-lab

Este arquivo registra decisões duradouras e sua justificativa. Não substitui a inspeção do estado atual do código.

## Decisões vigentes

### D-001 — Investimento financeiro zero
- **Decisão:** operar com orçamento financeiro de R$ 0 até autorização expressa do fundador.
- **Justificativa:** restrição estrutural do projeto.
- **Consequência:** não ativar serviços pagos, APIs com cobrança, faturamento ou ferramentas que exijam cartão.
- **Referência:** `docs/zero-cost-policy.md`.

### D-002 — Revisão humana obrigatória
- **Decisão:** conteúdo científico preparado com auxílio de IA só pode ser publicado após verificação das fontes, revisão editorial e aprovação humana.
- **Justificativa:** preservar rigor científico, responsabilidade editorial e confiança.
- **Referência:** README.md e políticas editoriais.

### D-003 — Ciência como eixo editorial (substituída)
- **Estado:** substituída pela D-008 em 2026-12-03.
- **Decisão histórica:** priorizar pesquisas, artigos acadêmicos e descobertas sobre 2e e neurodivergências; IA e tecnologias assistivas entram como suporte contextual.
- **Justificativa histórica:** manter identidade e autoridade temática do 2ex-lab.
- **Nota:** a ciência permanece como fundamento metodológico na D-008, mas tecnologia, UX e acessibilidade passam a ser frentes editoriais explícitas.

### D-004 — Arquitetura simples e estática
- **Decisão:** preservar a arquitetura documentada baseada em Astro, Markdown/MDX, GitHub Pages e GitHub Actions, salvo necessidade técnica demonstrável.
- **Justificativa:** reduzir custo, manutenção e dependências.
- **Nota:** confirmar implementação real antes de mudanças.

### D-005 — Player de áudio em pausa
- **Decisão histórica:** o fundador pediu a remoção do player de áudio e adiamento do recurso até existir alternativa gratuita, simples e de qualidade.
- **Condição:** não reintroduzir sem nova decisão e testes.
- **Verificação:** confirmar o estado atual do site antes de qualquer alteração.

### D-006 — Apoio via Pix em avaliação
- **Decisão histórica/intenção:** avaliar QR Code Pix como substituto do Buy Me a Coffee.
- **Condição:** confirmar artefato, implementação, exibição em dispositivos móveis e aprovação antes de publicar.
- **Verificação:** não assumir que a integração está concluída.

### D-007 — Documentação operacional para agentes
- **Decisão:** manter um protocolo mestre e arquivos de contexto, decisões, tarefas e alterações no repositório.
- **Justificativa:** facilitar continuidade entre sessões e ferramentas, reduzir repetição e preservar decisões.
- **Implementação inicial:** branch `chore/agent-operating-system`; integrar à branch principal somente após revisão/validação.

### D-008 — Ciência, tecnologia e neurodiversidade: posicionamento editorial ampliado
- **Estado:** aprovada pelo fundador e integrada à `main` em 2026-12-03 pelo PR #34 (squash commit `896ebdcc800c0245274510f23d5e6104d01c04f3`). Build do PR #34 e build/deploy da `main` concluíram com sucesso.
- **Decisão:** posicionar o 2ex-lab na interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, mantendo 2e e demais neurodivergências como foco temático.
- **Fundamento:** a ciência e a qualidade das evidências continuam sendo a base de toda afirmação; tecnologia, UX, acessibilidade e interação humano-computador são frentes de investigação e aplicação, não apenas temas periféricos.
- **Frentes:** pesquisa científica; UX e design inclusivo; tecnologias assistivas e ferramentas digitais; IA aplicada de forma contextual; investigação de usabilidade, acessibilidade, privacidade, segurança, custo, eficácia técnica e impacto funcional.
- **Limites:** o projeto não diagnostica, avalia clinicamente indivíduos, prescreve ou trata, nem substitui profissionais habilitados. Não afirma eficácia clínica sem evidência apropriada. Deve distinguir utilidade percebida, usabilidade, eficácia técnica, impacto funcional e eficácia clínica.
- **Experiência humana:** relatos e participação de pessoas neurodivergentes ajudam a formular perguntas e avaliar contexto, mas não substituem evidências científicas.
- **Princípio orientador:** “A ciência fundamenta. A tecnologia possibilita. A experiência humana orienta.”
- **Consequência:** atualizar MASTER_PROMPT, AGENTS, PROJECT_CONTEXT e políticas editoriais; não alterar automaticamente categorias, identidade visual, artigos ou páginas públicas nesta etapa.

## Como registrar novas decisões

Adicione identificador sequencial, data, estado (proposta, aprovada, substituída), decisão, justificativa, consequências e links para alterações relacionadas. Não reescreva silenciosamente decisões históricas; registre quando forem substituídas.


### D-009 — Segurança proporcional à arquitetura estática
- **Estado:** aprovada para implementação incremental em 2026-12-03; configurações globais do GitHub ainda precisam de confirmação na interface da conta e do repositório.
- **Decisão:** adotar defesa em camadas usando primeiro os recursos nativos gratuitos do GitHub, controles mínimos no GitHub Actions, atualização de dependências e canal privado de comunicação de vulnerabilidades.
- **Escopo atual:** o site é estático e não possui autenticação, comentários, formulários públicos ou upload. Portanto, antivírus tradicional no frontend e antispam/CAPTCHA não são controles aplicáveis neste momento.
- **Dependências npm:** não habilitar atualizações automatizadas npm nem auditoria de dependências no CI até gerar e validar um `package-lock.json` genuíno e reproduzível. Não fabricar lockfile.
- **GitHub Actions:** iniciar Dependabot para o ecossistema `github-actions`; manter permissões mínimas por workflow e avaliar CodeQL sem duplicar configuração automática já habilitada pela interface.
- **Hospedagem:** manter GitHub Pages e HTTPS. Não adicionar serviços externos, proxy, WAF ou hospedagem alternativa sem autorização expressa. Não presumir que arquivos `_headers` funcionem no GitHub Pages.
- **Antispam e análise de arquivos:** reavaliar quando forem introduzidos formulários, comentários, cadastro ou upload público.
- **Privacidade:** receber relatos de vulnerabilidade pelo contato institucional, sem publicar detalhes sensíveis antes de análise e correção coordenada.


### D-010 — Produção audiovisual como frente editorial própria
- **Estado:** aprovada pelo fundador para registro operacional em 2026-12-03.
- **Decisão:** tratar audiovisual como frente editorial própria do 2ex-lab, integrada à D-008 e ao fluxo multiplataforma, com rigor científico equivalente ao conteúdo escrito e contribuição narrativa/visual específica.
- **Critérios:** pergunta central, público, pilar editorial, promessa honesta, dossiê científico verificado, narrativa autoral, formato escolhido conforme a pauta, identidade visual consistente e acessibilidade desde o roteiro.
- **Ferramentas:** IA e NotebookLM são auxiliares opcionais, nunca autoridade científica nem substitutos de checagem/revisão. Manter investimento zero e verificar limites, privacidade, exportação e risco de cobrança.
- **Revisão/publicação:** cada peça (roteiro, áudio, vídeo, Short, thumbnail, descrição e legendas) exige revisão humana apropriada. Nenhuma publicação ou programação sem autorização explícita do fundador.
- **Sequenciamento:** validar um episódio principal antes de escalar Shorts, podcast/Spotify ou novas plataformas. A pauta do primeiro episódio será escolhida após triagem e pesquisa, não presumida a partir de listas históricas.
- **Referência normativa:** `docs/audiovisual-editorial.md` e `docs/editorial-multiformat-pipeline.md`.
