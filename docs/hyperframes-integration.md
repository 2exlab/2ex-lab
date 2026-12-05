# Integração local HyperFrames — 2ex-lab

**Estado:** validação ponta a ponta concluída com sucesso na execução HyperFrames #140 (2026-12-05): TTS pt-BR `pf_dora`, Whisper tiny/pt, alinhamento 91,6%, HyperFrames check sem erros/avisos e MP4 1080×1920/30 fps, 41,3 s. O runner remove o MP4 após a verificação; transferência privada e revisão humana continuam pendentes.
**Escopo:** YouTube Shorts, vertical 9:16, com Brand Kit v2.
**Decisões:** D-014, D-015, D-016 e D-018.

## Objetivo

Transformar o roteiro e a tabela de texto em tela de um Short em um projeto HyperFrames local, com narração e legendas sincronizadas. A esteira científica continua sendo a fonte dos metadados, das fontes e da pauta; o adaptador só faz composição audiovisual. Não lê nem copia abstracts ou textos integrais de terceiros.

## Fluxo automatizado

1. A esteira científica prepara o pacote editorial compartilhado.
2. A revisão humana aprova o roteiro e o storyboard do Short.
3. O adaptador extrai as falas e cria `narration.txt`.
4. A CLI nativa do HyperFrames gera a narração localmente com Kokoro-82M, sem API ou envio do áudio.
5. A CLI nativa transcreve a própria narração com Whisper local em português e produz `transcript.json` com tempos por palavra.
6. O adaptador compara as palavras reconhecidas com o roteiro. Exige correspondência mínima de 80%; se a transcrição divergir demais, interrompe o render para evitar sincronização falsa.
7. Os tempos das palavras determinam as transições entre cenas e o `captions.srt`, mantendo o texto autoral do roteiro em vez de publicar possíveis erros do ASR.
8. HyperFrames verifica, captura snapshots e renderiza o MP4.
9. A revisão humana avalia voz, pronúncia, ritmo, legibilidade, áudio, legendas e vídeo antes de qualquer publicação.

A coluna “Fala correspondente” mapeia integralmente cada trecho do roteiro às telas. O gerador verifica que as falas mapeadas preservam o roteiro original, na mesma ordem, sem omissões ou acréscimos.

## Narração e transcrição locais

O runner usa por padrão:
- **TTS:** `hyperframes tts`, Kokoro-82M local.
- **Voz:** `pf_dora`, feminina, português brasileiro.
- **Velocidade inicial:** 0,95; ajuste técnico reversível por `HYPERFRAMES_TTS_SPEED`.
- **ASR/alinhamento:** `hyperframes transcribe`, Whisper `tiny`, idioma `pt`, execução local.
- **Privacidade:** não usa API, chave, conta ou upload; os modelos e o áudio ficam no computador/runner em que o comando é executado.
- **Cache:** os modelos ficam no cache local do HyperFrames. A primeira execução exige internet e espaço em disco. Kokoro-82M baixa um modelo de aproximadamente 326 MB e um pacote de vozes de aproximadamente 28 MB; Whisper tiny baixa aproximadamente 78 MB. O runtime Python `kokoro-onnx` e `soundfile` é instalado em um ambiente virtual dentro da pasta de saída, sem alterar o Python do sistema nem as dependências do site Astro. O runner verifica se a biblioteca confirmou a aplicação do fonemizador pt-BR (`langApplied=true`); se não confirmar, interrompe o render para não produzir fala com pronúncia potencialmente incorreta.

A voz `pf_dora` é uma escolha inicial para o teste automatizado, não uma aprovação editorial de qualidade. Não declarar a narração final aprovada sem escuta humana. A opção `HYPERFRAMES_TTS_VOICE` permite substituir a voz em uma execução local, sem alterar o código.

Para usar uma gravação própria, passe-a como segundo argumento do runner. A transcrição e o alinhamento continuam automáticos:

```bash
bash scripts/render_hyperframes_short.sh artifacts/hyperframes/short-001 /caminho/narracao.wav
```

## Execução

Requisitos do render local: Bash, Python 3.10+, Node.js >=22.19.0, FFmpeg/FFprobe e conexão à internet para baixar a CLI, navegador e modelos.

Um comando gera narração (se não foi fornecida), transcrição, alinhamento, diagnóstico, snapshots e MP4:

```bash
bash scripts/render_hyperframes_short.sh
```

