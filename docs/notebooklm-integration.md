# Integração segura com Gemini Notebook (NotebookLM)

**Estado:** implementação técnica histórica; PAUSADA por D-016 (2026-12-04). A integração de ingestão de fontes foi implementada, mas não deve ser executada. OAuth, importação, sincronização e geração de Video Overview permanecem suspensos até nova decisão expressa do fundador.

> **Aviso operacional:** as instruções e comandos abaixo foram preservados apenas como documentação histórica. Não executar, não solicitar credenciais e não configurar projeto Google Cloud enquanto D-016 estiver vigente. O fluxo audiovisual ativo para Shorts é HyperFrames local.

## O que mudou

O Google publicou a **Gemini Notebook API** em Public Preview, com endpoint oficial `https://notebook.googleapis.com/v1`. Durante a prévia, a API é gratuita e permite criar/listar notebooks e adicionar fontes de páginas públicas ou conteúdo Markdown. A API está disponível apenas para contas Google pessoais; contas Google Workspace ainda não são suportadas. O usuário precisa ter acessado o Gemini Notebook pelo menos uma vez com a conta que autoriza a API.

- Documentação: https://developers.google.com/notebook/docs
- Quickstart: https://developers.google.com/notebook/docs/quickstart
- Autenticação: https://developers.google.com/notebook/docs/authentication
- Fontes e limites: https://developers.google.com/notebook/docs/sources
- Limites e cotas: https://developers.google.com/notebook/docs/rate-limits
- Roadmap: https://developers.google.com/notebook/docs/roadmap

## Limite D-014: o que pode ser enviado

O sincronizador envia somente:
1. O pacote editorial Markdown autoral do 2ex-lab, com sínteses originais, roteiro, direção visual, metadados e links bibliográficos.
2. O artigo autoral publicado no site do 2ex-lab.

**Não adicionar os URLs de Wiley, PubMed ou PubMed Central como fontes separadas.** A ingestão desses endereços poderia armazenar abstracts ou texto integral de terceiros no NotebookLM, contrariando a política D-014. Eles permanecem como referências clicáveis no pacote, para consulta externa na fonte original. Não importar PDFs, abstracts, tabelas, figuras ou suplementos de terceiros.

O conteúdo recebido pelo NotebookLM é material de apoio editorial, não fonte primária independente. Toda afirmação científica deve continuar rastreável à referência original e à revisão humana.

## O que a API automatiza — e o que não automatiza

- [x] Criar notebook (opcional) ou usar um notebook existente.
- [x] Adicionar o pacote editorial em Markdown.
- [x] Adicionar o artigo autoral do 2ex-lab por URL.
- [x] Evitar duplicação pelo nome da fonte.
- [x] Acompanhar processamento até `ACTIVE` ou `FAILED`.
- [ ] Gerar Video Overview via API: ainda não disponível; geração de artefatos consta no roadmap do Google.
- [ ] Revisar e aprovar o Video Overview na interface: etapa humana obrigatória.

## Configuração histórica — não executar enquanto D-016 vigorar

A autenticação é local. Não guardar token OAuth em arquivos do repositório, GitHub Actions, issue, PR ou log.

1. Usar uma conta Google pessoal que já tenha aberto https://notebook.google.com pelo menos uma vez.
2. Criar ou selecionar um projeto no Google Cloud e habilitar `notebook.googleapis.com`.
3. Autenticar no terminal local com o escopo Notebook:
   
   ```bash
   gcloud auth application-default login --scopes="https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/notebook"
   ```

4. Definir o projeto de cota:

   ```bash
   export NOTEBOOKLM_PROJECT_ID="SEU_PROJECT_ID"
   ```

A API está gratuita durante a Public Preview, segundo a documentação oficial. Ainda assim, manter a política de R$ 0: **se o Console solicitar cartão, ativação de faturamento ou qualquer pagamento, interromper a configuração e não prosseguir.** Não ativar serviços pagos.

## Uso histórico — comandos preservados, não executar

Os comandos abaixo documentam a implementação anterior. Não executar enquanto D-016 estiver vigente.

Primeiro, o fluxo antigo previa executar o dry-run (não envia nada):

```bash
python scripts/sync_notebooklm.py \
  --manifest data/editorial-packages/youtube-episode-lesecq-2026.md \
  --notebook notebooks/SEU_NOTEBOOK_ID
```

Depois da autenticação, para enviar o pacote e o artigo do 2ex-lab:

```bash
python scripts/sync_notebooklm.py \
  --manifest data/editorial-packages/youtube-episode-lesecq-2026.md \
  --notebook notebooks/SEU_NOTEBOOK_ID \
  --apply
```

Para criar um notebook novo (somente se desejado):

```bash
python scripts/sync_notebooklm.py \
  --manifest data/editorial-packages/youtube-episode-lesecq-2026.md \
  --create-notebook \
  --apply
```

O script pode obter um token temporário via `gcloud auth application-default print-access-token`; alternativamente, aceita `NOTEBOOKLM_ACCESS_TOKEN` no ambiente. O token não é salvo. O script usa somente a biblioteca padrão do Python.

## Limitações operacionais

- A API está em Public Preview e pode mudar.
- A API exige projeto Google Cloud, OAuth com escopo `https://www.googleapis.com/auth/notebook` e cabeçalho `x-goog-user-project`.
- Durante a prévia, somente contas Google pessoais; Workspace não é suportado.
- Limite de criação de fontes: 20 por minuto por usuário; o script usa duas fontes no máximo e evita duplicatas pelo nome.
- A API não gera Video Overview ainda. Depois da ingestão, abrir o notebook na interface do Gemini Notebook e gerar o Video Overview manualmente.
- O Video Overview gerado é rascunho; revisão científica, visual, sonora, de acessibilidade e autorização humana seguem obrigatórias.
- O script não é executado pelo GitHub Actions e não usa secrets. A autenticação permanece no dispositivo do responsável.

---
D-014 preservada. A integração automatiza apenas a ingestão de conteúdo autoral e metadados, não a cópia de conteúdo científico protegido.
