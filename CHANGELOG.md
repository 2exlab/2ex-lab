## 2026-12-04 — Nota curta de descoberta científica preparada
- Criada `data/editorial-packages/nota-de-pesquisa-2e.md` como opção de atualização pública cautelosa, sem apresentar resultados numéricos ou recomendação de limiar.
- A nota explicita o que a pesquisa investigou, a composição geral dos grupos e as limitações, além de informar a inconsistência editorial ainda sob análise.
- Está pronta apenas para revisão humana final; não foi publicada nem autorizada para publicação.

## 2026-12-04 — Leitura da fonte 2e e síntese preliminar concluídas (Fase E parcial)
- A página integral da publicação de Lesecq et al. (2026), DOI 10.1002/dys.70050, foi consultada; métodos, resultados, discussão, limitações, conclusão, ética, financiamento e conflitos foram examinados.
- O dossiê e o pacote foram atualizados com síntese autoral e resultados da amostra, sem copiar abstracts/resumos, texto integral, tabelas ou figuras.
- Identificada uma inconsistência editorial relevante: a Tabela 4 e o texto corrido apresentam valores de especificidade diferentes; também há diferença entre os limiares CART da tabela e a formulação de limiar na conclusão. O material suplementar ainda precisa ser analisado e a divergência resolvida antes de publicar.
- Rascunho avançado criado com ressalvas explícitas; não é publicável ainda. Não há conclusão sobre um novo ponto de corte nem recomendação diagnóstica.
- Limitações registradas: amostra modesta, recrutamento e instrumentos heterogêneos, compreensão leitora não avaliada, possível viés socioeconômico e generalização linguística limitada.
- D-014 preservada; acesso aberto não foi confundido com licença. Licença específica continua não verificada. Dados individuais não estão publicamente disponíveis segundo a declaração da publicação.
- Fase E permanece parcial: executar workflow automatizado, analisar material suplementar, resolver inconsistências, fazer revisão humana e obter aprovação explícita antes de qualquer publicação.