Saída padrão:
- MP4: `artifacts/hyperframes/short-001/renders/short-001-review.mp4`
- Narração: `assets/voiceover.wav`
- Transcrição normalizada por palavra: `transcript.json`
- Legendas em português baseadas no roteiro: `captions.srt`
- Relatórios: `reports/doctor.json`, `reports/tts.json`, `reports/transcribe.json` e `reports/check.json`

Para gerar apenas a composição textual sem áudio:

```bash
python scripts/build_hyperframes_short.py
```

O diretório de saída é ignorado pelo Git e não integra o site Astro.

## HyperFrames

CLI fixada em `0.10.15`, sem dependência no projeto Astro:

- `npx --yes hyperframes@0.10.15 tts`
- `npx --yes hyperframes@0.10.15 transcribe`
- `npx --yes hyperframes@0.10.15 doctor --json`
- `npx --yes hyperframes@0.10.15 check --json --safe-zone shorts --at-transitions`
- `npx --yes hyperframes@0.10.15 snapshot --at 0,3,8`
- `npx --yes hyperframes@0.10.15 render --quality draft --output renders/short-001-review.mp4`

A documentação oficial descreve TTS local com Kokoro, transcrição local com marcação temporal por palavra e exportação de legendas. O adaptador usa a saída normalizada da transcrição para alinhar as falas do roteiro.

## Identidade visual

- Quadro 1080×1920, 30 fps.
- Fundo brand-light #EFCD92.
- Texto principal e legendas: ink #1D2321.
- Acento brand-accent #1B5E41.
- Inter 400/700; display 72 px; eyebrow e legenda 28 px.
- Margens horizontais de 20% e padding inferior de 18%.
- Sem B-roll, imagens externas, textura ou ornamentos.
- Animação tipográfica curta e discreta, sem cortes rápidos; pausas estáticas intencionais marcadas com `data-hold`.

O GSAP 3.14.2 é carregado uma única vez por CDN fixado, conforme exigência do lint oficial. Inter é fornecida pelo runtime HyperFrames.

## Saídas

- `index.html`: composição principal.
- `compositions/scene-*.html`: subcomposições.
- `assets/voiceover.wav`: narração local.
- `transcript.json`: palavras reconhecidas com tempos.
- `captions.srt`: legendas autorais com tempos alinhados.
- `narration.txt`: texto falado extraído do roteiro.
- `production.json`: dimensões, tokens, duração, cobertura do alinhamento e portão de publicação.
- `README.md`: instruções locais.

## Limites e salvaguardas

- Não instala HyperFrames como dependência do site.
- Não usa APIs pagas, credenciais, Vercel ou NotebookLM (D-016).
- Não envia áudio ou transcrição para serviços externos.
- Não cria preview público, deploy, upload, agendamento ou publicação.
- Não altera nem publica o roteiro automaticamente; o texto em tela e as legendas usam o roteiro autoral.
- A transcrição automática serve para estimar tempos. Correspondência abaixo de 80% interrompe o processo; mesmo acima desse limiar, a sincronização e a pronúncia exigem revisão humana.
- Revisão humana e autorização explícita continuam obrigatórias.
- D-014 continua impedindo cópia de abstracts e textos integrais de terceiros.

## Validação pendente

HyperFrames validation #89 validou a composição visual silenciosa anterior: 1080×1920/30 fps, aproximadamente 53,2 s, zero erros/avisos de lint, runtime, layout, movimento e contraste. Essa validação não comprova a nova cadeia TTS → ASR → alinhamento. O workflow desta branch foi ampliado para executar testes offline, gerar narração e transcrição locais, validar o alinhamento e renderizar em runner efêmero. A execução ponta a ponta ainda precisa passar. O MP4 e os modelos temporários do runner não são publicados como artefatos; o projeto é removido ao final.

## Referências oficiais

- https://github.com/heygen-com/hyperframes
- https://github.com/heygen-com/hyperframes/blob/v0.10.15/docs/packages/cli.mdx
- https://github.com/heygen-com/hyperframes/blob/v0.10.15/packages/cli/src/commands/tts.ts
- https://github.com/heygen-com/hyperframes/blob/v0.10.15/packages/cli/src/commands/transcribe.ts
- https://github.com/heygen-com/hyperframes/blob/v0.10.15/packages/cli/src/tts/manager.ts
