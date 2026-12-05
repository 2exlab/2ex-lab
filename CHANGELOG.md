## 2026-12-05 — Short 001 render validado no HyperFrames (#140)

- A execução [HyperFrames validation #140](https://github.com/2exlab/2exlab.github.io/actions/runs/47518464480) concluiu com sucesso no head do PR #63.
- A cadeia TTS Kokoro-82M pt-BR (`pf_dora`) → Whisper tiny/pt → alinhamento por palavra → HyperFrames check/snapshots → MP4 foi concluída; `langApplied=true` foi exigido pelo runner.
- Correspondência roteiro/transcrição: 91,6% (limite mínimo: 80%). HyperFrames reportou zero erros e zero avisos em lint, runtime, layout, motion, contraste, craft e áudio.
- MP4 validado por ffprobe: 1080×1920, 30 fps, 41,3 s, 2,8 MB. Render concluído; quatro snapshots gerados durante a validação.
- Build site #524 também concluiu com sucesso: [execução #47518464686](https://github.com/2exlab/2exlab.github.io/actions/runs/47518464686).
- O runner removeu o diretório temporário, incluindo o MP4, após a validação. Nenhum artefato/URL público foi criado; nenhum upload ao YouTube foi realizado.
- Consulta atual ao vidIQ confirmou o canal `@2exlab` ativo e `canPublish=true`. A conexão não equivale a upload concluído.
- Estado: renderização automatizada validada; transferência privada do MP4 para importação no vidIQ e envio privado ao YouTube continuam pendentes. Revisão humana do vídeo ainda não ocorreu.

## 2026-12-04 — Primeiro render com narração e alinhamento real

- HyperFrames validation #110 concluiu com sucesso a cadeia TTS → ASR → alinhamento → MP4.
- A TTS Kokoro gerou narração pt-BR local; Whisper tiny transcreveu 41,28 s de áudio e a correspondência entre roteiro e transcrição atingiu 91,6%, acima do limite de 80%.
- O render final foi MP4 1080×1920/30 fps, 41,3 s e 2,8 MB; HyperFrames reportou zero erros/avisos em lint, runtime, layout, movimento, contraste, craft e áudio.
- O runner confirmou as dimensões e apagou o projeto efêmero. Nenhum artefato foi enviado; não houve preview público, deploy, publicação ou agendamento.
- A execução #110 antecede a proteção adicional que exige `langApplied=true`; a execução #113 foi iniciada para validar também essa checagem de fonemização pt-BR.
- Resultado automatizado não substitui a avaliação auditiva da voz nem a revisão humana do vídeo e das legendas.

## 2026-12-04 — Narração e sincronização locais nativas do HyperFrames

- Confirmado no código oficial do HyperFrames CLI 0.10.15 que `tts` usa Kokoro-82M local e `transcribe` produz timestamps por palavra; não é necessário contratar ou integrar um provedor de voz externo.
- O runner do 2ex-lab agora prepara um ambiente Python isolado, gera a narração local com a voz feminina pt-BR `pf_dora` e velocidade inicial 0,95, transcreve localmente com Whisper tiny/pt e alinha as falas do roteiro às palavras reconhecidas.
- O alinhamento exige pelo menos 80% de correspondência; abaixo disso, interrompe o render em vez de produzir legendas potencialmente dessincronizadas. As legendas usam o texto autoral do roteiro, não o texto reconhecido pelo ASR.
- O runner aceita também uma gravação local como segundo argumento e automatiza transcrição/alinhamento do mesmo modo.
- A TTS nativa substitui como prioridade o candidato externo tiny-voca-ptbr-kokoro, evitando mais uma dependência de modelo/projeto.
- O workflow foi ampliado para executar testes offline e a cadeia TTS → ASR → alinhamento → render em runner efêmero, sem upload de artefatos, preview público ou publicação.
- Estado no momento do registro: código e documentação atualizados na branch do PR #63; validação ponta a ponta ainda pendente. A voz não foi ouvida/aprovada por revisão humana; não declarar Short pronto para publicação.

## 2026-12-04 — Brand Kit v2 incorporado à documentação audiovisual (D-018)
- Criado docs/brand-guidelines.md com os sete tokens de cor, nove estilos tipográficos, medidas relativas, componentes, logo e limites dos ativos informados pelo painel.
- Atualizados docs/design-system.md, docs/audiovisual-editorial.md, MASTER_PROMPT.md, AGENTS.md, PROJECT_CONTEXT.md, DECISIONS.md e TASKS.md para adotar o Brand Kit v2.
- Registrada D-018: o Brand Kit v2 substitui a paleta audiovisual azul-marinho/azul-petróleo/âmbar; D-015 continua definindo Shorts/HyperFrames e D-013 permanece apenas para critérios não cromáticos verificáveis e compatíveis.
- Atualizado o pacote do Short 001 para usar brand-light #EFCD92, Inter e os tokens oficiais.
- O dado canvas-0 · ink #111111 foi preservado sem interpretação por ambiguidade no texto do painel. O logo logo-dark.png foi registrado como referência declarada, sem afirmar que já esteja versionado no GitHub.
- Nenhuma alteração no CSS do site, deploy, renderização, upload ou publicação foi realizada.

# CHANGELOG — Operação do projeto

## 2026-12-04 — Shorts minimalistas com HyperFrames e estratégia SEO/GEO (D-015 a D-017)
- Registrado que Shorts são o formato audiovisual principal; documentários completos permanecem complementares.
- HyperFrames definido como centro de composição/produção audiovisual, aproveitando o fluxo já testado pelo fundador no Claude.
- Padrão de Shorts: fundo bege claro monocromático, textos com hierarquia tipográfica, narração e legendas sincronizadas de alta qualidade; minimalismo, legibilidade móvel e transições discretas. A descrição do fundador é a referência disponível; o vídeo não foi inspecionado diretamente.
- NotebookLM pausado: integrações existentes permanecem como histórico, sem execução nem remoção.
- Contexto OpenSEO do projeto preenchido; pesquisa inicial de keywords no Brasil/PT e análise de cinco SERPs móveis realizadas. Search Console conectado, sem consultas retornadas no período 2026-09-01 a 2026-12-01.
- Criado docs/seo-geo-strategy.md com métricas iniciais, limitações, SERPs, clusters e método de priorização. Nenhuma keyword foi salva e nenhum conteúdo publicado.
- Preparado o pacote inicial do Short 001 (“O que é dupla excepcionalidade?”), derivado de artigo já publicado, com roteiro, texto em tela, metadados YouTube, fontes e checklist. Ainda não renderizado, revisado ou publicado.
- Preservados investimento zero, sem Vercel, tempo fragmentado/assíncrono do fundador, revisão humana e autorização explícita para publicação.

## 2026-12-04 — Pacote audiovisual do estudo Lesecq e integração oficial com Gemini Notebook
- PR #55 integrado (`d7655b6`): pacote interno de pré-produção para o artigo já publicado sobre Lesecq et al. (2026), com roteiro falado, dossiê autoral, storyboard, direção visual D-013, SEO/GEO, descrição, tags, thumbnail e checklist de acessibilidade.
- PR #56 integrado (`d82f4ea`): gerador de pacotes passou a incluir estruturas próprias de YouTube (SEO/GEO, thumbnail, NotebookLM, direção visual e acessibilidade).
- PR #58 integrado (`5d2e2b6`): o gerador preserva conflitos bibliográficos; CI passou a executar toda a suíte offline. O teste de integração chama o ponto de entrada real do gerador com os metadados selecionados de Lesecq e confirma proveniência, links, licença não verificada, datas conflitantes e ausência de conteúdo protegido.
- PR #60 integrado (`264cd01`): sincronizador local para a API oficial Gemini Notebook, em Public Preview. Envia somente o pacote autoral e o artigo autoral do 2ex-lab; não ingere páginas Wiley/PubMed/PMC como fontes, preservando D-014.
- Validação no PR #60: 39 testes offline aprovados; `py_compile`, Astro/TypeScript, build e validação de páginas/links internos aprovados em [execução #47259879103](https://github.com/2exlab/2exlab.github.io/actions/runs/47259879103).
- A API Gemini Notebook é gratuita durante a Public Preview, mas exige conta Google pessoal, projeto Cloud e OAuth. A API ainda não gera Video Overview; essa etapa continua na interface.
- Estado: pacote de pré-produção pronto e integração de ingestão implementada; a primeira autenticação e sincronização no notebook pessoal ainda dependem do responsável. Nenhum vídeo foi gerado, publicado ou agendado. Sem custos, sem Vercel, sem tokens no GitHub Actions.
- PRs #57 e #59 foram encerrados como duplicados dos PRs consolidados #58 e #60.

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


## 2026-12-04 — Adaptador local HyperFrames para Shorts

- Adicionado scripts/build_hyperframes_short.py: transforma roteiro e tabela de telas do Short 001 em composição HTML HyperFrames 1080×1920, 30 fps, com transições tipográficas discretas, legendas SRT e manifesto de produção.
- Adicionados testes offline e docs/hyperframes-integration.md; o workflow Build site já executa a descoberta de testes em tests/.
- A narração é opcional e deve ser fornecida como arquivo local; sem áudio, o resultado é uma prévia visual silenciosa. O script não sintetiza voz, não usa APIs e não copia fontes científicas.
- A temporização de legendas é estimada e ainda exige sincronização humana. Inter local e renderização real do HyperFrames ainda não foram validados.
- Saída local em artifacts/hyperframes/ ignorada pelo Git. Sem dependência no Astro, custo, preview público, deploy, upload ou publicação.
- Implementação preparada na branch docs/hyperframes-shorts-seo-geo-2026-12-04; aguarda CI e validação real do render antes de ser considerada concluída.



## 2026-12-04 — Correção do mapeamento de falas no adaptador HyperFrames

- A primeira execução do CI revelou que o roteiro do Short 001 contém oito parágrafos falados e nove telas; o primeiro parser exigia correspondência 1:1 e falhava corretamente, sem produzir projeto.
- A tabela do storyboard agora registra explicitamente a coluna “Fala correspondente” para cada tela. As unidades 5 e 6 dividem, sem reescrever, as duas frases que estavam no mesmo parágrafo do roteiro.
- O adaptador compara o texto normalizado das falas mapeadas com o roteiro integral, preservando ordem e conteúdo; isso evita omissões/acréscimos e elimina inferências automáticas.
- Corrigidos escapes de regex no parser. Quatro testes locais do protótipo passaram; nova execução de CI do commit final ainda precisa ser confirmada.


## 2026-12-04 — Reconciliação documental D-015/D-016

- Alinhados docs/editorial-multiformat-pipeline.md, docs/scientific-dossier-pipeline-plan.md, docs/notebooklm-integration.md, PROJECT_CONTEXT.md, MASTER_PROMPT.md, AGENTS.md e TASKS.md ao estado vigente.
- HyperFrames passa a constar como caminho ativo de composição para Shorts; a esteira científica e o pacote editorial permanecem a fonte de pauta, evidência e proveniência.
- NotebookLM/Gemini Notebook continua documentado como implementação histórica, mas todas as instruções operacionais deixam explícito que OAuth, importação, sincronização e Video Overview estão pausados por D-016.
- O calendário deixa de impor quotas de publicação; o primeiro ciclo valida qualidade e esforço antes de definir cadência.
- Nenhuma integração, autenticação, publicação, deploy ou alteração pública foi executada nesta reconciliação.


## 2026-12-04 — Validação HyperFrames em CI sem artefato público

- Adicionado .github/workflows/hyperframes-validation.yml, acionado apenas por mudanças no adaptador, Short, Brand Kit ou por execução manual.
- Usa HyperFrames CLI 0.10.15 fixada, Node 22.23.4, FFmpeg e Chrome Headless Shell fixado pelo comando browser ensure.
- Executa doctor, lint, check, snapshot e render de um MP4 silencioso; verifica que o arquivo é 1080×1920 e o apaga ao final.
- HYPERFRAMES_NO_TELEMETRY=1 desativa telemetria de uso no runner.
- Nenhum MP4, screenshot ou artefato é enviado ao GitHub; não há preview público, deploy, upload ou publicação. Runners padrão de repositório público são gratuitos conforme documentação oficial do GitHub.


## 2026-12-04 — Correção do contrato HyperFrames e redução de dependências externas

- Conferido o contrato oficial de composição: o id do root, data-composition-id e a chave window.__timelines precisam coincidir. Corrigido o root de stage para short-001.
- Removidas as chamadas externas a Google Fonts e jsDelivr; Inter e GSAP são fornecidos pelo runtime HyperFrames.
- Testes offline atualizados para exigir o root correto e ausência de CDNs.
- CI agora valida explicitamente FFmpeg e FFprobe a partir do JSON do doctor, que por contrato sempre termina com exit code 0.
- Telemetria desativada no workflow por HYPERFRAMES_NO_TELEMETRY=1.
- A primeira execução de HyperFrames validation #12 ainda estava em andamento durante esta atualização; nova execução deve confirmar lint, check, snapshots e render.


## 2026-12-04 — Ajuste de escala tipográfica e safe area

- Aplicada a escala Brand Kit v2 ao quadro 1080 px: display 86 px (8% da largura) e body/body-small 22 px (2,03%).
- Ajustados line-height e tracking para os valores dos estilos display-hero/body.
- A assinatura foi elevada de bottom 7% para bottom 18%, evitando a faixa inferior ocupada pela interface de plataformas móveis.
- Testes offline agora verificam escala e posição da assinatura.
- CI verifica explicitamente safe area Shorts e fronteiras de transição.


## 2026-12-04 — Correção após lint oficial HyperFrames

- O lint oficial 0.10.15 identificou que GSAP precisa ser carregado explicitamente; foi reintroduzido um único script CDN com versão fixada 3.14.2. Inter continua fornecida pelo runtime, sem Google Fonts.
- O lint também recomendou subcomposições para cenas com conteúdo aninhado. O gerador agora cria compositions/scene-*.html, monta cada uma pelo host com data-composition-src e mantém timelines isoladas.
- Os testes foram ajustados para inspecionar o HTML da subcomposição, onde estilos e conteúdo ficam encapsulados.
- Uma execução intermediária falhou em dois asserts que ainda procuravam CSS/texto no index.html; a correção foi aplicada, mas o Build site precisa confirmar novamente.


## 2026-12-04 — Primeira renderização HyperFrames validada

- HyperFrames validation #30 concluiu com sucesso: doctor, lint, check de layout/contraste/safe areas/transições, snapshots e render.
- Renderizou um MP4 silencioso de 53,2 s; ffprobe confirmou 1080×1920 e duração de 53,2 s.
- O MP4 foi apagado no runner efêmero após a verificação. Nenhum vídeo ou screenshot foi enviado como artefato, preview ou publicação.
- Build site #416 passou com 43 testes, Astro diagnostics, build e checagem de páginas/links.
- Pendência restante: inspeção humana dos frames/vídeo em tela móvel, seguida de inclusão de narração real e sincronização fina das legendas. A validação automatizada não equivale a aprovação editorial.


## 2026-12-04 — Execução local em um comando

- Criado scripts/render_hyperframes_short.sh: verifica pré-requisitos, gera o projeto, instala/usa CLI e navegador fixados, executa doctor/lint/check/snapshot/render e valida MP4 1080×1920.
- Aceita narração local opcional como segundo argumento; não sintetiza voz.
- O MP4 permanece somente em artifacts/hyperframes/short-001/renders/, diretório ignorado pelo Git. Nenhum upload, share, preview público, deploy ou publicação.
- Telemetria HyperFrames é desativada; CLI 0.10.15 e GSAP 3.14.2 permanecem fixados.
- A sintaxe Bash é verificada no workflow HyperFrames validation.


## 2026-12-04 — CI e uso local unificados

- Simplificado .github/workflows/hyperframes-validation.yml para executar scripts/render_hyperframes_short.sh, o mesmo comando documentado para o fundador.
- Removida a duplicação de comandos HyperFrames entre CI e execução local; um único fluxo passa a ser a fonte operacional.
- O runner usa diretório temporário no CI, verifica o MP4 e apaga a pasta inteira; não há upload de artefatos ou preview público.


## 2026-12-04 — Endurecimento do runner e revisão de avisos

- Revisão do relatório HyperFrames validation #30 identificou avisos não bloqueantes: três elementos de texto abaixo do piso genérico de 28 px, pausas estáticas em telas tipográficas e ausência de áudio na prévia silenciosa. Esses pontos não foram ocultados; exigem avaliação humana contra a escala relativa normativa do Brand Kit v2 e o padrão minimalista D-015.
- Corrigido o teste de versão mínima do Python no runner local (o código anterior invertia o código de saída de `sys.exit`).
- Corrigida a verificação de FFmpeg no workflow para não gerar SIGPIPE sob `set -o pipefail`.
- Ajustada a documentação gerada para distinguir Inter (runtime HyperFrames) de GSAP 3.14.2 (CDN com versão fixada).
- Build site #432 passou após as correções anteriores. HyperFrames validation #46 foi iniciada antes das últimas correções e permanece em execução na revisão desta atualização; ainda não comprova o runner corrigido.
- NotebookLM continua pausado por D-016; as antigas tarefas de importação foram harmonizadas no quadro operacional.


## 2026-12-04 — Ajuste de legibilidade e validação HyperFrames

- O relatório anterior confirmou 17/17 amostras de contraste, sem erros de runtime ou lint; identificou três textos a 22 px abaixo do piso móvel de 28 px e pausas estáticas nas telas tipográficas.
- O template vertical agora usa 28 px para eyebrow, legenda e assinatura (adaptação de legibilidade ao mobile; o Brand Kit v2 original permanece intacto) e marca a permanência deliberada de cada tela com data-hold.
- Removido o comando lint redundante: o comando check oficial já executa o lint e as auditorias de runtime, layout, movimento e contraste. Isso reduz etapas e tempo sem perder cobertura.
- A prévia silenciosa continua intencional; não foi adicionada trilha ou áudio artificial apenas para satisfazer o verificador.
- A execução seguinte precisa confirmar a redução dos avisos; a revisão visual humana continua obrigatória.


## 2026-12-04 — Correção de safe areas do YouTube Shorts

- A inspeção do relatório detalhado de `check --safe-zone shorts` revelou avisos de sobreposição: assinatura na faixa inferior e títulos longos próximos da borda direita.
- Ajustadas as margens horizontais para 15% e a assinatura para 26% da borda inferior, sem marcar colisões como permitidas.
- Testes offline agora verificam esses limites, além do piso tipográfico de 28 px e dos holds intencionais.
- A próxima execução HyperFrames precisa confirmar que os avisos de safe area foram eliminados; revisão humana permanece necessária.


## 2026-12-04 — Ajuste de safe areas e diagnóstico persistente

- O relatório oficial mostrou que a assinatura invadia a safe area inferior e títulos longos se aproximavam da borda direita.
- Margens horizontais aumentadas para 15%; assinatura reposicionada para 26% da borda inferior. Nenhuma violação foi marcada como permitida.
- O runner local agora preserva `reports/doctor.json` e `reports/check.json` e imprime um resumo de erros/avisos por categoria, evitando apagar os diagnósticos junto com os temporários.
- A prévia de CI #56 validou o runner de um comando (53,2 s, 1080×1920), mas foi gerada antes dessas últimas correções de safe area. A validação do head mais recente segue em andamento.


## 2026-12-04 — Provisionamento FFmpeg no CI

- HyperFrames validation #62 falhou antes da geração do projeto: o runner Ubuntu tinha índices APT desatualizados e o download de um pacote retornou HTTP 404.
- A instalação do FFmpeg foi corrigida para atualizar os índices antes de instalar, com limite de tempo em cada etapa.
- Build site #448 passou; a execução HyperFrames do head atual precisa confirmar a correção de provisionamento.


## 2026-12-04 — Segunda correção de safe areas após auditoria

- A execução HyperFrames validation #69 confirmou que a primeira correção (15% laterais/26% inferior) ainda deixava 19 avisos de safe area: títulos longos à direita e textos/assinatura na faixa inferior.
- Nova adaptação vertical: margens horizontais de 20%, padding inferior de 18%, assinatura a 34% da borda inferior e display reduzido de 86 para 72 px para acomodar títulos dentro da área segura.
- O Brand Kit v2 não foi alterado; as adaptações são específicas do quadro vertical 1080×1920 e precisam ser revalidadas por CI e revisão humana.
- A prévia silenciosa continua sem áudio intencionalmente. O relatório de #69 apontou apenas esse aviso de craft além das 19 violações de safe area; lint, runtime, movimento e contraste ficaram sem erros/avisos.


## 2026-12-04 — Remoção de assinatura redundante nas cenas

- HyperFrames validation #74 confirmou zero avisos de tipografia, movimento, contraste, runtime ou lint, mas detectou uma colisão de conteúdo e nove avisos de safe area inferior.
- A causa era a assinatura institucional repetida em todas as nove cenas, embora o storyboard já a apresente como texto principal no quadro final.
- Removida a assinatura redundante das cenas intermediárias; preservada apenas no quadro final, conforme storyboard. Não foi usado nenhum marcador para ignorar a auditoria.
- Nova execução HyperFrames pendente para confirmar zero erros/avisos de layout. A prévia continua silenciosa e a revisão humana segue obrigatória.


## 2026-12-04 — Rastreabilidade científica do Short 001

- Adicionada matriz de afirmações e fontes ao roteiro do Short 001, distinguindo apoio direto, alcance e limites.
- A matriz registra que a formulação “uma habilidade pode compensar parcialmente uma dificuldade” é interpretação editorial e não está demonstrada diretamente nas sínteses públicas citadas; exige revisão humana e pode ser reformulada.
- As revisões de Ozturk & Tan (2026) e Maki et al. (2026), a meta-análise de Atmaca & Baloğlu (2022) e a revisão de Kranz et al. (2024) foram conferidas em suas páginas públicas; nenhuma parte de abstracts ou textos integrais foi copiada para o repositório.
- O estado do Short foi atualizado: existe prévia visual silenciosa em CI, mas ainda não há narração final nem aprovação humana.

## 2026-12-04 — Correção de assinatura redundante

- HyperFrames validation #74 encontrou uma colisão de texto e nove avisos de safe area, todos relacionados à assinatura institucional repetida em todas as cenas.
- A assinatura já existe como texto principal na unidade final do storyboard; a repetição foi removida das oito cenas anteriores e mantida apenas no quadro final.
- HyperFrames validation #79 está verificando a nova composição. Nenhum aviso foi silenciado por exceção de layout.


## 2026-12-04 — Auditoria limpa de layout e correção do primeiro frame

- HyperFrames validation #79 passou: zero erros/avisos em layout, movimento, contraste, runtime e lint; MP4 1080×1920 de 53,2 s validado e apagado do runner.
- Permaneceram dois avisos de craft: `first_frame_empty` (o primeiro quadro era apenas o fundo) e `film_silent` (prévia sem áudio por intenção).
- Corrigido o primeiro frame: a primeira tela agora já está visível em 0 s para formar a thumbnail; as demais cenas mantêm entrada tipográfica discreta.
- A prévia continua sem narração; o aviso `film_silent` só será reavaliado quando houver gravação real, sem adicionar áudio artificial.
- Nova validação HyperFrames pendente para confirmar o primeiro frame visível. Revisão humana continua obrigatória.


## 2026-12-04 — Ajuste de teste após remover assinatura

- Build site #472 falhou em um único teste: o assert ainda esperava três textos de 28 px por cena, incluindo a assinatura removida. Os demais 42 testes passaram.
- O assert foi atualizado para contar apenas eyebrow e legenda (dois elementos). Nova execução do Build site aguarda CI.


## 2026-12-04 — Build site após correção de teste

- Build site #475 passou: 43 testes offline, diagnósticos Astro/TypeScript, build Astro e validação de páginas/links internos aprovados.
- O teste ajustado agora confirma dois textos auxiliares por cena (eyebrow e legenda), sem contar a assinatura removida.


## 2026-12-04 — Primeiro frame aprovado automaticamente

- HyperFrames validation #86 passou com zero erros/avisos de lint, runtime, layout, movimento e contraste.
- O título da primeira cena está visível em 0 s; o aviso `first_frame_empty` desapareceu.
- Permanece somente `film_silent`, esperado porque a prévia é deliberadamente sem narração/áudio. A gravação final continua pendente.
- O runner verificou o MP4 e removeu o projeto temporário; nenhum artefato foi enviado.


## 2026-12-04 — Validação final do head do adaptador

- HyperFrames validation #89 passou no head com testes corrigidos: zero erros/avisos de lint, runtime, layout, movimento e contraste.
- O render silencioso foi confirmado em 1080×1920/30 fps, duração aproximada de 53,2 s; MP4 e projeto temporário foram apagados do runner.
- Permanece apenas o aviso `film_silent`, intencional enquanto não houver narração. Não foi adicionada música ou voz artificial.
- Build site #475 passou com 43 testes, Astro diagnostics, build e validação de páginas/links.
- A inspeção humana em celular, a gravação/seleção de voz e a sincronização final continuam pendentes; PR #63 permanece draft.


## 2026-12-04 — Candidato de voz offline para avaliação humana

- Identificado o modelo [tiny-voca-ptbr-kokoro](https://github.com/Haple/tiny-voca-ptbr-kokoro): duas vozes pt-BR, feminina e masculina, 21,4 MB ONNX, Apache-2.0, execução offline em CPU.
- A documentação declara limitações relevantes: entonação interrogativa pode ser fraca, avaliação de qualidade é pequena, a voz é treinada a partir de professora sintética e a pronúncia reproduzível depende de eSpeak NG 1.51.
- Link de amostra feminina registrado no TASKS.md para escuta. Nenhum pacote, modelo ou dependência foi integrado; adoção depende de avaliação auditiva e aprovação humana.

## 2026-12-05 — Limpeza do fluxo de upload privado e retomada do Short 001

- Confirmado no PR #63: HyperFrames validation run #127 já havia validado o render 1080×1920; Build site run #519 concluiu com sucesso após a limpeza. A nova validação HyperFrames #135 também concluiu com sucesso. O runner apaga o MP4 efêmero e não cria artefatos.
- Confirmada a conexão vidIQ do canal @2exlab: ativa e com permissão de publicação (`canPublish=true`). A conexão não equivale a upload concluído.
- Registrada D-020: usar vidIQ apenas como ponte para importar o MP4 e enviá-lo ao YouTube como Privado, sem agendamento; HyperFrames continua responsável pela composição/renderização.
- Removidos do PR #63 o workflow de upload OAuth, o script de upload OAuth, os testes associados, o guia de configuração OAuth/Google Cloud e o notebook Colab. Essas alternativas não fazem parte do fluxo ativo.
- Atualizados docs/youtube-private-review.md, DECISIONS.md, TASKS.md, PROJECT_CONTEXT.md, MASTER_PROMPT.md e AGENTS.md.
- Nenhuma publicação pública, alteração na main ou upload ao YouTube foi realizada.
- Pendência operacional: obter o MP4 por transferência privada, importá-lo no vidIQ, enviá-lo como Privado e entregar o link para avaliação.
