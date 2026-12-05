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

### D-011 — Esteira científica integrada ao NotebookLM
- **Estado:** aprovada pelo fundador em 2026-12-03; Fases A–D implementadas e integradas à main pelo PR #50 em 2026-12-04; Fase E (validação operacional com pauta real e revisão humana) permanece pendente.
- **Decisão:** conectar o fluxo de descoberta e curadoria científica do 2ex-lab à preparação de conteúdo para NotebookLM por meio de uma esteira automatizada. A esteira descobre literatura em Crossref, OpenAlex, PubMed e Europe PMC; seleciona e deduplica resultados; verifica metadados, fontes e acesso/licença; gera dossiês científicos rastreáveis; e prepara um pacote Markdown compartilhado por artigo e vídeo, com brief editorial, fontes, referências, limitações, estruturas narrativas, roteiro e direção visual. O pacote contém somente metadados, links e informações de licença verificadas; não copia abstracts/resumos nem textos integrais de terceiros, conforme D-014.
- **Entrega ao NotebookLM:** disponibilizar um pacote por episódio em uma única página/link Markdown ou HTML para reduzir a inclusão a uma única ação manual quando a conta pessoal não oferecer API oficial adequada. Não presumir sincronização automática do site nem exigir que o fundador copie e organize fontes individualmente.
- **Integração:** somente API oficial, gratuita e autorizada poderá automatizar a inclusão direta no NotebookLM. Não usar robôs, extensões, APIs não oficiais ou serviços pagos.
- **Prioridade técnica:** Fases A–D implementadas e integradas. A próxima etapa é a Fase E: executar descoberta real, realizar seleção humana, gerar um pacote real e conferir uma amostra; não ampliar a automação antes de validar qualidade e esforço operacional.
- **Limites:** NotebookLM é ferramenta de produção, não fonte de autoridade científica. Checagem das fontes, revisão humana de cada formato e autorização explícita antes de publicar continuam obrigatórias. Investimento financeiro permanece R$ 0.
- **Referências:** `docs/editorial-multiformat-pipeline.md`, `docs/audiovisual-editorial.md` e tarefas P0 em `TASKS.md`.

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

### D-012 — Paralelo permanente entre ciência e tecnologia e perspectiva profissional do fundador

- **Data:** 2026-12-03.
- **Estado:** aprovada pelo fundador; registrada nesta branch/PR para revisão humana antes da integração.
- **Decisão:** em todo o projeto 2ex-lab, estabelecer um paralelo entre ciência e tecnologia sempre que houver pertinência real para a pauta e para necessidades humanas. A conexão não deve ser forçada nem deslocar o foco de 2e e demais neurodivergências.
- **Aplicação:** usar UX, acessibilidade, interação humano-computador, tecnologias assistivas, ferramentas digitais e IA como suporte possível, sempre com análise contextual, não invasiva e orientada à autonomia das pessoas.
- **Rigor:** separar evidência científica, interpretação editorial, experiência profissional, relatos, hipóteses e opinião. Avaliar adequação, população/contexto, limitações, privacidade, segurança, custos e alternativas não digitais. Não inferir eficácia clínica a partir de usabilidade, popularidade ou utilidade percebida.
- **Lugar de fala profissional:** a experiência profissional do fundador em UX, gestão de sistemas e tecnologia pode contribuir como perspectiva autoral aplicada, identificada com transparência e sem ser apresentada como evidência científica, credencial clínica ou representação universal das vivências neurodivergentes. Não inventar títulos ou credenciais biográficas; confirmar qualquer descrição pública.
- **Princípio:** a ciência sustenta as afirmações; a experiência profissional ajuda a analisar soluções; as pessoas e suas necessidades orientam a aplicação.
- **Abrangência:** artigos, vídeos, redes, análises de ferramentas, UX, acessibilidade, recomendações e comunicação institucional.

