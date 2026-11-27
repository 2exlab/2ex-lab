# Publicação com GitHub Pages

O projeto já gera um site estático compatível com GitHub Pages, com base path `/2ex-lab/`.

## Ativação inicial

1. Abra as configurações de Pages do repositório: https://github.com/2exlab/2ex-lab/settings/pages
2. Em **Build and deployment**, selecione **GitHub Actions** como Source.
3. Abra a aba Actions: https://github.com/2exlab/2ex-lab/actions/workflows/deploy.yml
4. Execute **Deploy 2ex-lab to GitHub Pages** usando **Run workflow**.

Depois da primeira publicação, o site ficará disponível em:

https://2exlab.github.io/2ex-lab/

## Atualizações

A primeira publicação é manual para evitar tentativas de deploy antes da ativação do Pages. Depois de confirmar que o endereço está publicado, o fluxo pode ser alterado para publicar automaticamente a cada atualização aprovada na branch principal.

## Segurança editorial

O workflow publica somente o conteúdo versionado no repositório. A coleção de artigos filtra automaticamente tudo que não esteja com `editorialStatus: published`; a validação exige identificação de revisor humano e data de revisão.
