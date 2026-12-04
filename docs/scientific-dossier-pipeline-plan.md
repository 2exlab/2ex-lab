# Plano técnico — dossiês científicos e pacotes editoriais (D-011)

**Estado:** Fases A–D integradas; geração de pacote validada. A integração Gemini Notebook/NotebookLM do PR #60 está pausada por D-016 e não deve ser executada. O adaptador local HyperFrames para Shorts está em desenvolvimento no PR #63; renderização real ainda pendente. Não autoriza publicação de conteúdo científico ou audiovisual.  
**Baseline verificada:** `main` após PR #60: `264cd019dafdbb97464d9ba6f1638c9140feca27`.

## 1. Objetivo

Evoluir a automação já existente para uma esteira única, rastreável e reutilizável por artigos e audiovisual:

`descoberta → normalização → deduplicação → verificação bibliográfica/acesso → seleção editorial → dossiê → pacote por pauta/episódio → revisão humana`.

O fundador deve intervir principalmente na seleção da pauta e na revisão/aprovação do pacote final. A automação prepara evidências e materiais de trabalho; não determina qualidade científica, não escreve conclusões como fatos e não publica.

## 2. Estado real que deve ser preservado

- `config/research-topics.json`: 18 tópicos editoriais, janela de 30 dias e limite de 15 registros por tópico.
- `scripts/discover_research.py`: OpenAlex é a fonte primária de descoberta; Crossref atualmente só enriquece/corroborar registros já encontrados no OpenAlex. Resultados exclusivos do Crossref são ignorados para evitar candidatos pouco pertinentes.
- `.github/workflows/discover-research.yml`: execução agendada semanal e manual; cria PR para revisão do inbox.
- `scripts/prepare_synthesis.py` e `.github/workflows/prepare-synthesis.yml`: geram um Markdown por registro selecionado editorialmente, preservam dossiês já editados e aceitam DOIs opcionais no disparo manual.
- `docs/evidence-dossiers.md`: define o dossiê como documento de trabalho, separado do conteúdo Astro; o gerador não copia abstracts nem texto integral.
- Na inspeção da `main` desta proposta, os caminhos `data/discovery/inbox.json` e `data/discovery/research-topics.json` não estavam versionados. O script usa `config/research-topics.json` como configuração e cria o inbox quando a descoberta é executada. Não presumir que o inbox existe antes do workflow.

Não criar uma segunda implementação de descoberta, outro cadastro de tópicos ou uma segunda máquina de estados editoriais.

## 3. Arquitetura proposta

### 3.1 Adaptadores de fontes

Manter adaptadores pequenos, independentes e tolerantes a falhas:

1. **OpenAlex — descoberta geral primária existente.** Preservar consultas por tópico e limites atuais até haver teste comparativo.
2. **Crossref — enriquecimento bibliográfico existente.** Continuar usando DOI e metadados para confirmar/enriquecer registros; não transformar resultados isolados em candidatos sem uma regra editorial validada.
3. **PubMed — descoberta/corroboração biomédica.** Usar NCBI E-utilities, com consultas em lote, identificação do software e respeito ao limite público de até 3 requisições por segundo sem API key. Não criar nem exigir API key paga.
4. **Europe PMC — descoberta complementar e verificação de disponibilidade.** Consultar REST API para metadados, identificadores e estado de acesso; usar relações DOI/PMID/PMCID para reconciliar registros. Europe PMC inclui conteúdo indexado pelo PubMed e fontes adicionais: resultados coincidentes não são estudos independentes.

Cada adaptador deve devolver registros normalizados e avisos próprios. Falha em um provedor não descarta resultados dos demais. A execução só deve falhar sem substituir o inbox quando todos os provedores de descoberta configurados falharem ou quando a resposta não puder ser validada. Crossref, quando usado apenas como enriquecedor, não conta como provedor de descoberta independente.

### 3.2 Contrato de registro normalizado

Evoluir o registro atual sem descartar campos nem decisões editoriais existentes. Campos propostos:

- **Identificadores:** DOI normalizado, OpenAlex ID, PMID e PMCID, quando disponíveis.
- **Bibliografia:** título, autores, periódico/fonte, data, tipo de publicação e URL primária.
- **Proveniência:** bases que retornaram o registro, identificador da consulta/tópico, data/hora da coleta e URLs de origem.
- **Acesso:** indicação OA, URL de texto integral quando fornecida pela fonte, licença declarada, URL da licença e data da verificação. Valor ausente deve permanecer explicitamente desconhecido, nunca inferido.
- **Estado editorial:** preservar `discovered`, `selected-for-synthesis` e estados já documentados; seleção humana nunca pode ser sobrescrita por uma atualização de API.
- **Avisos:** erros parciais, conflitos entre metadados e campos não confirmados.

Deduplicação por DOI (chave prioritária), PMID, PMCID e OpenAlex ID; usar título normalizado + ano apenas como candidato a correspondência, exigindo regra conservadora para não fundir artigos distintos. Preservar todas as fontes e tópicos associados ao registro consolidado.

### 3.3 Verificação e dossiê

O dossiê existente continua sendo a unidade de revisão científica. Evoluções devem acrescentar proveniência por campo e links diretos, não preencher automaticamente resultados, limitações ou conclusões a partir de metadados, contagem de citações ou resumos gerados.

Checklist mínimo:
- confirmar título, autores, data, DOI/PMID/PMCID e periódico na fonte primária;
- classificar tipo de estudo e situação de revisão por pares;
- verificar correções, retratações, financiamento e conflitos;
- registrar população, método, resultados e limitações somente após consulta à publicação;
- separar explicitamente fato da fonte, interpretação editorial e lacuna;
- registrar revisor humano, data e decisão.

### 3.4 Pacote único por pauta/episódio

Após seleção editorial, gerar um único Markdown autocontido e versionado, ligado aos dossiês individuais. Deve conter:
- pergunta central, público, pilar editorial e promessa/limites;
- lista de fontes selecionadas com metadados, DOI/PMID/PMCID e links;
- síntese editorial rastreável, com cada afirmação ligada à fonte correspondente;
- divergências, limitações, lacunas e nível de confiança qualitativo justificado;
- estrutura narrativa e roteiro autoral em linguagem falada;
- instruções de produção para o formato escolhido, sem tratar saídas de ferramentas como evidência;
- direção de arte, plano visual, acessibilidade e checklist de revisão humana.

O pacote é material de trabalho, não página pública do site nem artigo pronto. A entrega ocorre por PR/arquivo versionado no GitHub, sem ativar Pages, previews ou serviços externos. A integração Gemini Notebook/NotebookLM e o sincronizador local do PR #60 permanecem preservados como histórico, mas estão pausados por D-016: não executar OAuth, ingestão, sincronização ou Video Overview até nova decisão expressa. A saída audiovisual ativa para Shorts é o adaptador local HyperFrames descrito em docs/hyperframes-integration.md e scripts/build_hyperframes_short.py; ele recebe roteiro/storyboard revisados, não pesquisa fontes nem valida ciência. D-014 permanece integralmente vigente: não ingerir URLs de artigos de terceiros, abstracts ou textos integrais em ferramentas de produção.

## 4. Política de abstracts, textos integrais e licenças — D-014 aprovada

**Decisão vigente:** armazenar somente metadados bibliográficos, identificadores, links para as fontes originais e informações de acesso/licença quando verificadas. Não copiar, armazenar nem republicar abstracts/resumos de terceiros ou textos integrais.

Não presumir que acesso aberto, gratuidade ou presença de um abstract em uma API conceda permissão de reprodução. Registrar a licença e sua URL apenas quando confirmadas na fonte; ausência ou ambiguidade permanece como “não verificada”. Flags OA são indicadores de acesso, não prova de licença.

O dossiê e o pacote editorial podem conter síntese original do 2ex-lab após leitura e verificação humana, com atribuição e links rastreáveis, sem reproduzir trechos protegidos. Adaptadores e geradores não devem persistir nem encaminhar abstracts ou texto integral a etapas posteriores.

