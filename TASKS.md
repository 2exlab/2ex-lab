# TASKS — Quadro operacional do 2ex-lab


## Prioridades vigentes — atualização 2026-12-04

### P0 — Estratégia de descoberta SEO/GEO
- [x] Configurar o contexto compartilhado do projeto 2ex-lab no OpenSEO (posicionamento, objetivo, linguagem e restrições).
- [x] Executar pesquisa inicial de palavras-chave no Brasil/português para dupla excepcionalidade, autismo + altas habilidades e TDAH + altas habilidades.
- [x] Consultar Search Console: propriedade conectada; não foram retornadas consultas no intervalo 2026-09-01 a 2026-12-01.
- [x] Inspecionar SERPs móveis para cinco consultas prioritárias e registrar oportunidades/limitações em docs/seo-geo-strategy.md.
- [ ] Expandir pesquisa para perguntas específicas e subtemas; avaliar SERPs e consolidar clusters/páginas de destino antes de produzir novos conteúdos.
- [ ] Integrar SEO/GEO aos briefs de artigos, Shorts, títulos, descrições, legendas, transcrições e links entre site/YouTube.
- [ ] Reavaliar Search Console após acumular impressões; não salvar listas de keywords sem confirmação do fundador.

### P0 — Fluxo audiovisual HyperFrames
- [x] Registrar HyperFrames como centro de produção audiovisual e Shorts como formato principal.
- [x] Registrar linguagem minimalista de Shorts: fundo bege claro monocromático, tipografia, narração e legendas de alta qualidade.
- [x] Registrar Brand Kit v2 como referência normativa (D-018), com tokens HEX, tipografia Inter, estilos, escalas, espaçamentos, componentes e referência do logo em docs/brand-guidelines.md.
- [x] Aplicar o Brand Kit v2 ao template HyperFrames e validar a cadeia completa TTS → ASR → alinhamento → MP4 em CI; a inspeção humana do vídeo/áudio continua pendente.
- [ ] Comparar e formalizar o template reutilizável a partir do projeto HyperFrames original produzido pelo fundador; o arquivo-fonte desse projeto ainda não foi inspecionado nesta branch.
- [x] Preparar o pacote de roteiro/produção para HyperFrames, com SEO/GEO e fontes rastreáveis: docs/shorts/short-001-o-que-e-dupla-excepcionalidade.md.
- [x] Confirmar no PR #63 a validação ponta a ponta atual: HyperFrames validation #140 e Build site #524 concluíram com sucesso. TTS pt-BR `pf_dora`, Whisper tiny/pt, alinhamento de 91,6%, zero erros/avisos no HyperFrames check e MP4 validado (1080×1920, 30 fps, 41,3 s, 2,8 MB). O runner apaga o MP4 efêmero; nenhum artefato/URL público é criado.
- [ ] Obter o MP4 por um caminho privado de transferência compatível com o ambiente e importá-lo no vidIQ; não criar artefatos ou URLs públicos.
- [ ] Criar e enviar o rascunho do Short 001 ao canal @2exlab com privacidade Privado, sem agendamento; confirmar o link real.
- [ ] Revisar visualmente e auditivamente o vídeo privado (narração, pronúncia, ritmo, sincronização, legibilidade e conteúdo) e registrar correções.
- [ ] Só após revisão e aprovação explícita, decidir separadamente sobre tornar a versão final pública.

### P1 — NotebookLM (PAUSADO — D-016)
- [x] Respeitar D-016: não executar autenticação, sincronização, importação de fontes ou geração de Video Overview até nova decisão do fundador. Preservar código e documentação existentes como histórico.


**Regra:** status deve refletir evidência atual. Não marcar como concluído apenas porque foi discutido ou planejado.

## Próximas ações