### D-013 — Direção de arte audiovisual consistente
- **Estado:** aprovada pelo fundador para registro operacional em 2026-12-03.
- **Decisão:** adotar uma direção de arte única e consistente para imagens, cenas, thumbnails e materiais audiovisuais do 2ex-lab, tomando a imagem de referência enviada pelo fundador como matriz visual.
- **Baseline não cromático:** estética editorial científica moderna, minimalista e sofisticada; tipografia legível, composição arejada, infográficos verificáveis e tom acolhedor/adulto. A paleta azul-marinho/azul-petróleo/âmbar foi posteriormente substituída como referência normativa pela D-018.
- **Fidelidade:** detalhes técnicos da referência (HEX, traços, geometria, textura, proporções e tipografia) só serão fixados após inspeção do arquivo original; não inventar nem afirmar correspondência exata sem essa inspeção.
- **Consequências:** usar um bloco-base de prompt e regras de continuidade em todos os quadros; evitar B-roll genérico, clichês sobre neurodivergência e mistura de estilos; manter acessibilidade e revisão humana.
- **Referência:** seção 13 de docs/audiovisual-editorial.md e docs/video-ep01-production.md.

### D-014 — Política conservadora de reutilização de conteúdo científico
- **Data:** 2026-12-03.
- **Estado:** aprovada expressamente pelo fundador; vigente para a implementação inicial da esteira científica.
- **Decisão:** coletar e armazenar somente metadados bibliográficos, identificadores, links para as fontes originais e informações de acesso/licença quando verificadas. Não copiar, armazenar nem republicar abstracts/resumos de terceiros ou textos integrais de artigos.
- **Verificação de direitos:** não presumir que metadados, abstracts, acesso aberto ou disponibilidade gratuita autorizem reprodução. Registrar a licença e sua URL somente quando confirmadas na fonte; ausência ou ambiguidade deve permanecer como “não verificada”, sem inferência.
- **Síntese editorial:** o 2ex-lab poderá produzir texto original após leitura e verificação humana da fonte, com atribuição, links e rastreabilidade; isso não autoriza reproduzir trechos protegidos.
- **Abrangência:** adaptadores OpenAlex, Crossref, PubMed e Europe PMC; inbox de descoberta; dossiês; pacotes editoriais para artigos e audiovisual.
- **Consequências técnicas:** campos de abstracts e full text não serão persistidos nem enviados a geradores; flags OA são apenas indicadores de acesso, não licença. Testes devem garantir ausência de conteúdo textual protegido no armazenamento e nos artefatos gerados.
- **Revisão:** qualquer mudança exige nova decisão explícita do fundador e análise de direitos por fonte/conteúdo.
- **Referência:** PR #44 e `docs/scientific-dossier-pipeline-plan.md`.


### D-015 — HyperFrames e linguagem minimalista para Shorts
- **Data:** 2026-12-04.
- **Estado:** aprovada expressamente pelo fundador.
- **Decisão:** Shorts passam a ser o formato audiovisual principal do canal 2ex-lab; documentários completos permanecem como formato complementar. HyperFrames é o centro de composição e produção audiovisual, com adoção do fluxo já testado pelo fundador no Claude.
- **Linguagem padrão dos Shorts:** fundo bege claro monocromático, textos com hierarquia tipográfica, narração e legendas sincronizadas de alta qualidade. Priorizar clareza, ritmo de leitura, contraste, legibilidade móvel e transições discretas. Não adicionar imagens, B-roll, animações ou complexidade visual sem benefício explicativo claro.
- **Escopo:** esta decisão define o padrão de Shorts; não apaga nem substitui a direção de arte documental D-013. Documentários podem usar linguagem visual mais elaborada quando a narrativa justificar.
- **Restrições:** investimento financeiro zero; sem Vercel; NotebookLM pausado; revisão humana e autorização explícita antes de publicar/agendar. O resultado HyperFrames foi descrito pelo fundador, mas não foi inspecionado diretamente nesta sessão; os detalhes visuais registrados acima são os relatados pelo fundador.
- **Referência:** docs/audiovisual-editorial.md, seção 14.

### D-016 — NotebookLM pausado
- **Data:** 2026-12-04.
- **Estado:** vigente até nova decisão expressa.
- **Decisão:** interromper por enquanto o uso do NotebookLM na esteira audiovisual. Não incluir importação, sincronização, autenticação ou geração de Video Overview como etapa operacional ativa. A integração técnica já existente permanece documentada como histórico e não deve ser removida nem executada sem nova decisão.
- **Justificativa:** reduzir fricção e concentrar a produção no fluxo que já entregou resultado satisfatório com HyperFrames.

