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

### D-003 — Ciência como eixo editorial
- **Decisão:** priorizar pesquisas, artigos acadêmicos e descobertas sobre 2e e neurodivergências. IA e tecnologias assistivas entram como suporte contextual.
- **Justificativa:** manter identidade e autoridade temática do 2ex-lab.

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

## Como registrar novas decisões

Adicione identificador sequencial, data, estado (proposta, aprovada, substituída), decisão, justificativa, consequências e links para alterações relacionadas. Não reescreva silenciosamente decisões históricas; registre quando forem substituídas.
