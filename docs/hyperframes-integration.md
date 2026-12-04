# Integração local HyperFrames — 2ex-lab

**Estado:** adaptador inicial implementado em branch; renderização silenciosa validada em CI (53,2 s, 1080×1920); inspeção humana do vídeo/frames e narração final ainda pendentes.
**Escopo:** YouTube Shorts, vertical 9:16, com o Brand Kit v2.
**Decisões:** D-014, D-015, D-016 e D-018.

## Objetivo

Transformar o roteiro e a tabela de texto em tela do documento editorial de um Short em um projeto HyperFrames local. O pipeline científico continua sendo a fonte dos metadados, das fontes e da pauta; este adaptador só faz composição audiovisual. Não lê nem copia abstracts ou textos integrais de terceiros.

## Caminho de menor fricção

1. A esteira científica prepara o pacote editorial compartilhado.
2. A revisão humana aprova o roteiro e o storyboard do Short.
3. Um comando Python gera o projeto HyperFrames a partir do Markdown.
4. HyperFrames abre, verifica e renderiza localmente.
5. O fundador revisa o MP4, áudio, legendas, acessibilidade e metadados.
6. Publicação só ocorre após autorização expressa.

O adaptador lê a seção 2 (roteiro falado) e a tabela da seção 3 (texto em tela) de docs/shorts/short-001-o-que-e-dupla-excepcionalidade.md. A coluna Fala correspondente explicita a fala associada a cada tela e permite que um bloco falado alimente mais de uma tela (como as unidades 5 e 6). O gerador verifica que as falas mapeadas preservam integralmente o roteiro original, na mesma ordem, sem omissões ou acréscimos.

## Execução

Na raiz do repositório, com Bash, Python 3, Node.js >=22.19.0, FFmpeg/FFprobe e conexão à internet para baixar a CLI/navegador e o GSAP fixado:

```bash
bash scripts/render_hyperframes_short.sh
```

Para usar uma gravação local como narração, informe primeiro a pasta de saída e depois o arquivo de áudio:

```bash
bash scripts/render_hyperframes_short.sh artifacts/hyperframes/short-001 /caminho/narracao.wav
```

Esse único comando gera o projeto, verifica dependências, executa check (que já inclui lint, runtime, layout, movimento e contraste), captura snapshots, renderiza o MP4 e confirma dimensões/duração. O vídeo de revisão fica em artifacts/hyperframes/short-001/renders/short-001-review.mp4; os relatórios doctor.json e check.json ficam em reports/ para inspeção. O diretório é ignorado pelo Git. Não há upload, compartilhamento, preview público ou publicação.

Para gerar apenas o projeto, sem renderizar:

```bash
python scripts/build_hyperframes_short.py
```

A saída padrão fica em artifacts/hyperframes/short-001/. Para gerar em outro local:

python scripts/build_hyperframes_short.py --output caminho/para/projeto

Para incorporar uma narração gravada localmente:

python scripts/build_hyperframes_short.py --voiceover caminho/para/narracao.wav

O adaptador não sintetiza voz. Sem arquivo de narração, a saída é uma prévia visual silenciosa. Com narração, ffprobe mede a duração e o script estima a distribuição das falas proporcionalmente ao texto; isso não equivale a alinhamento fonético e exige revisão/sincronização humana.

## HyperFrames

Requisitos do render local: Node.js >=22.19.0, FFmpeg/FFprobe e Chrome fixado pelo CLI. O CLI oficial pode ser chamado sem dependência no Astro:

- export HYPERFRAMES_NO_TELEMETRY=1
- npx --yes hyperframes@0.10.15 browser ensure
- npx --yes hyperframes@0.10.15 doctor --json
- npx --yes hyperframes@0.10.15 check --json --safe-zone shorts --at-transitions
- npx --yes hyperframes@0.10.15 snapshot --at 0,3,8
- npx --yes hyperframes@0.10.15 render --quality draft --output renders/short-001-review.mp4

A documentação oficial informa que o projeto pode ser composto por um index.html com uma composição HTML, que o CLI verifica com lint/check e que renderiza MP4 localmente. Consultar a versão instalada com npx hyperframes --help; não fixar comandos/flags sem validar a versão usada.

## Identidade visual

