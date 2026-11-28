# Política de operação sem custos

**Regra vigente:** o 2ex-lab deve operar com investimento financeiro de R$ 0 enquanto esta política estiver ativa.

## Regras obrigatórias

1. Não contratar domínios, hospedagem, APIs, bancos de dados, modelos de IA ou serviços premium pagos.
2. Não adicionar chaves de APIs com cobrança nem configurar faturamento em provedores externos.
3. Preferir software livre, padrões abertos, fontes científicas abertas e serviços gratuitos.
4. Antes de adotar qualquer serviço gratuito, verificar limites, necessidade de cartão, política de uso e risco de cobrança automática.
5. Não iniciar testes, jobs ou processos que possam gerar cobrança fora das cotas gratuitas conhecidas.
6. Manter automações com limites de execução, retentativas controladas e sem loops desnecessários.
7. Se um serviço deixar de oferecer uma modalidade gratuita adequada, desativar a integração e propor alternativa sem custo.
8. Não tratar o plano gratuito como garantia permanente: limites e condições podem mudar.

## Arquitetura compatível com custo zero

- **Código e colaboração:** GitHub, mantendo o repositório público.
- **Site estático:** Astro e GitHub Pages, sem servidor próprio.
- **Descoberta científica:** APIs e catálogos abertos, começando pelo OpenAlex.
- **Metadados e identificadores:** DOI e fontes abertas, sem depender de APIs pagas.
- **Automação:** GitHub Actions dentro das cotas aplicáveis ao repositório e à conta.
- **Síntese assistida:** revisão e elaboração no ChatGPT disponível na sessão; nenhuma API paga será chamada pelo workflow.
- **Publicação:** revisão editorial humana obrigatória; descoberta e preparação de dossiês não publicam artigos.

## Aprovação necessária

Qualquer mudança que possa introduzir custo, exigir cartão, ativar faturamento ou ultrapassar cotas gratuitas depende de autorização explícita do responsável pelo projeto. Não presumir autorização por silêncio ou por aprovação de outras etapas.

## Revisão

Reavaliar esta política antes de integrar qualquer serviço externo novo e sempre que os limites ou termos de um serviço mudarem.
