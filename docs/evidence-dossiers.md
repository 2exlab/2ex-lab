# Dossiês científicos e pacote editorial

A preparação é deliberadamente condicionada a uma decisão editorial explícita. A seleção autoriza somente a organização de material de trabalho; não valida a pesquisa nem aprova publicação.

## Selecionar registros

1. Execute **Discover scientific literature** em GitHub Actions ou abra um inbox de descoberta já existente.
2. Examine os candidatos em `data/discovery/inbox.json`, usando os links para as fontes originais.
3. Selecione somente registros pertinentes: marque `editorial_status` como `selected-for-synthesis` no inbox ou informe DOIs exatos no disparo manual de **Prepare evidence dossiers and editorial package**.
4. DOIs informados devem existir no inbox. Se algum estiver ausente ou inválido, o workflow falha sem gerar uma seleção parcial.

A seleção por DOI reduz a fricção, mas não representa aprovação científica. O status editorial humano é preservado pela normalização e deduplicação.

## Gerar dossiês e pacote

Abra GitHub Actions → **Prepare evidence dossiers and editorial package** → **Run workflow**.

Informe um `package_slug` estável e, quando já definidos, título, pergunta central, público, pilar editorial, promessa e formatos. Campos editoriais não informados permanecem explicitamente pendentes; o gerador não inventa pauta, público ou promessa.

O workflow abre um pull request com:
- um dossiê Markdown por fonte selecionada em `data/synthesis/`;
- um pacote Markdown compartilhado em `data/editorial-packages/`, preparado para artigo, vídeo ou ambos;
- metadados, identificadores, links e proveniência por fonte;
- informação de licença somente quando verificada;
- estrutura de leitura, síntese autoral, artigo, roteiro audiovisual e revisão humana.

Dossiês e pacotes já existentes são preservados para não sobrescrever anotações humanas. Para revisar ou atualizar um pacote existente, faça isso em PR separado e preserve o histórico editorial.

## Leitura científica obrigatória

A publicação original deve ser aberta e lida. Metadados de OpenAlex, Crossref, PubMed ou Europe PMC não substituem a leitura do artigo. O dossiê deixa métodos, população, resultados, limitações, financiamento, conflitos e conclusões como campos a preencher após consulta à fonte primária.

Toda afirmação da síntese deve apontar para uma fonte e localização verificável. Diferencie claramente o que a fonte afirma, interpretação editorial e lacunas. Não infira resultados de títulos, contagens de citações, indicadores de acesso ou resumos gerados.

## D-014 — conteúdo e direitos

O pipeline armazena apenas metadados bibliográficos, identificadores, links, proveniência e informações de acesso/licença quando verificadas. É proibido copiar, armazenar ou republicar abstracts/resumos de terceiros ou textos integrais, inclusive quando gratuitos ou abertos. Open Access não equivale a licença de reprodução. Sínteses originais podem ser redigidas após leitura e verificação humana, com atribuição e links rastreáveis.

## Revisão e publicação

O pacote é material interno de trabalho, não página pública do Astro nem artigo/roteiro pronto. A revisão do artigo e a revisão do vídeo são portões separados. Revisar também áudio, imagens, legendas, thumbnail, descrição, direitos, privacidade e acessibilidade. Nenhum artigo ou vídeo é publicado ou agendado automaticamente; é necessária autorização explícita do fundador.