## 2026-12-04 — Primeira pauta 2e preparada para revisão (Fase E parcial)
- Selecionado o estudo de Lesecq et al. (2026), DOI 10.1002/dys.70050, diretamente relacionado à identificação de transtornos específicos de aprendizagem em crianças com altas habilidades e dupla excepcionalidade.
- Como a primeira publicação online ocorreu em 15/10/2026, fora da janela automatizada de 30 dias, foi incluído um backfill editorial manual de metadados no inbox (PR #53), com DOI/PMID/PMCID, links e proveniência.
- Preparados dossiê metadata-only, pacote compartilhado artigo/vídeo e rascunho preliminar não publicável enquanto a leitura integral e avaliação crítica estiverem pendentes.
- D-014 preservada: nenhum abstract/resumo ou texto integral foi copiado; acesso aberto não foi confundido com licença, que permanece não verificada.
- Status de retratação, métodos, amostra, resultados, limitações, financiamento, conflitos e conclusão científica permanecem pendentes de verificação na publicação original.
- Nenhuma página pública foi alterada; nenhum conteúdo foi publicado ou agendado. PR #53 está em draft e usa a branch de inbox do PR #52 como base.
- A execução do workflow de Actions ainda não foi disparada pela integração; a preparação dos arquivos foi feita diretamente seguindo o contrato documentado dos geradores. Fase E permanece parcial.

## 2026-12-04 — Fases C/D: dossiês enriquecidos e pacote editorial integrado
- Integradas pelo PR #50 (squash commit `c3af424c35a8e73e2eaf50d7628b0f61a7f2a08f`) sobre a `main`, após aprovação dos testes científicos e do build do site.
- Dossiês agora apresentam identificadores DOI/PMID/PMCID/OpenAlex, bases de origem, proveniência, estado de acesso/licença e conflitos bibliográficos; campos de leitura, métodos, resultados e limitações continuam reservados à consulta da publicação original.
- Criado gerador de pacote Markdown único por pauta, reutilizável por artigo e vídeo, com seleção editorial explícita, matriz de afirmações rastreáveis e portões separados de revisão humana.
- O workflow manual cria PR interno; preserva dossiês/pacotes já editados e não altera a coleção pública Astro, não publica e não agenda.
- D-014 preservada: somente metadados, links e licenças verificadas; nenhum abstract/resumo ou texto integral de terceiros é copiado. Sem custo ou dependências novas.
- CI científico: 7 novos testes editoriais mais a suíte existente aprovados em [execução #47247586280](https://github.com/2exlab/2exlab.github.io/actions/runs/47247586280); build aprovado em [execução #47247586516](https://github.com/2exlab/2exlab.github.io/actions/runs/47247586516).
- A validação operacional de uma pauta real permanece pendente porque `data/discovery/inbox.json` ainda não existe na `main`; requer executar a descoberta, selecionar fontes e conferir o pacote com revisão humana.

## 2026-12-04 — Fase A integrada à main
- Integrada pelo PR #46 no commit `f72308e5e25d838e2abb2ece9fadeeee060577d0`, diretamente sobre a `main` e sem duplicar a arquitetura/D-014.
- CI de contrato científico aprovado (14 testes em Python 3.12) e build do site aprovado no PR #46.
- Normalização, deduplicação conservadora, remoção preventiva de conteúdo protegido e preservação de decisões editoriais passam a fazer parte da base principal.

## 2026-12-04 — Fase B: adaptadores PubMed e Europe PMC validados e ativados
- Implementados adaptadores PubMed (ESearch + ESummary, sem EFetch) e Europe PMC REST em `resultType=lite` (nunca `core`), sem dependências externas.
- Integração com OpenAlex/Crossref e deduplicação da Fase A; timeout, retry/backoff, cache em memória por URL, lotes limitados, throttling conservador e avisos independentes.
- Testes offline cobrem respostas simuladas, resultados vazios, falhas, payloads inválidos, cache, retry HTTP, datas e reconciliação de identificadores.
- Integrado à `main` pelo PR #49 (merge commit `abb0e6b3ad85816961fef1a4b6a9ac767faa2b19`); 27 testes offline e build do site aprovados.
- Smoke test real aprovado em [execução #47245540324](https://github.com/2exlab/2exlab.github.io/actions/runs/47245540324): 2 registros PubMed + 2 Europe PMC; 4 após deduplicação; nenhum abstract/texto integral, nenhuma licença não verificada e zero registros persistidos.
- Após a validação real, `additional_providers_enabled` foi alterado para `true`. A descoberta agendada passa a consultar os dois provedores, sob limites conservadores e com falha isolada.
- Nenhuma publicação, dependência, chave, cobrança ou alteração de conteúdo Astro.

## 2026-12-04 — Fase B: registro intermediário da implementação (etapa histórica, superada pela validação e ativação acima)
- Criado módulo `scripts/research_adapters.py` com consultas PubMed via ESearch/ESummary e Europe PMC via REST `resultType=lite`; nenhum EFetch ou resposta `core` é utilizado.
- Mapeamento limitado a metadados bibliográficos, identificadores, links, proveniência e indicador OA; licença não é inferida e nenhum abstract/texto integral é encaminhado.
- Integrados os adaptadores ao fluxo existente OpenAlex/Crossref com deduplicação pelo contrato da Fase A, avisos por provedor e proteção do inbox quando todos os provedores de descoberta falham.
- Adicionados testes simulados para respostas, ausência de resultados, falhas de provedor, cache e reconciliação PubMed/Europe PMC. CI e consulta real controlada ainda pendentes.
- Implementação em branch `feat/pubmed-europepmc-adapters`; sem publicação, dependências, segredos ou custos novos.

## 2026-12-04 — Fase A da integração científica implementada em branch isolada
- Criado `scripts/research_records.py`: normalização de DOI/PMID/PMCID/OpenAlex ID, proveniência, fontes, estado de acesso/licença e deduplicação conservadora.
- A normalização remove campos de abstracts/resumos e texto integral recursivamente; flags de acesso aberto não inferem licença.
- Deduplicação usa identificadores como chaves prioritárias; fallback por título/ano exige sobreposição de autores e não pode contradizer identificadores existentes.
- Estado editorial humano, notas e proveniência são preservados; conflitos bibliográficos são registrados em vez de sobrescritos silenciosamente.
- Suíte ampliada para 14 testes offline e workflow CI dedicado, sem dependências externas ou consultas a APIs.
- CI aprovado: 14 testes em Python 3.12 na execução [#47243598657](https://github.com/2exlab/2exlab.github.io/actions/runs/47243598657), commit de código `d132c36`. Ainda não conectado aos adaptadores existentes nem publicado.

## 2026-12-03 — Aprovação da política conservadora de conteúdo científico (D-014)
- O fundador aprovou armazenar apenas metadados bibliográficos, identificadores, links e informações de acesso/licença quando verificadas.
- Fica vedado copiar, armazenar ou republicar abstracts/resumos de terceiros e textos integrais; acesso aberto/gratuito não equivale a licença de reprodução.
- Sínteses originais do 2ex-lab continuam permitidas após leitura e verificação humana, com atribuição e links rastreáveis.
- A decisão foi registrada em `DECISIONS.md`; o plano D-011 e as tarefas P0 foram atualizados no PR #44.
- Próxima etapa técnica: Fase A em branch isolada, com testes offline de contrato, normalização e deduplicação; sem publicação ou alteração direta da produção.

## 2026-12-03 — Proposta técnica para evolução da esteira científica (D-011)
- Preparada proposta documental em `docs/scientific-dossier-pipeline-plan.md`, baseada na inspeção dos adaptadores OpenAlex/Crossref, do workflow de descoberta e do gerador atual de dossiês.
- Define fases para normalização/proveniência, integração complementar de PubMed e Europe PMC, deduplicação, dossiê enriquecido e pacote editorial único por pauta/episódio.
- Registra a divergência sobre abstracts/textos integrais e recomenda, provisoriamente, metadados, links e licenças verificadas sem copiar conteúdo até decisão explícita do fundador.
- PR #44 aberto para revisão. Proposta não altera código, workflows, conteúdo público ou política editorial; implementação permanece pendente.

## 2026-12-03 — Auditoria da automação científica e correções A–C (D-011)
- Consolidado o estado da esteira existente: descoberta primária via OpenAlex, enriquecimento/corroboração via Crossref, seleção editorial e geração de dossiês; não foram duplicados componentes.
- Correções A–C integradas pelo PR #42 (merge commit `23672f525b5b8891b07a68bf8d9fe57ca753e669`): isolamento de falhas OpenAlex por tópico, correção do User-Agent para o repositório oficial e seleção opcional de estudos por DOI no workflow manual.
- O build da main (#310) e o deploy do GitHub Pages (#90) associados ao commit de integração concluíram com sucesso. Isso valida o pipeline de build/deploy, não uma execução real de descoberta com APIs externas.
- A auditoria de 03/12 foi baseada no snapshot do repositório e em testes locais simulados/estáticos; não incluiu instalação de dependências, build local nem consulta real às APIs. A cobertura PubMed/Europe PMC e o pacote único por episódio permanecem pendentes; a política sobre inclusão de abstracts/textos integrais requer decisão do fundador.
- Nenhum conteúdo científico foi publicado. Achados adicionais da auditoria permanecem fora do escopo e não foram alterados.

## 2026-12-03 — Pacote de produção NotebookLM do Episódio 01
- Criado docs/notebooklm-ep01-source-pack.md com quatro revisões científicas, limites de evidência, síntese, roteiro falado inicial, direção de arte e prompt de Video Overview.
- Os percentuais 60% e 7% foram enquadrados como proporções de estudos na revisão de Maki et al. (2026), não como prevalência de pessoas 2e.
- O pacote é material de preparação; a importação no NotebookLM, geração, revisão humana e aprovação de publicação permanecem pendentes.
- Nenhum vídeo foi gerado ou publicado nesta etapa.

## 2026-12-03 — Direção de arte e continuidade do Episódio 01 (D-013)
- Registrada a imagem-mestra enviada pelo fundador como referência de continuidade visual para audiovisual do 2ex-lab.
- Formalizado baseline: azul-marinho profundo, azul-petróleo e âmbar; estética editorial científica minimalista e sofisticada; tipografia legível, composição arejada e infográficos verificáveis.
- Acrescentadas regras para manter consistência de contornos, formas, textura, proporções, tom e acessibilidade entre cenas.
- Criado pacote de produção do Episódio 01 com o estado conhecido da versão de trabalho e a correção pendente de B-roll no trecho aproximado 01:01–01:13.
- Não foram alterados arquivos públicos do site, não foi feita publicação e não foi agendado conteúdo.

## 2026-12-03 — Requisito inegociável: esteira científica → NotebookLM (D-011)
- O fundador reafirmou o fluxo previamente acordado: descoberta em Crossref/OpenAlex/PubMed/Europe PMC, seleção/deduplicação, dossiê científico, roteiro/prompt/fontes/direção visual e pacote de link único para NotebookLM.
- A prioridade é implementar primeiro a esteira compartilhada de descoberta científica e geração de dossiês, reutilizável em artigos e vídeos.
- A inclusão direta no NotebookLM só poderá usar API oficial, gratuita e autorizada; até lá, um único pacote/link para importação manual é o limite operacional aceitável para a conta pessoal.
- Requisito de menor fricção para o fundador; sem serviços pagos, integrações não oficiais ou publicação automática. Revisão humana e autorização de publicação permanecem obrigatórias.

## 2026-12-03 — Diretriz editorial audiovisual (D-010)
- Registrada a produção audiovisual como frente editorial própria, integrada ao posicionamento D-008.
- Criado `docs/audiovisual-editorial.md` com critérios de pauta, pesquisa, narrativa, linguagem visual, acessibilidade, ferramentas, custo zero, revisão humana e distribuição.
- Alinhados MASTER_PROMPT, AGENTS, PROJECT_CONTEXT, DECISIONS, TASKS e o fluxo editorial multiplataforma.
- Formato e duração deixam de ser presumidos: NotebookLM/Video Overview é opção auxiliar, não padrão obrigatório.
- Primeiro ciclo valida um episódio principal antes de ampliar para Shorts, podcast/Spotify ou outras plataformas. Nenhuma publicação sem autorização explícita.
- Alterações documentais propostas em branch isolada; integração depende de revisão e validação.

# CHANGELOG — Operação do projeto

## 2026-12-03 — Baseline de segurança do repositório (D-009)
- Preparada branch `security/github-native-baseline-2026-12-03` a partir de `main`.
- Adicionado `SECURITY.md` com canal privado de relato pelo contato institucional.
- Configurado Dependabot semanal para GitHub Actions, com limite de três PRs abertos.
- Dependabot npm, `npm audit` e `npm ci` permanecem adiados: não há `package-lock.json` genuíno validado.
- Nenhuma configuração da conta GitHub foi alterada pelo agente; o estado dos recursos globais e específicos do repositório ainda precisa de confirmação.
- Nenhuma alteração no site, conteúdo editorial, hospedagem ou serviço externo foi realizada.
- PR #36: build do workflow #294 concluído com sucesso; integração registrada após validação final.

## 2026-12-03 — Posicionamento editorial ampliado (D-008)
- O fundador aprovou ampliar o posicionamento para a interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, mantendo 2e e neurodivergências como foco.
- Ciência permanece como fundamento metodológico; tecnologia, UX e acessibilidade passam a ser frentes editoriais e de investigação.
- Limites clínicos explícitos: sem diagnóstico, avaliação clínica individual, prescrição ou tratamento; não declarar eficácia clínica sem evidência apropriada.
- Implementação documental no PR #34, branch `docs/editorial-positioning-2026-12-03`, integrada à `main` em 2026-12-03 pelo squash commit `896ebdcc800c0245274510f23d5e6104d01c04f3`.
- Build do PR #34 (workflow #291) e build/deploy da `main` (workflows #292 e #86) concluíram com sucesso.
- Nenhuma alteração de código do site, artigo, categoria, página pública ou conteúdo editorial foi incluída nessa integração.

## 2026-12-02 — Privacidade do contato institucional
- Removido o endereço de e-mail pessoal da página Sobre; o único contato público exibido é 2exlab.br@gmail.com.
- Alteração isolada em `src/pages/sobre/index.astro`; apresentação editorial, Pix e demais conteúdos preservados.
- Implementação em branch `fix/email-contato-publico`; verificar o estado atual antes de qualquer nova alteração.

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
- Removido `.github/workflows/preview.yml`, que apenas gerava artefatos de preview de PR; o workflow `build.yml` permanece executando testes e build.
- Nenhuma alteração de CSS, conteúdo publicado ou configuração de produção foi feita nesta auditoria.

## 2026-12-03 — Diretriz permanente ciência ↔ tecnologia e perspectiva profissional (D-012)

- O fundador definiu como inegociável estabelecer paralelos entre ciência e tecnologia em todo o 2ex-lab quando pertinentes, com foco em acessibilidade, UX, tecnologias assistivas, ferramentas digitais e IA como suporte.
- Recomendações devem ser contextuais, discretas e não invasivas; explicitar evidências, limites, riscos, privacidade, custo e alternativas não digitais.
- A experiência profissional do fundador em UX, gestão de sistemas e tecnologia poderá aparecer como perspectiva aplicada, claramente distinta de evidência científica e autoridade clínica.
- Registrada em MASTER_PROMPT, AGENTS, PROJECT_CONTEXT, DECISIONS, TASKS e fluxo editorial. Nenhuma publicação ou alteração pública foi autorizada por esta decisão.

## 2026-12-04 — Fase A da esteira científica implementada e validada

- Implementado `scripts/research_records.py`: normalização de DOI, PMID, PMCID e OpenAlex ID; deduplicação por identificadores; fallback cauteloso por título/ano com autores em comum e sem conflito de identificadores.
- Remoção recursiva dos campos conhecidos de abstracts/resumos e texto integral; flags de Open Access não geram licença. Licença e URL só são mantidas quando a verificação é explicitamente verdadeira.
- Preservação de estado editorial humano, notas, proveniência, fontes e conflitos bibliográficos; ordenação determinística de bases de dados.
- Endurecidos formatos de entrada para identificadores, autores e tópicos; registrados conflitos entre licenças verificadas.
- Suíte ampliada para 14 testes offline. GitHub Actions aprovou todos os 14 testes em Python 3.12 na execução [#47243598657](https://github.com/2exlab/2exlab.github.io/actions/runs/47243598657), commit de código testado `d132c36ddb2edc3f36c76af4b5d8cdba3471c4c0`.
- PR #45 permanece aberto e baseado na branch documental do PR #44. Nenhuma integração à `main`, alteração no site, deploy, consulta externa ou publicação foi realizada. Próxima etapa: integrar PR #44, atualizar a base do PR #45 para `main` e revisar o diff final antes de integrar a Fase A.


## 2026-12-03 — Primeira nota de pesquisa 2e preparada em revisão editorial
- Criado o candidato `src/content/pesquisas/altas-habilidades-dificuldades-aprendizagem-2e.md` sobre Lesecq et al. (2026), DOI 10.1002/dys.70050, em PR #54 separado e baseado na `main`; PR #53 permanece dedicado aos dossiês e metadados internos.
- A nota contextualiza a publicação com a revisão narrativa sistemática de Kranz, Serry e Snow (2024), DOI 10.1002/dys.1763.
- O texto público candidato omite os percentuais e pontos de corte controversos; registra as divergências da publicação e não oferece orientação diagnóstica.
- Metadados Astro permanecem em `editorialStatus: in-review`; a rota de produção só gera páginas para `published`. Nenhuma página pública, preview público ou deploy foi criado.
- D-014 preservada: síntese autoral, atribuição e links; nenhum abstract/resumo, texto integral, tabela ou figura foi reproduzido. A licença específica de 2026 continua não verificada.
- O suplemento DOCX está identificado no PubMed Central, mas não foi possível acessar seu conteúdo nesta etapa. A revisão humana e a aprovação do fundador permanecem pendentes.
- A integração por GitHub Contents API não gerou execução de Actions associada ao novo commit; build e CI ainda não foram verificados neste SHA.
