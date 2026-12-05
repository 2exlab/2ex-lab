# YouTube OAuth — upload privado pelo GitHub Actions

## Objetivo e limites

O workflow `.github/workflows/youtube-private-upload.yml` renderiza o Short 001 e envia o MP4 diretamente ao YouTube pela API oficial. O status é fixado no código como `private`; não há opção para enviar como Público ou Não listado. O workflow só roda por acionamento manual e exige digitar `YES`. Não há upload de artefato para GitHub, preview público ou publicação no site.

O OAuth usa dois escopos mínimos: `https://www.googleapis.com/auth/youtube.upload` para enviar vídeos e `https://www.googleapis.com/auth/youtube.readonly` para confirmar que a conta autorizada corresponde ao canal 2ex-lab antes do upload. O refresh token e o segredo do cliente ficam exclusivamente nos GitHub Actions Secrets. Nunca cole tokens neste repositório, em issues, logs ou nesta conversa.

## Configuração única no Google Cloud

1. Abra [Google Cloud Console — APIs & Services](https://console.cloud.google.com/apis/dashboard).
2. Selecione ou crie um projeto Google Cloud sem ativar faturamento.
3. Em **APIs & Services → Library**, habilite **YouTube Data API v3**.
4. Em **Google Auth Platform → Branding**, configure o nome do app como `2ex-lab YouTube uploader`, e-mail de suporte e contato do desenvolvedor.
5. Em **Audience**, selecione **External** e adicione a conta Google proprietária/administradora do canal `@2exlab` como usuário de teste durante a configuração.
6. Em **Data Access**, solicite estes dois escopos: `https://www.googleapis.com/auth/youtube.upload` e `https://www.googleapis.com/auth/youtube.readonly`. O primeiro permite enviar vídeos; o segundo permite conferir que a conta autorizada aponta para o canal correto antes de qualquer upload.
7. Em **Clients**, crie um OAuth Client ID do tipo **Web application** com URI de redirecionamento autorizado exatamente `https://developers.google.com/oauthplayground`.
8. Copie Client ID e Client Secret diretamente para o formulário de segredos do GitHub. Não os envie pelo chat.

> Para operação contínua, o app precisa estar em produção (não permanecer no modo Testing, cujos refresh tokens expiram em sete dias para esses escopos). A publicação em produção pode exibir o aviso de app não verificado e está sujeita aos limites/requisitos do Google. O modo Testing não serve para a automação contínua: refresh tokens de projetos externos em teste expiram em sete dias quando usam esses escopos. Não solicite verificação nem ative faturamento para este teste. Se o Google bloquear a autorização ou exigir verificação/faturamento, pare e não tente contornar a proteção.

## Gerar o refresh token — uma única autorização

1. Abra [Google OAuth 2.0 Playground](https://developers.google.com/oauthplayground).
2. Clique na engrenagem (Settings), marque **Use your own OAuth credentials** e informe o Client ID e Client Secret do cliente criado acima. Na mesma tela, mantenha **Access type = Offline** e **Prompt = Consent** para receber um refresh token.
3. No campo de escopo, informe os dois escopos, separados por espaço: `https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly`; autorize somente a conta Google que administra o canal `@2exlab`.
4. Clique em **Authorize APIs** e conclua a autorização do Google.
5. Clique em **Exchange authorization code for tokens**. Copie o valor de **Refresh token**. Ele é uma credencial de longa duração, mas pode ser revogado ou invalidado pelo Google; trate-o como senha.

## Guardar os três segredos no GitHub

Abra diretamente [2exlab/2exlab.github.io → Actions secrets](https://github.com/2exlab/2exlab.github.io/settings/secrets/actions) e crie estes três **Repository secrets**:

- `YOUTUBE_CLIENT_ID` — Client ID OAuth.
- `YOUTUBE_CLIENT_SECRET` — Client Secret OAuth.
- `YOUTUBE_REFRESH_TOKEN` — Refresh token recém-gerado.

O GitHub criptografa os segredos e só os injeta nos workflows que os referenciam. Nunca os coloque em variáveis comuns, arquivos do repositório ou outputs de Actions.

## Executar e obter o link privado

Depois que este workflow estiver integrado à `main` e os três segredos estiverem configurados:

1. Abra [GitHub Actions — YouTube private review upload](https://github.com/2exlab/2exlab.github.io/actions/workflows/youtube-private-upload.yml).
2. Escolha **Run workflow**, mantenha a branch `main`, digite `YES` no campo de confirmação e execute.
3. O job renderiza o vídeo, envia-o com `privacyStatus=private` e imprime o link de revisão no log final. O MP4 temporário é apagado ao final.

O workflow não muda a privacidade do vídeo depois do upload. A alteração para Público continua exigindo aprovação explícita do fundador para a versão final.

## Referências oficiais

- [YouTube Data API — autorização](https://developers.google.com/youtube/data/guides/authentication)
- [YouTube Data API — upload de vídeo](https://developers.google.com/youtube/data/guides/uploading_a_video)
- [Google OAuth — acesso off-line e refresh tokens](https://developers.google.com/identity/protocols/oauth2/web-server)
- [GitHub Actions — secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)