### D-017 — SEO e GEO orientados por oportunidades de cauda longa
- **Data:** 2026-12-04.
- **Estado:** aprovada como diretriz de estratégia e pesquisa.
- **Decisão:** priorizar consultas específicas de cauda longa que combinem demanda mensurável, intenção alinhada ao escopo 2ex-lab e dificuldade orgânica/concorrência plausivelmente baixa após análise de SERP. Não perseguir volume isolado nem confundir competição de anúncios com concorrência orgânica.
- **Método:** combinar métricas de palavras-chave, Search Console, análise de SERP, clusters temáticos, intenção, autoridade temática e qualidade científica. Métricas ausentes permanecem “não disponível”; volumes de variantes agrupadas não devem ser somados.
- **GEO:** estruturar páginas e materiais para respostas de mecanismos generativos com definições claras, respostas diretas, entidades e terminologia consistentes, autoria/editoria identificável, datas, fontes primárias rastreáveis, limitações, FAQs genuínas, links internos e dados estruturados apropriados. GEO não substitui SEO nem justifica conteúdo superficial ou repetitivo.
- **Referência:** docs/seo-geo-strategy.md.


### D-018 — Brand Kit v2 como sistema visual normativo
- **Data:** 2026-12-04.
- **Estado:** diretriz normativa registrada a partir do Brand Kit compartilhado pelo fundador.
- **Fonte:** painel “Brand guidelines · From 2exlab.github.io”, que declara captura/medição do site em 2026-12-04 e valores normativos.
- **Decisão:** adotar o Brand Kit v2 como fonte de verdade para cores, tipografia, escalas, espaçamentos, componentes e logo nos materiais audiovisuais do 2ex-lab, incluindo Shorts compostos no HyperFrames.
- **Cores:** brand-accent #1B5E41; brand-light #EFCD92; canvas #FFFFFF; ink #1D2321; surface #F6F7F5; ink-muted #555F59; accent #075C3B.
- **Tipografia:** Inter 700 e Inter 400; aplicar os nove estilos, entrelinhas, tracking, cores e escalas relativas à largura do quadro registrados em docs/brand-guidelines.md.
- **Composição:** gap 0.99%, pad edge 3.23%, gap tight 0.73%, pad region 1.3% da largura do vídeo; componentes medidos button-primary, card, button-primary-giant e nav-bar, com os limites de uso descritos no guia.
- **Logo/ativos:** o kit declara o logo completo logo-dark.png; não afirmar que o arquivo já está no repositório até localizá-lo. O kit registra zero clipes de áudio e zero screenshots de produto. O dado canvas-0 · ink #111111 permanece sem interpretação até confirmação, não sendo promovido a token.
- **Precedência:** D-018 substitui a paleta azul-marinho/azul-petróleo/âmbar anteriormente registrada como referência cromática. D-013 permanece apenas para critérios não cromáticos verificáveis e compatíveis. D-015 continua definindo Shorts como formato principal, linguagem minimalista e HyperFrames como centro de composição.
- **Limites:** esta decisão atualiza documentação; não altera CSS do site, não realiza deploy e não autoriza publicação ou agendamento. Qualquer migração visual do portal exige mudança própria e validação.
- **Referência normativa:** docs/brand-guidelines.md, docs/design-system.md e seção 15 de docs/audiovisual-editorial.md.

### D-020 — Upload privado ao YouTube pelo vidIQ
- **Data:** 2026-12-05.
- **Estado:** método operacional selecionado; upload real ainda precisa ser executado e validado.
- **Decisão:** usar a conexão vidIQ já ativa e autorizada do canal @2exlab como ponte de importação e envio do MP4 ao YouTube. HyperFrames permanece responsável exclusivamente pela composição e renderização.
- **Privacidade:** todo primeiro envio para avaliação usa `privacyStatus=private`, sem agendamento e sem destinos adicionais. A alteração para Público depende de aprovação explícita posterior do fundador.
- **Conta confirmada:** canal `UCmwmVmsEZTCxRDpgRIMNgdw`, @2exlab, conexão ativa e `canPublish=true` em 2026-12-05.
- **Exclusões:** não configurar OAuth/Google Cloud, refresh tokens, credenciais do YouTube, Google Colab ou Vercel; não armazenar MP4 em artefatos ou URLs públicos.
- **Limite de validação:** a conexão e a permissão foram verificadas; isso não comprova upload. O método só será marcado como operacional após o primeiro MP4 ser importado, enviado como Privado e o link ser confirmado.
- **Referência:** `docs/youtube-private-review.md`.
