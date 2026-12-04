# Integração local HyperFrames — 2ex-lab

**Estado:** adaptador inicial implementado em branch; renderização real ainda não validada.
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

Na raiz do repositório, com Python 3.10+:

python scripts/build_hyperframes_short.py

A saída padrão fica em artifacts/hyperframes/short-001/. Para gerar em outro local:

python scripts/build_hyperframes_short.py --output caminho/para/projeto

Para incorporar uma narração gravada localmente:

python scripts/build_hyperframes_short.py --voiceover caminho/para/narracao.wav

O adaptador não sintetiza voz. Sem arquivo de narração, a saída é uma prévia visual silenciosa. Com narração, ffprobe mede a duração e o script estima a distribuição das falas proporcionalmente ao texto; isso não equivale a alinhamento fonético e exige revisão/sincronização humana.

## HyperFrames

Requisitos do render local: Node.js 22+, FFmpeg e navegador headless compatível. O CLI oficial pode ser chamado sem dependência no Astro:

- npx hyperframes doctor
- npx hyperframes preview
- npx hyperframes lint
- npx hyperframes check
- npx hyperframes snapshot --at 0,3,8
- npx --yes hyperframes@0.10.15 render --quality draft --output renders/short-001-review.mp4

A documentação oficial informa que o projeto pode ser composto por um index.html com uma composição HTML, que o CLI verifica com lint/check e que renderiza MP4 localmente. Consultar a versão instalada com npx hyperframes --help; não fixar comandos/flags sem validar a versão usada.

## Identidade visual

- Quadro 1080×1920, 30 fps.
- Fundo brand-light #EFCD92.
- Texto principal e legendas: ink #1D2321. O token ink-muted #555F59 tem contraste aproximado de 4,36:1 sobre brand-light, abaixo de 4,5:1 para texto comum; por isso não é usado nas legendas desta composição. brand-accent #1B5E41 tem contraste aproximado de 5,07:1.
- Acento brand-accent #1B5E41.
- Inter 700/400; o projeto usa Inter com fallback local.
- Sem B-roll, imagens externas, textura ou ornamentos.
- Animação tipográfica curta e discreta, sem cortes rápidos.

O HTML usa Inter 400/700 e GSAP fornecidos pelo runtime HyperFrames, sem chamadas a Google Fonts, jsDelivr ou outros CDNs. Isso reduz dependências externas e torna o render menos sensível à rede. O root da composição usa id="short-001" igual a data-composition-id e à chave window.__timelines["short-001"], conforme o contrato oficial; divergências causam espera de 45 s por cena e quadros estáticos.

## Saídas

- index.html: composição HyperFrames.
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

A suíte offline verifica extração do roteiro/storyboard, estrutura vertical, tokens, SRT, escape de HTML e bloqueio de storyboard desalinhado. A validação autoritativa do HyperFrames ainda depende de executar doctor, lint, check, snapshot e render em uma máquina com Node.js/FFmpeg, seguida de inspeção em tela móvel. Não declarar o vídeo concluído antes disso.

## CI sem preview público

O workflow específico só roda quando arquivos do adaptador, do Short ou do Brand Kit mudam (ou por disparo manual). Usa runners padrão do GitHub Actions em repositório público, sem serviço adicional ou cobrança de runner; não faz upload de artefatos. Documentação de cobrança: https://docs.github.com/en/actions/concepts/billing-and-usage.

## Referências oficiais

- https://github.com/heygen-com/hyperframes
- https://github.com/heygen-com/hyperframes/blob/main/docs/packages/cli.mdx
- https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/compositions.mdx
- https://github.com/heygen-com/hyperframes/blob/main/docs/guides/rendering.mdx