### P0 — Esteira científica e pacote editorial compartilhado (D-011)
- [x] Recuperar e confirmar o fluxo: Crossref/OpenAlex/PubMed/Europe PMC → seleção e deduplicação → dossiê científico → roteiro/storyboard/fontes/direção visual → pacote editorial único para artigo e audiovisual → revisão humana.
- [x] Inspecionar e consolidar o estado real da automação de descoberta de literatura já existente, sem duplicar componentes — auditoria de 03/12/2026 consolidada; correções A–C integradas no PR #42 (merge commit `23672f525b5b8891b07a68bf8d9fe57ca753e669`). Limites e lacunas remanescentes registrados no CHANGELOG.
- [x] Revisar e aprovar a arquitetura da esteira e registrar a política conservadora D-014 (metadados, links e licenças verificadas; sem copiar abstracts/textos integrais) no PR #44.
- [x] Integrar a Fase A à `main` pelo PR #46 após rebase limpo: normalização, deduplicação, remoção preventiva de conteúdo protegido e 14 testes offline; CI e build do PR aprovados.
- [x] Implementar e validar a Fase A: normalização de DOI/PMID/PMCID/OpenAlex, deduplicação conservadora, remoção recursiva de campos protegidos, preservação editorial/proveniência e licenças apenas verificadas; 14 testes offline aprovados em Python 3.12 (execução [#47243598657](https://github.com/2exlab/2exlab.github.io/actions/runs/47243598657)). A integração foi concluída no PR #46, após a incorporação da arquitetura/D-014.
- [x] Implementar adaptadores PubMed e Europe PMC (Fase B): testes simulados, cache por consulta, limites de requisição, timeouts/retries e avisos independentes; somente metadados, sem abstracts/textos integrais.
- [x] Integrar a Fase B à `main` pelo PR #49 (merge `abb0e6b`); 27 testes offline, build do site e smoke test real dos dois provedores aprovados.
- [x] Executar smoke test real controlado: PubMed 2 registros, Europe PMC 2 registros; sem conteúdo protegido, sem licença não verificada e sem persistência (0 registros gravados). Execução [#47245397621](https://github.com/2exlab/2exlab.github.io/actions/runs/47245397621).
- [x] Ativar `additional_providers_enabled: true` após smoke test aprovado; adaptadores habilitados para a próxima execução agendada, mantendo limites e deduplicação.
- [x] Implementar seleção editorial por DOI exato ou status humano `selected-for-synthesis`, sem seleção parcial quando houver DOI inválido/ausente.
- [x] Enriquecer dossiês com DOI/PMID/PMCID/OpenAlex, proveniência, links, acesso/licença verificada e conflitos bibliográficos; preservar arquivos já editados e manter leitura, resultados e limitações como tarefas humanas.
- [x] Implementar gerador de pacote editorial Markdown compartilhado por pauta, com metadados, identificadores, proveniência, links, licenças verificadas, matriz de afirmações rastreáveis e estruturas distintas para artigo e vídeo; sem abstracts/textos integrais de terceiros (PR #50, integrado em 2026-12-04).
- [x] Executar descoberta real controlada: inbox de 229 registros (OpenAlex 142, PubMed 54, Europe PMC 65 retornados; sem warnings), run [#47248641894](https://github.com/2exlab/2exlab.github.io/actions/runs/47248641894). A pesquisa Lesecq (2026) ficou fora da janela de 30 dias e entrou por backfill editorial manual no PR #53; não foi apresentada como descoberta automática.
- [x] Selecionar editorialmente a pesquisa Lesecq et al. (2026), DOI 10.1002/dys.70050, e revisar a amostra/dossiê e o pacote audiovisual.
- [x] Executar o ponto de entrada real do gerador com os metadados selecionados de Lesecq; validar DOI/PMID/PMCID, proveniência, links, licença não verificada, conflito entre datas, ausência de conteúdo protegido e portões de publicação. Teste de integração aprovado na suíte de 39 testes e build do PR #60: [execução #47259879103](https://github.com/2exlab/2exlab.github.io/actions/runs/47259879103).
- [x] Corrigir o gerador para preservar conflitos bibliográficos no pacote; o conflito entre publicação online (2026-10-15) e fascículo (2026-11) não pode desaparecer.
- [x] Implementar o sincronizador local para a API oficial Gemini Notebook (PR #60); implementação preservada como histórico e pausada por D-016.
- Pausado por D-016: não configurar OAuth, sincronizar fontes nem gerar Video Overview até nova decisão expressa do fundador.
- [ ] Fazer revisão humana final do vídeo, thumbnail e descrição; obter autorização específica antes de publicar/agendar no YouTube.
- [x] Garantir que o mesmo conjunto de dossiês e fontes alimente artigo e vídeo por meio de um pacote Markdown único, sem duplicar a pesquisa.
- [x] Manter revisão humana e autorização explícita antes de qualquer publicação; o pacote e o workflow não publicam nem agendam conteúdo.


### P0 — Posicionamento editorial D-008
- [x] Aprovação do fundador para ampliar o posicionamento à interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana.
- [x] Atualizar protocolo mestre, contexto, instruções de agentes e políticas editoriais em PR isolado (#34).
- [x] Revisão técnica interna: conferir escopo, limites clínicos, histórico decisório, arquivos alterados e relação com `main`.
- [x] Revisão humana do fundador e autorização explícita para integrar o PR #34; integração concluída em 2026-12-03 (commit `896ebdcc800c0245274510f23d5e6104d01c04f3`).
- [ ] Avaliar separadamente se categorias, navegação, páginas institucionais e pauta de conteúdo precisam de adaptação; nenhuma alteração pública adicional está autorizada por esta decisão documental.

### P0 — Sistema de instruções e continuidade
- [x] Criar MASTER_PROMPT.md e AGENTS.md.
- [x] Criar PROJECT_CONTEXT.md, DECISIONS.md, TASKS.md e CHANGELOG.md.
- [x] Abrir PR, validar e integrar à branch principal.
- [x] Confirmar os seis arquivos na branch main.
- [x] Confirmar build e deploy de GitHub Pages no commit de integração.

### P1 — Auditoria UX, acessibilidade e produto
- [x] Inspecionar layout compartilhado, homepage, páginas editoriais, navegação e workflows.
- [x] Conferir responsividade declarada e pontos de quebra no código.
- [x] Calcular contraste das paletas claro, preto e sépia; todos os pares de texto excedem WCAG AA.
- [x] Conferir controles globais, estados ARIA, foco visível, skip link e redução de movimento no código.
- [x] Conferir links, busca, categorias, tags, arquivo e páginas institucionais por inspeção do repositório.
- [x] Conferir o payload Pix copiado e validar o checksum CRC16.
- [x] Registrar resultados e limites em docs/ux-audit-2026-12-02.md.
- [ ] Teste físico final: navegação em celular/desktop e leitura do QR SVG com aplicativo bancário (sem pagamento).
- [x] Remover o e-mail pessoal da página Sobre após autorização expressa do editor; manter apenas o contato institucional 2exlab.br@gmail.com.

### P1 — Integridade editorial e científica
- [x] Confirmar metadados de revisão humana nos dez artigos publicados.
- [x] Conferir existência, título, DOI e tipo editorial das fontes centrais e referências bibliográficas listadas no relatório da auditoria.
- [x] Confirmar a distinção editorial entre artigos revisados por pares, estudos originais, revisões, meta-análises e tendências.
- [x] Confirmar que a pauta derivada de tendência registra fonte e data e não é tratada como evidência científica.
- [ ] Fazer auditoria frase a frase quando cada artigo for atualizado ou republicado; metadados corretos não substituem essa leitura.

### P1 — SEO e indexação
- [x] Confirmar no código canonical, metadados sociais, robots, sitemap e RSS.
- [x] Conferir a lógica de inclusão de artigos publicados e URLs canônicas no sitemap.
- [ ] Consultar cobertura/indexação no Google Search Console e Bing Webmaster Tools.

### P2 — Automação e distribuição
- [ ] Mapear workflows, gatilhos, permissões, limites e riscos de custo.
- [ ] Verificar descoberta de literatura aberta e limites das fontes utilizadas.
- [x] Definir pipeline de preparação sem publicação científica automática não aprovada.
- [x] Definir reaproveitamento para YouTube/HyperFrames sem dependências pagas.

### P2 — Sustentabilidade
- [x] Conferir payload Pix e checksum do código apresentado na página.
- [ ] Testar leitura óptica do QR em aparelho físico; não realizar pagamento de teste.
- [x] Manter monetização discreta, voluntária e subordinada à independência editorial.

## Bloqueios e dependências
- Qualquer mudança com custo depende de autorização expressa.
- Publicação de conteúdo científico depende de revisão e aprovação humana.
- Alterações de produção devem ocorrer por PR e testes automatizados; não exigir preview público.
- Decisões sobre exposição de dados pessoais exigem aprovação do editor.
- Testes reais em dispositivos devem ser distinguidos de inspeção estática do código.

## Atualização
Ao iniciar uma tarefa, atualize seu status com base em evidência. Ao concluir, registre o resultado e o link/commit correspondente. Mantenha este quadro curto, sem duplicar o histórico detalhado do CHANGELOG.md.


### P1 — Segurança e integridade da cadeia de desenvolvimento
- [ ] Confirmar na conta e no repositório o estado de Dependency graph, Dependabot alerts, Dependabot security updates, secret scanning, push protection e CodeQL; a tela global compartilhada não comprova o estado do repositório.
- [x] Confirmar ausência de SECURITY.md, dependabot.yml e package-lock.json na main.
- [x] Preparar SECURITY.md com canal privado institucional e escopo proporcional à arquitetura estática.
- [x] Configurar Dependabot semanal para GitHub Actions, com limite de três PRs abertos.
- [ ] Gerar e validar package-lock.json genuíno antes de habilitar Dependabot npm, npm ci ou npm audit no CI.
- [ ] Avaliar CodeQL sem duplicar eventual configuração padrão habilitada pelo GitHub.
- [ ] Revisar permissões e referências das Actions em todos os workflows.
- [x] Validar configuração por PR: build do PR #36 concluído com sucesso (workflow #294); integração ainda depende da validação final.
- [ ] Reavaliar antispam e verificação de arquivos caso o site passe a aceitar dados ou uploads de visitantes.


### P2 — Diretriz e primeiro ciclo audiovisual (D-010)
- [x] Registrar diretriz audiovisual integrada à D-008, com pesquisa, narrativa, linguagem visual, acessibilidade, ferramentas e revisão humana.
- [ ] Escolher a pauta do Episódio 01 após triagem editorial e pesquisa científica atualizada.
- [ ] Montar dossiê de evidências e definir pergunta central, público, promessa e arco narrativo.
- [ ] Preparar roteiro autoral e plano visual/storyboard com fontes verificáveis.
- [x] Adotar HyperFrames como centro de composição dos Shorts, preservando custo zero, privacidade e exportação local; NotebookLM permanece pausado por D-016.
- [ ] Revisar roteiro, peça audiovisual, legendas, thumbnail e descrição; registrar revisão humana.
- [ ] Obter autorização explícita do fundador antes de publicar ou agendar o episódio no YouTube.
- [ ] Avaliar esforço, qualidade e dados disponíveis após o primeiro episódio antes de derivar Shorts ou iniciar podcast/Spotify.

### P0 — Aplicação editorial do princípio ciência ↔ tecnologia (D-012)

- [x] Registrar como diretriz permanente o paralelo entre ciência e tecnologia quando pertinente, com recomendações não invasivas e centradas nas pessoas.
- [x] Delimitar a perspectiva profissional do fundador em UX, gestão de sistemas e tecnologia, separando-a de evidência científica e autoridade clínica.
- [ ] Aplicar a diretriz ao próximo ciclo editorial (artigos e audiovisual), com revisão de evidências, limitações, acessibilidade, privacidade, custos e alternativas não digitais.
- [ ] Revisar páginas institucionais e modelos editoriais para incorporar a perspectiva profissional apenas onde agregue valor, sem alterar conteúdo público sem revisão e autorização.

### P1 — Episódio 01 audiovisual: direção de arte e correção final

- [x] Registrar a direção visual audiovisual com base no Brand Kit v2 (D-018); a antiga paleta azul-marinho/azul-petróleo/âmbar está substituída.
- [x] Registrar regras de consistência visual e acessibilidade em docs/audiovisual-editorial.md.
- [x] Registrar o estado de continuidade conhecido da versão de trabalho (2min19s, 1920×1080, narração em português; registro histórico, artefato não revalidado neste ambiente) em docs/video-ep01-production.md.
- [ ] Reinspecionar o arquivo MP4 atual e substituir o B-roll inadequado no trecho aproximado 01:01–01:13 por diagrama conceitual fiel ao tema 2e.
- [x] Confirmar a fonte e o contexto dos percentuais 60% e 7%: Maki et al. (2026), proporção de estudos revisados, não prevalência populacional. Sincronização final de fala/imagem/legenda permanece pendente.
- [ ] Extrair códigos HEX e características exatas de traço, geometria, textura e tipografia da imagem-mestra quando o arquivo estiver disponível no pacote de produção.
- [ ] Revisar novamente vídeo completo, áudio, legendas, créditos, descrição e thumbnail; registrar revisão humana.
- [ ] Obter aprovação explícita do fundador antes de publicar/agendar no YouTube.

### P1 — NotebookLM: Episódio 01 (PAUSADO — D-016)
- [x] Consolidar em um único pacote Markdown a pauta, dossiê de evidências, roteiro falado inicial, direção de arte e prompt do Video Overview: docs/notebooklm-ep01-source-pack.md.
- [x] Incluir quatro revisões científicas com DOI/URLs e limites de generalização; contextualizar os percentuais 60% e 7% como proporções de estudos da revisão de Maki et al. (2026).
- Pausado por D-016: importação das quatro fontes, sincronização e geração de Video Overview não fazem parte do fluxo ativo; não solicitar ação do fundador até nova decisão expressa.
- [ ] Corrigir discrepâncias e obter aprovação explícita antes de qualquer publicação.


### P0 — Adaptador local HyperFrames para Shorts (D-015/D-018)

- [x] Preparar em branch um adaptador Python de biblioteca padrão que lê roteiro e storyboard do Short 001 e gera projeto HyperFrames 9:16, nove subcomposições, captions.srt e production.json; saída local ignorada pelo Git. O GSAP é carregado uma vez por CDN gratuito com versão fixada.
- [x] Adicionar testes offline para extração, alinhamento entre falas e telas, tokens do Brand Kit v2, dimensões, SRT, escape de HTML e portão de publicação.
- [x] Documentar fluxo local, requisitos, comandos e limites em docs/hyperframes-integration.md.
- [x] Criar workflow .github/workflows/hyperframes-validation.yml: usa CLI 0.10.15, Node 22.23.4, FFmpeg e Chrome fixado; desativa telemetria, executa lint/check/snapshot/render em runner efêmero e apaga o MP4 sem publicar artefato.
- [x] Confirmar HyperFrames validation #30: doctor, check integrado (inclui lint, layout/contraste/safe areas/transições), snapshots e render concluídos. MP4 silencioso de 53,2 s, 1080×1920, verificado e removido do runner; nenhum artefato publicado.
- [x] Criar scripts/render_hyperframes_short.sh para executar geração, dependências, lint/check, snapshots e render em um único comando local, mantendo o MP4 apenas na pasta ignorada pelo Git; CI executa o mesmo runner em pasta temporária e apaga o projeto após validar o MP4.
- [x] Validar o runner de um comando no HyperFrames validation #56: geração, check, snapshots, render 1080×1920/53,2 s e limpeza do diretório temporário aprovados.
- [x] Corrigir o provisionamento FFmpeg após falha por índice APT desatualizado; atualização de índices restaurada e validada no #69.
- [ ] Inspecionar visualmente MP4/frames em tela móvel; a validação automática reportou avisos de tipografia abaixo do piso genérico de 28 px e pausas estáticas intencionais; o template foi ajustado para 28 px, data-hold e margens seguras (20% laterais, padding inferior de 18%) e display de 72 px; assinatura repetida removida das cenas e mantida somente no quadro final. A execução #69 encontrou 19 avisos de safe area; #71/#74 encontraram uma colisão e 9 avisos causados pela assinatura repetida. A assinatura redundante foi removida das cenas intermediárias; #79 confirmou zero avisos de layout, movimento, contraste, runtime e lint. O relatório apontou first_frame_empty foi corrigido e validado em #86; restou apenas film_silent (esperado sem narração). #89 repetiu a validação no head com teste corrigido e passou: zero erros/avisos de lint, runtime, layout, movimento e contraste; resta apenas film_silent, esperado sem narração.
- [x] Confirmar Build site #416, #418, #432, #442, #448, #455, #457, #460 e #475: 43 testes offline, Astro diagnostics, build e links internos aprovados. Build #472 falhou apenas porque um teste ainda esperava a assinatura removida; expectativa corrigida e Build #475 passou com 43 testes.
- [x] Confirmar Inter 400/700 no runtime oficial HyperFrames; não é necessário baixar nem versionar fontes externas. GSAP 3.14.2 permanece fixado por requisito do lint.
- [x] Integrar em branch a síntese local nativa `hyperframes tts` (Kokoro-82M), voz feminina pt-BR `pf_dora`, sem API ou envio de áudio; runtime Python isolado em .venv dentro da pasta de saída e verificação obrigatória de `langApplied=true` para impedir fonemização em idioma incorreto.
- [x] Integrar transcrição local `hyperframes transcribe` com Whisper tiny/pt e alinhamento das falas do roteiro por timestamps de palavras; interromper o render se a correspondência ficar abaixo de 80%.
- [x] Atualizar o runner para gerar narração, transcrever, alinhar cenas/legendas e renderizar em um único comando; gravação local continua aceita como alternativa.
- [x] Adicionar testes offline para alinhamento por palavras e rejeição de transcrição divergente.
- [x] Validar a cadeia TTS → ASR → alinhamento → MP4 em GitHub Actions #127: runner completo aprovado no head atual; MP4 1080×1920 verificado e removido ao final, sem artefato público.
- [ ] Fazer avaliação auditiva da voz feminina, pronúncia, naturalidade e ritmo; a escolha `pf_dora` é um default técnico de teste, não aprovação editorial.
- [ ] Revisar sincronização, legibilidade, safe areas e duração no vídeo final; revisão humana e autorização específica continuam obrigatórias antes de publicar.

O modelo externo tiny-voca-ptbr-kokoro foi substituído como caminho prioritário pela TTS nativa do HyperFrames para evitar mais uma dependência. Permanece apenas como alternativa histórica, não integrada nem necessária para o fluxo atual.

