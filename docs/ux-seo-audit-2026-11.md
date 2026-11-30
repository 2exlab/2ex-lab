# Auditoria UX, navegação e SEO — 30/11/2026

## Escopo e método

Auditoria estática do código-fonte e das rotas geradas, inspeção dos dez arquivos editoriais publicados e validação por GitHub Actions. A inspeção visual final em dispositivo físico continua necessária: a prévia publicada deve ser aberta em celular, em larguras de 320 px, 375 px e 430 px, com teclado e preferências de leitura.

## Resultado por área

### Cabeçalho e acessibilidade móvel

- Navegação responsiva reorganizada em telas pequenas.
- Links da navegação e botões do painel com alvos de toque de pelo menos 44 px.
- Painel de acessibilidade com altura máxima e rolagem interna para telas baixas.
- Preferências disponíveis: claro, preto, sépia, escala de texto, espaçamento e restauração.
- Respeito a `prefers-reduced-motion`.

### Experiência de leitura

- Dez artigos com `editorialStatus: published`.
- Extensão aproximada: 1.100–1.630 palavras por artigo.
- Estrutura hierárquica com subtítulos, conclusão e referências.
- Metadados de publicação, categoria, tags, autores, fontes e referências.
- Navegação contextual para artigos relacionados, categorias e tags.
- Busca da biblioteca por título, descrição, tags, categoria, autores, DOI, tipo de fonte e status da evidência; a busca ignora diferenças de acentuação.

### Categorias, tags e navegação

- Índice de categorias com contagem de publicações e áreas em expansão editorial.
- Páginas de categoria e tag geradas estaticamente.
- Categorias e tags com menos de duas publicações recebem `noindex,follow` e não entram no sitemap.
- Navegação global e rodapé incluem Pesquisas, Arquivo, Temas, Tags e Sobre.
- A busca está dentro da biblioteca de Pesquisas; não há campo de busca global no cabeçalho.

### SEO e indexação

- `title`, meta description, canonical, Open Graph básico, Twitter Card e idioma `pt-BR`.
- JSON-LD `WebSite` na página inicial e `Article` nas páginas editoriais.
- `sitemap.xml` dinâmico e `robots.txt` com declaração do sitemap.
- Feed RSS.
- Verificação do Google Search Console presente no layout.
- Envio de URLs via IndexNow no workflow de deploy.
- Builds de prévia agora forçam `noindex,nofollow`, evitando que cópias temporárias sejam indexadas.
- O estado de indexação efetiva no Google/Bing não pode ser inferido apenas pelo sitemap: precisa ser confirmado nos respectivos painéis de webmaster.

### Produção e testes

- PR #17: ajustes de usabilidade móvel integrados após build e verificação de links bem-sucedidos.
- PR #18: prevenção de indexação das prévias integrada após build bem-sucedido.
- O fluxo de prévia usa GitHub Pages; nenhuma dependência do Vercel foi reintroduzida.
- O experimento de áudio PR #13 foi fechado sem merge; sua branch foi preservada para eventual retomada.

## Pendências para validação humana

1. Abrir a prévia em um celular real e confirmar que o cabeçalho não quebra nem encobre conteúdo em 320–430 px.
2. Testar todos os controles de acessibilidade em tema claro, preto e sépia, incluindo texto ampliado e espaçamento.
3. Percorrer os dez artigos, a busca, as páginas de categoria/tag e o arquivo.
4. Confirmar no Google Search Console e Bing Webmaster Tools quais URLs foram efetivamente rastreadas e indexadas.
5. Confirmar a identidade da pessoa responsável pela revisão humana. O valor atual `Responsável editorial do 2ex-lab` descreve uma função, não identifica nominalmente uma pessoa; não deve ser confundido com revisão por pares ou avaliação clínica especializada.

## Limitações desta auditoria

A validação automatizada confirma build, diagnósticos, metadados essenciais, landmarks, estrutura de títulos, rótulos de formulários, links internos e consistência entre sitemap e páginas geradas. Ela não substitui testes em dispositivos físicos, medição Lighthouse, avaliação de contraste por captura de tela, nem confirmação de indexação nos painéis dos mecanismos de busca.
