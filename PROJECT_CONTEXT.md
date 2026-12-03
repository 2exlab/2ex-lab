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

A produção audiovisual é uma frente editorial própria, submetida ao rigor científico e aos pilares D-008. Cada peça parte de pergunta central, público definido, promessa editorial honesta e dossiê de evidências; deve acrescentar valor narrativo e visual, sem ser mera leitura de artigo ou reação a tendências. Formato e duração são escolhidos caso a caso. A identidade deve ser moderna, minimalista e sofisticada, com infográficos verificáveis e acessibilidade planejada desde o roteiro. NotebookLM/Video Overview é opção de apoio, não padrão obrigatório nem fonte de autoridade. Primeiro validar um episódio principal; Shorts são derivados apenas quando autônomos; podcast/Spotify fica para etapa posterior. Toda peça exige revisão humana própria e autorização explícita antes de publicar/agendar. Investimento financeiro permanece zero. Norma detalhada: [docs/audiovisual-editorial.md](docs/audiovisual-editorial.md).


## Requisito operacional vigente — pesquisa integrada ao NotebookLM (D-011)

O 2ex-lab deve construir uma esteira automatizada de descoberta (Crossref, OpenAlex, PubMed, Europe PMC), seleção/deduplicação, verificação e geração de dossiês científicos. Para audiovisual, a mesma esteira deve produzir um pacote editorial por episódio — fontes, DOI/URLs, resumos, textos integrais OA disponíveis, limitações, pergunta central, público, promessa, roteiro, prompt e direção visual — em uma única página/link para inclusão simples no NotebookLM. A prioridade é construir primeiro a infraestrutura compartilhada de pesquisa e dossiês, reutilizável por artigos e vídeos. A inclusão direta no NotebookLM só pode usar API oficial, gratuita e autorizada; até lá, usar importação manual de um único pacote. Não exigir organização manual de múltiplas fontes pelo fundador. Sem custo, integrações não oficiais ou publicação automática; revisão humana e autorização explícita permanecem obrigatórias.

## Princípio editorial permanente — paralelo ciência e tecnologia (D-012)

Em todo o 2ex-lab, estabelecer um paralelo entre ciência e tecnologia sempre que for pertinente à pauta e às necessidades das pessoas — sem forçar conexões artificiais. A ciência e as evidências sustentam as afirmações; UX, acessibilidade, tecnologias assistivas, ferramentas digitais e IA entram como possibilidades de aplicação e suporte. Recomendações devem ser contextuais, discretas e não invasivas, com limites, riscos, privacidade, custos e alternativas não digitais explicitados. Não presumir benefício universal nem atribuir eficácia clínica sem evidência apropriada.

A experiência profissional do fundador em UX, gestão de sistemas e tecnologia pode ser apresentada como perspectiva profissional aplicada, claramente separada de evidência científica e de autoridade clínica. Não inventar credenciais nem falar em nome das pessoas neurodivergentes; a experiência humana deve orientar as perguntas e a avaliação.

## Direção de arte audiovisual — baseline confirmado (2026-12-03)

A identidade visual dos vídeos deve manter continuidade a partir da imagem-mestra enviada pelo fundador: estética editorial científica moderna, minimalista e sofisticada; paleta azul-marinho profundo, azul-petróleo e âmbar; tipografia limpa; composição arejada; infográficos verificáveis; tom acolhedor e adulto. A gramática exata de contornos, formas, textura, proporções e códigos HEX depende da inspeção do arquivo original e não deve ser inventada. Norma: seção 13 de docs/audiovisual-editorial.md.