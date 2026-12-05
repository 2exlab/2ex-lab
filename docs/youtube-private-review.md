# D-019/D-020 — Revisão privada de vídeos no YouTube

## Decisão de privacidade — D-019

- Todo vídeo novo do 2ex-lab deve ser enviado ao YouTube como **Privado** durante a revisão.
- Não usar “Não listado” como padrão. Vídeos privados só podem ser vistos pelo proprietário e pelas contas Google expressamente convidadas.
- O canal autorizado é **@2exlab — 2ex-lab | Ciência e Neurodivergência**.
- Vídeos privados não oferecem comentários do YouTube; espectadores precisam estar conectados a uma conta Google convidada. O YouTube ainda pode analisar vídeos privados para direitos autorais, adequação a anúncios e prevenção de abuso. Privado reduz a audiência externa, mas não significa sigilo absoluto perante a plataforma.
- Não colocar dados pessoais, dados sensíveis, credenciais ou informações confidenciais no vídeo, título, descrição, tags, legendas ou thumbnail.
- Nenhum vídeo passa de Privado para Público, é agendado ou publicado sem aprovação explícita do fundador para a versão final e seus metadados.

## Método operacional vigente — YouTube Studio direto

A decisão operacional de 2026-12-05 substitui vidIQ como ponte de upload. O envio e a revisão são feitos diretamente no YouTube Studio, sem vidIQ, OAuth, API, Vercel ou serviço pago.

Fluxo:
1. Executar a validação/renderização com o workflow HyperFrames já aprovado, sem alterar composição, roteiro, narração, legendas ou parâmetros de produção.
2. O workflow verifica que o MP4 existe, tem 1080×1920 e duração válida; em seguida, preserva o arquivo em um GitHub Actions artifact autenticado com retenção de 1 dia.
3. Baixar o artifact da execução do workflow e extrair o arquivo short-001-review.mp4. O artifact não é publicado no GitHub Pages nem em URL pública; o acesso exige autenticação GitHub e leitura do repositório.
4. Abrir YouTube Studio, selecionar Criar → Enviar vídeos e escolher o MP4 baixado.
5. Preencher os metadados mínimos necessários e, em Visibilidade, selecionar **Privado**. Não agendar e não escolher “Não listado”.
6. Salvar e aguardar o processamento. Confirmar no YouTube Studio que a visibilidade real é Privado e copiar o link do vídeo.
7. O fundador revisa vídeo, áudio, legendas e metadados. Correções geram uma nova versão privada.
8. Só após aprovação explícita, avaliar separadamente a mudança para Público.

## Limites técnicos e de segurança

- Não usar Vercel, serviços pagos, faturamento ou cartão.
- Não publicar MP4, áudio, transcrição ou previews no site, Pages, Releases ou URLs públicas.
- GitHub Actions artifacts não são URLs públicas e exigem autenticação, mas, como o repositório de origem é público, qualquer pessoa autenticada com acesso de leitura ao repositório também pode baixar o artifact enquanto ele existir. A retenção é limitada a 1 dia. Não usar esse mecanismo para arquivos com dados pessoais ou confidenciais.
- O arquivo só pode ser apagado depois de confirmar o upload privado no YouTube e a disponibilidade do link. Se a transferência falhar, preservar o MP4 até resolver.
- Não declarar o vídeo enviado até confirmar o estado Privado no YouTube Studio e obter o link real.

## Referências oficiais

- Upload no YouTube Studio: https://support.google.com/youtube/answer/57407
- Privacidade dos vídeos: https://support.google.com/youtube/answer/157177
- Download de artifacts do GitHub Actions: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts
