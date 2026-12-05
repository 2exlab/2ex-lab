# D-019 — Revisão audiovisual no YouTube com visibilidade privada

- **Data:** 2026-12-04.
- **Estado:** decisão aprovada pelo fundador nesta conversa; implementação operacional pendente de validação.
- **Decisão:** todo vídeo novo do 2ex-lab deve ser enviado ao YouTube como **Privado** durante a revisão. Não usar “Não listado” como padrão de revisão.
- **Justificativa:** reduzir a exposição do material inédito. Vídeos privados só podem ser vistos pelo proprietário e pelas contas Google expressamente convidadas; vídeos não listados podem ser vistos e redistribuídos por qualquer pessoa que obtenha o link.
- **Conta autorizada identificada:** canal YouTube @2exlab, conectado ao vidIQ com permissão de publicação ativa na verificação de 2026-12-04. A autorização de conexão não substitui aprovação editorial de cada publicação.
- **Fluxo:** render local HyperFrames → verificações técnicas → upload privado no YouTube → revisão humana pelo proprietário → correções e nova versão, se necessário → aprovação explícita → alteração para Público e publicação → incorporação no blog somente quando houver artigo/página editorial correspondente.
- **Acesso de revisores:** se outra pessoa precisar revisar, convidar somente o endereço Google explicitamente indicado pelo fundador, pelo mecanismo “Compartilhar em privado” do YouTube. Não presumir endereços nem compartilhar links privados fora das contas autorizadas.
- **Limitações:** vídeos privados não oferecem comentários do YouTube; espectadores precisam estar conectados à conta Google convidada. O YouTube informa que sistemas e revisores humanos ainda podem analisar vídeos privados para direitos autorais, adequação a anúncios e prevenção de abuso. “Privado” reduz a audiência externa, mas não significa sigilo absoluto perante a plataforma.
- **Não listado:** só usar por decisão específica quando a facilidade de compartilhar um link superar conscientemente o risco de qualquer pessoa com o link poder assistir e redistribuí-lo. Tratar esse conteúdo como potencialmente público.
- **Segurança:** não colocar dados pessoais, dados sensíveis, credenciais, tokens ou informações confidenciais no vídeo, título, descrição, tags, legendas ou thumbnail. Não armazenar credenciais Google/YouTube no repositório. Não ativar APIs pagas, faturamento ou serviços que exijam cartão.
- **Portão de publicação:** nenhum vídeo pode passar de Privado para Público, ser agendado ou ser publicado sem aprovação explícita do fundador para a versão final e seus metadados.
- **Blog:** não criar preview público. O artigo/página permanece em branch de revisão até aprovação; publicar apenas após autorização editorial específica.
- **Referência oficial:** https://support.google.com/youtube/answer/157177