Qualquer revisão dessa política exige nova decisão expressa do fundador e análise de direitos por fonte/conteúdo. A decisão está registrada em `DECISIONS.md` como D-014.

## 5. Sequência de implementação sugerida

**Fase A — contrato e testes (integrada à `main` pelo PR #46; CI e build aprovados)**
- [x] Implementar `scripts/research_records.py` com normalização de DOI, PMID, PMCID e OpenAlex ID.
- [x] Implementar deduplicação por identificadores; fallback título/ano somente com sobreposição de autores e sem identificadores conflitantes.
- [x] Remover campos de abstract/texto integral recursivamente antes de normalizar; não inferir licença a partir de flags OA.
- [x] Preservar estado editorial humano, notas, proveniência e conflitos bibliográficos.
- [x] Adicionar testes offline em `tests/test_research_records.py` e workflow CI dedicado, sem dependências externas.
- [x] Obter execução verde do workflow no PR: 14 testes offline aprovados em Python 3.12 na execução [#47243598657](https://github.com/2exlab/2exlab.github.io/actions/runs/47243598657), commit testado `d132c36`.
- [x] Corrigir as falhas encontradas durante a validação: fixture de teste, escapes das expressões regulares e ordenação determinística das fontes; ampliar cobertura para formatos inesperados, autores/tópicos textuais e licenças não verificadas/conflitantes.
- [x] Integrar a arquitetura/D-014 do PR #44 à `main` (merge `bf7e6ac`).
- [x] Integrar a Fase A pelo PR #46, baseado diretamente na `main` (merge `f72308e`).

**Fase B — adaptadores PubMed e Europe PMC (implementados, testados e ativados)**
- [x] Implementar adaptador PubMed por ESearch + ESummary, sem EFetch, com lote limitado e identificação `tool`/`email`.
- [x] Implementar adaptador Europe PMC usando exclusivamente `resultType=lite`, nunca `core`.
- [x] Aplicar timeout, retry/backoff, cache em memória por URL/consulta, limites conservadores e avisos independentes por provedor.
- [x] Integrar resultados ao fluxo existente e à deduplicação da Fase A; falha isolada não descarta os demais provedores.
- [x] Validar testes simulados no CI, incluindo falhas HTTP, respostas vazias, cache e identificadores conflitantes.
- [x] Executar o workflow manual `Scientific provider live smoke test`: 2 registros PubMed e 2 Europe PMC; deduplicação, sem conteúdo protegido, sem licença não verificada e zero persistência (run #47245397621).
- [x] Ativar `additional_providers_enabled: true` após smoke test aprovado; adaptadores habilitados na descoberta agendada.
- Nenhuma publicação.

**Fase C — dossiê enriquecido (integrada pelo PR #50)**
- [x] Acrescentar identificadores, bases de origem, proveniência, links, estado de acesso/licença e conflitos bibliográficos aos dossiês.
- [x] Manter métodos, população, resultados, limitações e conclusões como campos para preenchimento após leitura da publicação original; não inferir achados de metadados.
- [x] Preservar dossiês já existentes e suas anotações humanas.

**Fase D — pacote compartilhado para artigos e vídeos (integrada pelo PR #50)**
- [x] Criar gerador de pacote Markdown único a partir de registros selecionados e dossiês existentes.
- [x] Exigir brief editorial quando disponível; campos ausentes permanecem pendentes, sem inventar pergunta, público ou promessa.
- [x] Incluir fontes, identificadores, proveniência, links, licenças verificadas, matriz de afirmações rastreáveis e estruturas separadas para artigo e vídeo.
- [x] Preservar D-014 e os portões independentes de revisão humana; não criar página pública, publicar ou agendar.

**Fase E — validação operacional (pacote validado; NotebookLM pausado por D-016)**
- [x] Executar descoberta real controlada: inbox de 229 registros, sem warnings, em [run #47248641894](https://github.com/2exlab/2exlab.github.io/actions/runs/47248641894). O estudo Lesecq (2026) ficou fora da janela de 30 dias e foi adicionado por backfill editorial manual no PR #53; não atribuir essa pauta à descoberta automática.
- [x] Selecionar editorialmente uma amostra real: Lesecq et al. (2026), DOI 10.1002/dys.70050; metadados selecionados, dossiê e limites revisados.
- [x] Executar o ponto de entrada real de `scripts/build_editorial_package.py` com os metadados selecionados; verificar DOI/PMID/PMCID, proveniência, links, licença não verificada, conflito de datas e ausência de conteúdo protegido.
- [x] Corrigir o gerador para preservar conflitos bibliográficos em vez de omiti-los; a diferença entre publicação online (2026-10-15) e fascículo (2026-11) permanece visível.
- [x] Integrar suíte offline ao build; 39 testes aprovados, incluindo geração real com fixture derivada do registro selecionado, em [execução #47259879103](https://github.com/2exlab/2exlab.github.io/actions/runs/47259879103).
- [x] Revisar o pacote audiovisual e integrar o sincronizador oficial Gemini Notebook, com dry-run por padrão, OAuth local e D-014; PR #60.
- Pausado por D-016: não executar OAuth, sincronização, importação de fontes ou Video Overview até nova decisão expressa do fundador.
- Próximo portão audiovisual ativo: validar o template/adaptador HyperFrames do PR #63 com lint/check, render local e inspeção humana em tela móvel.

## 6. Critérios de aceite

- Nenhuma fonte isolada indisponível interrompe os demais adaptadores.
- Falha total não substitui o inbox existente.
- Nenhum registro duplicado por DOI/PMID/PMCID/OpenAlex ID; correspondência por título é conservadora.
- Nenhuma decisão editorial humana é sobrescrita pela sincronização.
- Cada campo bibliográfico mantém proveniência ou estado explícito de não verificado.
- Nenhum abstract/texto integral é copiado até decisão registrada e licença compatível verificada; o contrato remove esses campos recursivamente.
- Dossiês e pacotes não entram na coleção de conteúdo público Astro.
- Build, validações e testes offline passam; consulta externa é pequena e controlada.
- Revisão humana continua obrigatória; nenhum artigo/vídeo é publicado ou agendado automaticamente.

## 7. Riscos e limites

- PubMed e Europe PMC têm sobreposição; contagens de resultados não devem ser somadas como estudos distintos.
- Metadados divergentes entre bases exigem conservar valores e proveniência, não escolher silenciosamente um vencedor.
- Flags OA não substituem a leitura da licença específica.
- Limites gratuitos e condições dos serviços devem ser rechecados na data da implementação.
- O pacote em repositório público não deve conter dados pessoais, material restrito ou texto protegido sem autorização.
- O cron agendado deve permanecer econômico e com limites conservadores; não adicionar dependências, serviços, secrets ou cobrança sem necessidade demonstrada.

## 8. Referências técnicas oficiais consultadas em 03/12/2026

- NCBI E-utilities — uso, identificação do software e limites: https://eutilities.github.io/site/API_Key/usageandkey/
- NCBI — políticas para chamadas programáticas: https://www.ncbi.nlm.nih.gov/home/about/policies/
- Europe PMC — REST API e cobertura: https://dev.europepmc.org/RestfulWebService
- Europe PMC — subconjunto Open Access e licenças: https://dev.europepmc.org/downloads/openaccess
- Crossref — autenticação, polite pool e limites: https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication
- OpenAlex — API e autenticação: https://help.openalex.org/api/authentication/

---
**Próximo portão:** confirmar a execução agendada conjunta dos provedores científicos e validar a renderização real do adaptador HyperFrames para Shorts. A autenticação e a primeira sincronização Gemini Notebook permanecem pausadas por D-016. O inbox completo de descoberta continua em PR #52 (não integrado); a seleção Lesecq foi backfill manual em PR #53. A integração técnica não autoriza ingestão de fontes de terceiros, publicação automática ou publicação de vídeo.

**Controle de revisão:** arquitetura/D-014 no PR #44; Fase A no PR #46; Fase B no PR #49; Fases C/D no PR #50.
