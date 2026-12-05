# D-019/D-020 — Revisão privada de vídeos no YouTube

## Decisão de privacidade — D-019

- Todo vídeo novo do 2ex-lab deve ser enviado ao YouTube como **Privado** durante a revisão.
- Não usar “Não listado” como padrão. Vídeos privados só podem ser vistos pelo proprietário e pelas contas Google expressamente convidadas.
- O canal autorizado é **@2exlab — 2ex-lab | Ciência e Neurodivergência**.
- Vídeos privados não oferecem comentários do YouTube; espectadores precisam estar conectados a uma conta Google convidada. O YouTube ainda pode analisar vídeos privados para direitos autorais, adequação a anúncios e prevenção de abuso. Privado reduz a audiência externa, mas não significa sigilo absoluto perante a plataforma.
- Não colocar dados pessoais, dados sensíveis, credenciais ou informações confidenciais no vídeo, título, descrição, tags, legendas ou thumbnail.
- Nenhum vídeo passa de Privado para Público, é agendado ou publicado sem aprovação explícita do fundador para a versão final e seus metadados.

## Método operacional de upload — D-020

O método ativo é a conexão vidIQ já autorizada para o canal @2exlab. O vidIQ é usado somente como ponte de importação e envio ao YouTube; não participa da composição, renderização ou edição do vídeo.

Fluxo:
1. Renderizar o MP4 com o runner HyperFrames já validado.
2. Importar o MP4 no vidIQ usando o seletor de arquivo disponível no ChatGPT, sem publicar o arquivo em URL pública ou artefato público.
3. Criar um rascunho de publicação para a conta YouTube conectada, com privacyStatus=private, sem agendamento e sem outros destinos.
4. Enviar a versão privada ao YouTube pelo fluxo de publicação do vidIQ.
5. Confirmar o estado real do envio e obter o link privado.
6. O fundador assiste e avalia o vídeo; correções geram uma nova versão privada.
7. Só após aprovação explícita, avaliar separadamente a mudança para Público.

**Conta confirmada em 2026-12-05:** canal UCmwmVmsEZTCxRDpgRIMNgdw, identificador @2exlab, conexão ativa e canPublish=true.

## Limites técnicos e de segurança

- Não configurar OAuth/Google Cloud, credenciais, refresh tokens ou segredos do YouTube no repositório ou no GitHub Actions.
- Não usar Google Colab.
- Não usar Vercel, serviços pagos, faturamento ou cartão.
- Não publicar MP4, áudio, transcrição ou previews em artefatos/URLs públicos.
- A conexão existente do vidIQ não equivale à aprovação editorial; a autorização aqui cobre somente o upload privado para avaliação.
- Se a importação do arquivo não estiver disponível no ambiente, não improvisar outro serviço nem tornar o vídeo público. Registrar o bloqueio e preservar o MP4 em local privado.

## Referência oficial de privacidade

https://support.google.com/youtube/answer/157177
