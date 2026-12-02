# TASKS — Quadro operacional do 2ex-lab

**Regra:** status deve refletir evidência atual. Não marcar como concluído apenas porque foi discutido ou planejado.

## Próximas ações

### P0 — Sistema de instruções e continuidade
- [x] Criar MASTER_PROMPT.md e AGENTS.md.
- [x] Criar PROJECT_CONTEXT.md, DECISIONS.md, TASKS.md e CHANGELOG.md.
- [x] Abrir PR, validar build/preview e integrar à branch principal.
- [x] Confirmar os seis arquivos na branch main.
- [x] Confirmar build e deploy de GitHub Pages no commit de integração.

### P1 — Auditoria UX, acessibilidade e produto
- [x] Inspecionar estrutura do repositório, layout compartilhado, homepage, páginas editoriais e workflows.
- [x] Registrar linha de base técnica e achados em docs/ux-audit-2026-12-02.md.
- [ ] Testar visualmente em Android/iOS e desktop: cabeçalho, navegação, largura, links e leitura.
- [ ] Testar temas, escala de texto e espaçamento em navegadores reais.
- [ ] Conferir QR Pix: decodificar QR e comparar com o payload copiado; testar leitura em celular.
- [ ] Decidir se biografia e contato pessoal na página Sobre devem permanecer públicos.
- [ ] Corrigir somente defeitos reproduzíveis, em PR com preview.
- [ ] Revisar categorias, tags, busca e páginas institucionais em navegador.

### P1 — Integridade editorial e científica
- [x] Confirmar que os dez artigos publicados possuem metadados de revisão humana e citações declaradas.
- [ ] Verificar individualmente DOI, título, autores, método, resultados e limitações de cada referência.
- [ ] Confirmar distinção editorial entre estudo revisado por pares, preprint e outras fontes.
- [ ] Conferir que pautas derivadas de tendências não são apresentadas como evidência científica consolidada.

### P1 — SEO e indexação
- [x] Confirmar no código canonical, metadados sociais, robots, sitemap e RSS.
- [ ] Verificar URLs públicas, sitemap e canonical no navegador.
- [ ] Conferir erros e cobertura no Google Search Console e Bing Webmaster Tools.

### P2 — Automação e distribuição
- [ ] Mapear workflows, gatilhos, permissões, limites e riscos de custo.
- [ ] Verificar descoberta de literatura aberta e limites das fontes utilizadas.
- [ ] Definir pipeline de preparação sem publicação científica automática não aprovada.
- [ ] Avaliar reaproveitamento para YouTube/NotebookLM sem dependências pagas.

### P2 — Sustentabilidade
- [ ] Confirmar experiência móvel e transparência do apoio Pix.
- [ ] Manter monetização discreta, transparente e subordinada à missão científica.

## Bloqueios e dependências

- Qualquer mudança com custo depende de autorização expressa.
- Publicação de conteúdo científico depende de revisão e aprovação humana.
- Alterações de produção devem ocorrer por PR, build/preview aprovado e escopo autorizado.
- Decisões de privacidade e exposição de dados pessoais exigem aprovação do fundador.
- Testes reais em dispositivos precisam ser distinguidos de inspeção estática do código.

## Atualização

Ao iniciar uma tarefa, atualize seu status com base em evidência. Ao concluir, registre o resultado e o link/commit correspondente. Mantenha este quadro curto, sem duplicar o histórico detalhado do CHANGELOG.md.