- Quadro 1080×1920, 30 fps.
- Fundo brand-light #EFCD92.
- Texto principal e legendas: ink #1D2321. O token ink-muted #555F59 tem contraste aproximado de 4,36:1 sobre brand-light, abaixo de 4,5:1 para texto comum; por isso não é usado nas legendas desta composição. brand-accent #1B5E41 tem contraste aproximado de 5,07:1.
- Acento brand-accent #1B5E41.
- Inter 700/400; display 72 px (6,67% da largura) para títulos longos caberem na zona segura; eyebrow, legenda e assinatura usam 28 px (2,6%), piso de legibilidade identificado pelo verificador HyperFrames. São adaptações de composição vertical para mobile; o Brand Kit v2 normativo permanece intacto.
- Sem B-roll, imagens externas, textura ou ornamentos.
- Margens horizontais de 20% e padding inferior de 18% para elevar o bloco de leitura. A assinatura institucional não é repetida em cada cena; aparece apenas no último quadro como parte do texto principal do storyboard. O título da primeira cena já está visível em 0 s para compor o primeiro frame/thumbnail; as demais cenas mantêm entrada tipográfica discreta.
- Animação tipográfica curta e discreta, sem cortes rápidos. As telas mantêm pausas estáticas intencionais, marcadas com data-hold para o verificador não tratá-las como falhas de movimento.

Inter 400/700 é fornecida pelo runtime HyperFrames. O GSAP é carregado por um único script CDN com versão fixada em 3.14.2, requisito verificado pelo lint oficial; não há chamadas a Google Fonts. Essa dependência exige rede no render, mas não conta, chave ou pagamento. O root da composição usa id="short-001" igual a data-composition-id e à chave window.__timelines["short-001"]. Cada tela é uma subcomposição em compositions/, com o id do host, data-composition-id interno e chave de timeline coincidentes, conforme o contrato oficial. Os tokens de marca são declarados uma vez no :root do index.html e herdados pelas nove telas. Os testes offline validam a presença desses tokens no documento raiz e os estilos de cada cena no respectivo arquivo de subcomposição. O GSAP é carregado uma única vez no index.html por CDN com versão fixada porque o lint oficial exige o script explícito; a composição não duplica a biblioteca por cena.

## Saídas

- index.html: composição principal HyperFrames.
- compositions/scene-*.html: uma subcomposição independente por tela.
- captions.srt: legendas com tempos estimados.
- production.json: dimensões, tokens, número de cenas, estado da narração e portão de publicação.
- README.md: instruções locais.

O diretório de saída é ignorado pelo Git e não integra o site Astro.

## Limites e salvaguardas

- Não instala HyperFrames como dependência do site.
- Não cria preview público, deploy, serviço, conta, API key ou billing.
- Não usa Vercel nem NotebookLM (D-016).
- Não faz upload, agendamento ou publicação.
- Não gera narração ou imagens por IA.
- Tempos de legenda são estimativas, não sincronização final.
- Revisão humana obrigatória; publicação não autorizada por padrão.
- D-014 continua impedindo cópia de abstracts e textos integrais de terceiros.

## Validação pendente

A suíte offline verifica extração do roteiro/storyboard, estrutura vertical, tokens, SRT, escape de HTML e bloqueio de storyboard desalinhado. O workflow HyperFrames validation #30 concluiu doctor, check (com lint integrado), contraste/layout/safe areas/transições, snapshot e render em runner efêmero. O MP4 silencioso teve 53,2 s, passou na verificação de 1080×1920 e foi apagado ao fim do job; nenhum artefato foi enviado. A validação humana em tela móvel, a inclusão de narração real e a sincronização final das legendas continuam obrigatórias. O primeiro relatório apontou avisos de texto abaixo de 28 px e pausas estáticas; o template foi ajustado para 28 px, data-hold, margens laterais de 20% e padding inferior de 18%. A assinatura repetida em cada cena foi removida; a assinatura do storyboard permanece no quadro final. A prévia continua sem áudio por intenção. HyperFrames validation #79 confirmou zero erros/avisos de layout, movimento, contraste, runtime e lint após remover a assinatura repetida. O relatório ainda apontou first_frame_empty (corrigido no head seguinte para mostrar o título em 0 s) e film_silent (esperado na prévia sem narração). Não declarar o vídeo concluído antes disso.

## CI sem preview público

O workflow específico só roda quando arquivos do adaptador, do Short ou do Brand Kit mudam (ou por disparo manual). Usa runners padrão do GitHub Actions em repositório público, sem serviço adicional ou cobrança de runner; não faz upload de artefatos. Documentação de cobrança: https://docs.github.com/en/actions/concepts/billing-and-usage.

## Referências oficiais

- https://github.com/heygen-com/hyperframes
- https://github.com/heygen-com/hyperframes/blob/main/docs/packages/cli.mdx
- https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/compositions.mdx
- https://github.com/heygen-com/hyperframes/blob/main/docs/guides/rendering.mdx
- https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-cli/references/lint-validate-inspect.md
