# D-019/D-020 — Revisão de Shorts no YouTube

## Decisão de visibilidade — revisão como Não listado

- Os vídeos novos do 2ex-lab destinados à revisão devem ser enviados ao YouTube como **Não listado**.
- Não usar Privado como padrão de revisão. O modo Não listado permite abrir o link sem convidar contas Google e não exibe normalmente o vídeo em resultados de busca, recomendações ou na aba pública de vídeos do canal.
- **Não listado não é privado nem confidencial:** qualquer pessoa que tenha o link pode assistir e compartilhá-lo. Não incluir dados pessoais, dados sensíveis, credenciais ou informações confidenciais no vídeo, título, descrição, tags, legendas ou thumbnail.
- O canal de destino é **@2exlab — 2ex-lab | Ciência e Neurodivergência**.
- Nenhum vídeo passa de Não listado para Público, é agendado ou publicado sem aprovação explícita do fundador para a versão final e seus metadados.

## Método operacional vigente — YouTube Studio direto

A decisão operacional de 2026-12-05 estabelece YouTube Studio diretamente, sem vidIQ, OAuth, API, Vercel ou serviço pago.

Fluxo:
1. Executar a validação/renderização com o workflow HyperFrames já aprovado, sem alterar composição, roteiro, narração, legendas ou parâmetros de produção.
2. O workflow verifica que o MP4 existe, tem 1080×1920 e duração válida; em seguida, preserva o arquivo em um GitHub Actions artifact com retenção de 1 dia.
3. Baixar o artifact da execução do workflow e extrair o arquivo `short-001-review.mp4`. O artifact não é publicado no GitHub Pages nem em URL pública. O download exige autenticação GitHub e acesso de leitura ao repositório.
4. Abrir YouTube Studio, selecionar Criar → Enviar vídeos e escolher o MP4 baixado.
5. Preencher os metadados mínimos necessários e, em Visibilidade, selecionar **Não listado**. Não agendar.
6. Salvar e aguardar o processamento. Confirmar no YouTube Studio que a visibilidade real é Não listado e copiar o link do vídeo.
7. O fundador revisa vídeo, áudio, legendas e metadados pelo link. Correções geram uma nova versão Não listada.
8. Só após aprovação explícita, avaliar separadamente a mudança para Público.

## Limites técnicos e de segurança

- Não usar Vercel, serviços pagos, faturamento ou cartão.
- Não publicar MP4, áudio, transcrição ou previews no site, Pages, Releases ou URLs públicas.
- GitHub Actions artifacts exigem autenticação, mas, como o repositório de origem é público, qualquer pessoa autenticada com acesso de leitura ao repositório também pode baixar o artifact enquanto ele existir. A retenção é limitada a 1 dia. Não usar esse mecanismo para arquivos confidenciais.
- Não listado é adequado para revisão por link, mas não oferece controle de acesso individual. Se o conteúdo exigir confidencialidade, interromper esse fluxo e reavaliar a estratégia antes do envio.
- O arquivo só pode ser descartado depois de confirmar o upload no YouTube e a disponibilidade do link. Se a transferência falhar, preservar o MP4 até resolver.
- Não declarar o vídeo enviado até confirmar a visibilidade Não listado no YouTube Studio e obter o link real.

## Referências oficiais

- Upload no YouTube Studio: https://support.google.com/youtube/answer/57407
- Visibilidade dos vídeos: https://support.google.com/youtube/answer/157177
- Download de artifacts do GitHub Actions: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts
