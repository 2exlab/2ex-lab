# YouTube OAuth — upload privado pelo GitHub Actions

## Objetivo e limites

O workflow `.github/workflows/youtube-private-upload.yml` renderiza o Short 001 e envia o MP4 diretamente ao YouTube pela API oficial. O status é fixado no código como `private`; não há opção para enviar como Público ou Não listado. O workflow só roda por acionamento manual e exige digitar `YES`. Não há upload de artefato para GitHub, preview público ou publicação no site.

O OAuth usa dois escopos mínimos: `https://www.googleapis.com/auth/youtube.upload` para enviar vídeos e `https://www.googleapis.com/auth/youtube.readonly` para confirmar que a conta autorizada corresponde ao canal 2ex-lab antes do upload. O refresh token e o segredo do cliente ficam exclusivamente nos GitHub Actions Secrets. Nunca cole tokens neste repositório, em issues, logs ou nesta conversa.

## Configuração única — Google Cloud em Personal mode

**Escolha técnica já definida:** usar **Personal mode**, pois esta integração serve exclusivamente ao canal do próprio fundador. Esse modo dispensa verificação OAuth, aviso de app não verificado e expiração de sete dias do modo Testing. A limitação é importante: somente a mesma conta Google que criou o app pode autorizar o OAuth. Portanto, faça todo o procedimento conectado à conta Google que administra o canal `@2exlab`. Não crie o projeto em outra conta; Personal mode não pode ser convertido depois para External ou Internal. [Documentação oficial do Google](https://support.google.com/cloud/answer/15544987).

1. Abra [Google Cloud — criação de app Personal mode](https://console.cloud.google.com/auth/overview/personal), conectado à conta Google que administra `@2exlab`.
2. Crie um novo projeto em **Personal mode** e configure um OAuth Client do tipo **Web application**.
3. Nome sugerido: `2ex-lab uploader`.
4. Em **Authorized redirect URIs**, adicione exatamente: `https://developers.google.com/oauthplayground`.
5. Conclua e copie imediatamente o **Client ID** e o **Client Secret**. O Google informa que o segredo completo pode não ficar visível novamente depois de fechar a janela de criação; guarde-o diretamente no GitHub, sem enviá-lo pelo chat.
6. Abra [Google API Library — YouTube Data API v3](https://console.cloud.google.com/apis/library/youtube.googleapis.com) e habilite a API no projeto Personal mode. Não ative faturamento.
7. Em [Google Auth Platform — Data Access](https://console.cloud.google.com/auth/scopes), adicione somente estes escopos:
   - `https://www.googleapis.com/auth/youtube.upload`
   - `https://www.googleapis.com/auth/youtube.readonly`

Se o Google não oferecer Personal mode ou bloquear a criação/autorização, pare e informe a mensagem exibida. Não mude para External, não solicite verificação e não habilite faturamento como tentativa de contorno.

## Gerar o refresh token — uma única autorização

1. Abra [Google OAuth 2.0 Playground](https://developers.google.com/oauthplayground).
2. Clique na engrenagem (**Settings**), marque **Use your own OAuth credentials** e informe o Client ID e Client Secret criados no passo anterior.
3. Na mesma tela, mantenha **Access type = Offline** e **Prompt = Consent**.
4. No campo de escopo, informe os dois escopos, separados por espaço: `https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly`.
5. Clique em **Authorize APIs** e conclua a autorização da conta Google que administra `@2exlab`.
6. Clique em **Exchange authorization code for tokens** e copie o valor de **Refresh token**. Ele é uma credencial de longa duração, mas pode ser revogado ou invalidado pelo Google; trate-o como senha.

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
3. O job renderiza o vídeo, valida que a autorização corresponde ao ID exato do canal `@2exlab`, envia-o com `privacyStatus=private` e imprime o link de revisão no log final. O MP4 temporário é apagado ao final.

O workflow não muda a privacidade do vídeo depois do upload. A alteração para Público continua exigindo aprovação explícita do fundador para a versão final.

## Referências oficiais

- [Google Auth Platform — Personal mode](https://support.google.com/cloud/answer/15544987)
- [YouTube Data API — autorização](https://developers.google.com/youtube/data/guides/authentication)
- [YouTube Data API — upload de vídeo](https://developers.google.com/youtube/data/guides/uploading_a_video)
- [Google OAuth — acesso off-line e refresh tokens](https://developers.google.com/identity/protocols/oauth2/web-server)
- [GitHub Actions — secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)

