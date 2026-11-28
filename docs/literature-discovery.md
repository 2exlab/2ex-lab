# Descoberta automatizada de literatura

O coletor semanal consulta a API OpenAlex usando o perfil editorial em `config/research-topics.json`. O escopo é deliberadamente especializado: dupla excepcionalidade (2e), altas habilidades/superdotação e neurodivergências, incluindo dimensões clínicas, cognitivas, educacionais, sociais e de inclusão.

## Escopo editorial

A descoberta prioriza pesquisas sobre:
- dupla excepcionalidade e interseção entre altas habilidades e condições/deficiências;
- altas habilidades e superdotação;
- autismo, TDAH, dislexia e outras diferenças/transtornos específicos de aprendizagem;
- coordenação motora, linguagem, Tourette e outras condições do neurodesenvolvimento;
- cognição, funções executivas, processamento sensorial e neurociência;
- identificação, avaliação, diagnóstico diferencial e vieses de reconhecimento;
- educação, práticas pedagógicas, saúde mental, vida adulta, acessibilidade e direitos;
- genética, fatores biológicos e interseccionalidade.

Neurodivergência é um termo abrangente, não um diagnóstico único. As categorias não pressupõem que todas as pessoas neurodivergentes tenham as mesmas características, necessidades ou experiências. A dupla excepcionalidade deve ser tratada como a coexistência de altas habilidades/superdotação com uma ou mais condições, deficiências ou diferenças que podem afetar o desenvolvimento, a aprendizagem ou o funcionamento.

## Agenda e execução manual

- Agenda: segundas-feiras às 09:00 UTC.
- Execução manual: GitHub → Actions → Discover scientific literature → Run workflow.
- A integração inicial com OpenAlex não exige chave de API nem segredo no repositório.

## O que o coletor faz

- Consulta os temas definidos no perfil editorial especializado.
- Busca publicações dos últimos 30 dias por padrão (configurável), com limite superior na data UTC atual.
- Descarta defensivamente registros com data futura.
- Armazena título, autores, data, tipo de trabalho, periódico/fonte, DOI, OpenAlex ID, metadados de acesso aberto, citações e URL de origem quando disponíveis.
- Deduplica por DOI ou OpenAlex ID.
- Preserva decisões editoriais e proveniência de registros ainda pertencentes ao escopo atual.
- Exclui trabalhos identificados como retratados na consulta e mantém o campo de retratação nos metadados.

## Salvaguardas editoriais

Descoberta bibliográfica não é revisão por pares. Contagem de citações é metadado contextual, não indicador isolado de qualidade. Acesso aberto não concede automaticamente permissão para republicar texto integral. Cada registro deve ser conferido na página do periódico ou repositório antes da síntese.

A fila de revisão não equivale a endosso científico. A equipe editorial deve verificar DOI, autoria, tipo de publicação, avisos de retratação/correção, relevância para 2e/neurodivergências, licença e limitações da evidência. Estudos observacionais, preprints e relatos individuais devem ser identificados como tais; associação não deve ser apresentada como causalidade.

A automação não cria nem publica páginas de artigos. O pull request é a etapa de revisão humana.

## Dados

- Perfil: `config/research-topics.json`
- Coletor: `scripts/discover_research.py`
- Fila: `data/discovery/inbox.json`
- Workflow: `.github/workflows/discover-research.yml`

A fila é uma lista de descoberta para triagem, não uma bibliografia de conclusões endossadas pelo 2ex-lab.
