# PROJECT_CONTEXT — 2ex-lab

**Objetivo:** oferecer a agentes e colaboradores um resumo operacional verificável do projeto, sem depender exclusivamente do histórico de conversas.

## Identificação

- Nome: 2ex-lab.
- Repositório: [2exlab/2exlab.github.io](https://github.com/2exlab/2exlab.github.io).
- Branch principal verificada na criação desta documentação: `main`.
- Site público informado pelo projeto: https://2exlab.github.io/
- Idioma editorial principal: português brasileiro, com alcance e referências internacionais.
- Missão: investigar e comunicar a interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, com foco em dupla excepcionalidade (2e), altas habilidades/superdotação e demais neurodivergências.

## Escopo editorial vigente — ciência, tecnologia e neurodiversidade

O 2ex-lab investiga a interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, com foco em dupla excepcionalidade (2e), altas habilidades/superdotação e demais neurodivergências.

A cobertura inclui:
- Evidências científicas, descobertas, cognição, funções executivas, processamento sensorial e neurociência.
- UX, acessibilidade digital, interação humano-computador e design inclusivo.
- Tecnologias assistivas, ferramentas digitais e IA aplicadas a necessidades relacionadas a comunicação, aprendizagem, organização, acesso à informação, autonomia e participação.
- Pesquisa e avaliação crítica de tecnologias: usabilidade, adequação ao público, acessibilidade, eficácia técnica, impacto funcional, privacidade, segurança, custos, riscos e alternativas.
- Contextos de educação, trabalho, vida adulta, inclusão e saúde, sem assumir atribuições clínicas.

**Princípio editorial:** a ciência é o fundamento; tecnologia e UX são frentes de investigação e aplicação; a experiência humana orienta as perguntas e a avaliação.

### Limites de atuação

O projeto não é serviço clínico e não diagnostica, avalia clinicamente indivíduos, prescreve ou trata. Não substitui profissionais habilitados. Não declara eficácia clínica sem evidência adequada e específica. Distingue utilidade percebida, usabilidade, eficácia técnica, impacto funcional e eficácia clínica. Depoimentos e tendências podem orientar perguntas, mas não substituem evidências científicas.

## Arquitetura conhecida

O README do repositório declara:
- Astro para o portal.
- Conteúdo versionado em Markdown/MDX.
- GitHub Pages para publicação.
- GitHub Actions para automação.
- OpenAlex como ponto de partida para descoberta de literatura científica aberta.

Essas informações descrevem a arquitetura documentada. Antes de qualquer alteração, confirme versões, workflows, scripts e configurações nos arquivos atuais.

## Restrições e políticas

- Investimento financeiro: R$ 0, enquanto o fundador não autorizar explicitamente uma mudança.
- Não ativar APIs pagas, faturamento, serviços premium ou ferramentas que exijam cartão.
- Todo artigo público exige verificação de fontes, revisão editorial e aprovação humana.
- Automação pode descobrir pesquisas e preparar dossiês; não deve publicar artigos científicos sem revisão humana.
- Monetização deve ser ética, discreta e identificada; não pode influenciar conclusões científicas.
- Segredos devem permanecer em GitHub Actions Secrets ou mecanismo seguro equivalente, nunca no código.

Consulte as políticas normativas em `docs/zero-cost-policy.md`, `docs/monetization.md` e `docs/evergreen-content.md`.

## Preferências operacionais do fundador

- Reduzir ao mínimo a carga cognitiva, o número de etapas e as solicitações de intervenção manual.
- Considerar disponibilidade de tempo fragmentada e assíncrona.
- Tomar decisões técnicas reversíveis de forma proativa e explicar a recomendação principal.
- Pedir aprovação apenas para decisões com impacto relevante, irreversível, financeiro, de privacidade, editorial ou de produção.
- Fornecer links exatos para inspeção e instruções humanas.
- Não exigir investimento financeiro.
- Não declarar execução ou validação sem evidência.

## Contexto histórico que exige verificação antes de agir

As conversas anteriores registraram:
- Prioridade para auditoria de UX, acessibilidade, responsividade e publicação dos artigos.
- Preferência por manter o site simples e predominantemente textual.
- Remoção do player de áudio para reconsideração futura, por problemas de qualidade e integração.
- Intenção de substituir o Buy Me a Coffee por apoio via QR Code Pix.

Esses pontos são registros históricos de decisões/intenção, não prova do estado atual do código. Verifique o repositório antes de implementar, reintroduzir ou remover qualquer funcionalidade.

## Regra de atualização

Atualize este arquivo somente quando houver mudança duradoura no objetivo, arquitetura, restrições ou contexto operacional. Registre decisões com data em DECISIONS.md e progresso em TASKS.md/CHANGELOG.md.


## Produção audiovisual — diretriz vigente (2026-12-03)

A produção audiovisual é uma frente editorial própria, submetida ao rigor científico e aos pilares D-008. D-015 define Shorts como formato principal e HyperFrames como centro de composição; documentários completos são complementares. Cada peça parte de pergunta central, público definido, promessa editorial honesta e dossiê de evidências; deve acrescentar valor narrativo e visual, sem ser mera leitura de artigo ou reação a tendências. O padrão dos Shorts é tipográfico e minimalista, com fundo brand-light #EFCD92, Inter, narração e legendas revisadas. NotebookLM está pausado por D-016 e não integra o fluxo ativo. Toda peça exige revisão humana própria e autorização explícita antes de publicar/agendar. Investimento financeiro permanece zero. Norma detalhada: [docs/audiovisual-editorial.md](docs/audiovisual-editorial.md).


## Pipeline científico compartilhado e status das ferramentas audiovisuais (D-011/D-014/D-015/D-016)

A esteira de descoberta e normalização (OpenAlex, Crossref, PubMed e Europe PMC), seleção editorial, dossiês e geração de pacote Markdown compartilhado para artigos e vídeos está integrada à main pelas Fases A–D (PRs #46, #49 e #50). Os adaptadores PubMed e Europe PMC foram validados em smoke test real e habilitados na configuração; a descoberta agendada seguinte deve confirmar seu comportamento conjunto em uma execução completa.

O pacote contém somente metadados bibliográficos, identificadores, links, proveniência e informações de acesso/licença quando verificadas. Não inclui abstracts/resumos nem textos integrais de terceiros (D-014). A leitura das publicações originais e a síntese autoral continuam obrigatórias e humanas.

A integração Gemini Notebook/NotebookLM permanece apenas como histórico documental por D-016. Não faz parte do fluxo audiovisual ativo e não deve ser retomada como etapa de produção.

O fluxo audiovisual ativo para Shorts é HyperFrames local. O adaptador scripts/build_hyperframes_short.py e o runner scripts/render_hyperframes_short.sh, documentados em docs/hyperframes-integration.md, convertem o roteiro/storyboard em projeto HTML 1080×1920, narração, transcrição local por palavra, captions.srt alinhado, manifesto, snapshots e MP4 de revisão. Na branch do PR #63, o runner foi atualizado para usar a TTS nativa do HyperFrames CLI 0.10.15 (Kokoro-82M, voz feminina pt-BR pf_dora) e transcrição local Whisper tiny/pt; o adaptador alinha falas e cenas por timestamps, exige correspondência mínima de 80% e interrompe o render se o alinhamento for insuficiente. A cadeia ponta a ponta foi validada no head atual do PR #63 pela execução HyperFrames validation #140 (sucesso) e Build site #524 (sucesso). O runner gerou e verificou MP4 1080×1920/30 fps, 41,3 s e 2,8 MB; a TTS pt-BR `pf_dora` foi confirmada pelo runner, a transcrição Whisper tiny/pt atingiu 91,6% de correspondência e o HyperFrames check reportou zero erros/avisos nas sete áreas verificadas. O runner apagou o MP4 e os arquivos temporários; nenhum artefato/URL público foi criado. A voz ainda não passou por aprovação auditiva humana. O PR #63 permanece draft e não integrado à main. O canal vidIQ `@2exlab` está ativo e com `canPublish=true`. Próxima etapa: obter o MP4 por transferência privada, importá-lo no vidIQ e enviá-lo ao canal como Privado, sem agendamento. Nenhum upload foi realizado.


## Princípio editorial permanente — paralelo ciência e tecnologia (D-012)

Em todo o 2ex-lab, estabelecer um paralelo entre ciência e tecnologia sempre que for pertinente à pauta e às necessidades das pessoas — sem forçar conexões artificiais. A ciência e as evidências sustentam as afirmações; UX, acessibilidade, tecnologias assistivas, ferramentas digitais e IA entram como possibilidades de aplicação e suporte. Recomendações devem ser contextuais, discretas e não invasivas, com limites, riscos, privacidade, custos e alternativas não digitais explicitados. Não presumir benefício universal nem atribuir eficácia clínica sem evidência apropriada.

A experiência profissional do fundador em UX, gestão de sistemas e tecnologia pode ser apresentada como perspectiva profissional aplicada, claramente separada de evidência científica e de autoridade clínica. Não inventar credenciais nem falar em nome das pessoas neurodivergentes; a experiência humana deve orientar as perguntas e a avaliação.

## Direção de arte audiovisual — baseline confirmado (2026-12-03)

A identidade visual audiovisual é regida pelo Brand Kit v2 medido a partir do site em 2026-12-04: sete tokens cromáticos, Inter 700/400, nove estilos tipográficos, quatro medidas de espaçamento, quatro componentes e logo logo-dark.png. A paleta anterior azul-marinho/azul-petróleo/âmbar foi substituída pela D-018. Especificação: docs/brand-guidelines.md; aplicação audiovisual: seção 15 de docs/audiovisual-editorial.md.

## Decisões operacionais atuais — 2026-12-04

- Shorts são o formato audiovisual principal do canal; documentários completos são complementares.
- HyperFrames é o centro de produção/composição. O fundador obteve um Short satisfatório no Claude usando fundo bege claro monocromático, textos tipográficos, narração e legendas de alta qualidade. A descrição é a referência operacional disponível; o arquivo não foi inspecionado nesta sessão.
- Padrão de Shorts: minimalismo editorial, legibilidade móvel, contraste, ritmo confortável, legendas revisadas e sincronizadas. Não inserir elementos visuais por decoração.
- A identidade documental D-013 permanece separada; o fundo bege minimalista não substitui automaticamente a direção de arte dos documentários.
- NotebookLM pausado por decisão do fundador. Integração e pacote já existentes são históricos, não etapas ativas; não remover nem executar sem nova decisão.
- Operação: investimento financeiro zero, sem Vercel, baixa fricção, fundador individual com responsabilidades familiares prioritárias e disponibilidade fragmentada/assíncrona. Revisão humana e autorização explícita antes de publicar.
- SEO/GEO: estratégia de cauda longa baseada em métricas reais e análise de SERP, com prioridade para demanda relevante, baixa dificuldade orgânica e intenção informacional alinhada ao projeto. Ver docs/seo-geo-strategy.md.


## Brand Kit v2 — estado confirmado (D-018, 2026-12-04)

O fundador compartilhou o conteúdo do painel Brand guidelines v2, que declara valores medidos a partir de 2exlab.github.io e normativos. O guia foi transcrito em docs/brand-guidelines.md. Para audiovisual, o fundo padrão dos Shorts é brand-light #EFCD92; tipografia Inter 700/400; texto ink #1D2321, texto secundário ink-muted #555F59, fundos alternativos canvas #FFFFFF e surface #F6F7F5, acentos brand-accent #1B5E41 e accent #075C3B. Os estilos, escalas, espaçamentos e componentes completos estão no guia.

O painel identifica o logo logo-dark.png, mas esta referência não comprova que o arquivo esteja no repositório. Registra zero clipes de áudio e zero screenshots de produto. O item canvas-0 · ink #111111 permanece sem interpretação até confirmação. A documentação não alterou o CSS do site, não fez deploy e não publicou conteúdo.

## Upload privado ao YouTube — estado vigente (D-019/D-020, 2026-12-05)

O primeiro envio para avaliação deve usar a conexão vidIQ já ativa do canal @2exlab, exclusivamente como ponte de importação/publicação. Não criar artefatos ou URLs públicos. O rascunho do YouTube deve usar privacidade Privado, sem agendamento e sem destinos adicionais. A autorização atual cobre o upload privado para revisão; mudança para Público exige aprovação explícita posterior. O método de upload ainda não foi executado; a conexão ativa não é prova de upload. Referência: docs/youtube-private-review.md.
