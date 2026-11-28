# Sistema de design digital — 2ex-lab

Este documento traduz a identidade aprovada da marca em regras implementáveis para o portal. A identidade visual de origem prevalece sobre qualquer implementação antiga.

## 1. Identidade da marca

- Nome escrito: **2ex-lab.**
- Logotipo: wordmark tipográfico; preservar a referência visual aprovada.
- Fonte do wordmark: Montserrat ExtraBold (800/900).
- Fonte de interface e conteúdo: Inter.
- Direção: editorial científica, minimalista, legível, com espaço em branco e conteúdo como protagonista.
- O ponto verde é um elemento de reconhecimento da marca e deve ser usado com intenção.

## 2. Cores normativas

| Token | Valor | Uso |
|---|---|---|
| Grafite | `#1D2321` | Texto e elementos estruturais |
| Branco | `#FFFFFF` | Superfície principal |
| Verde 2ex | `#1B5E41` | Ponto da marca, links, foco e destaques |
| Superfície neutra | `#F6F7F5` | Áreas secundárias discretas |
| Neutro suave | `#EEF1ED` | Fundos auxiliares |
| Texto secundário | `#555F59` | Metadados e texto de apoio |
| Divisor | `#D9DED9` | Bordas e separadores |

Não introduzir novas cores primárias. Tons neutros são derivados funcionais e não devem competir com a identidade. Evitar o uso decorativo ou excessivo do verde.

## 3. Tipografia

- Wordmark: Montserrat ExtraBold.
- Títulos, corpo, interface, navegação e metadados: Inter.
- Pesos usuais: 400 para leitura; 500/600 para ênfase; 700/800 para títulos.
- Evitar famílias adicionais por página e fontes monoespaçadas em textos longos.
- Títulos devem ter hierarquia clara, entrelinha confortável e comprimento de linha controlado.

## 4. Layout e espaçamento

- Largura máxima de leitura e navegação: 820px.
- Margem lateral: 20px em telas maiores e 16px em telas pequenas.
- Escala base: 4, 8, 12, 16, 24, 32, 48 e 64px.
- Páginas internas começam abaixo do cabeçalho compartilhado, com espaçamento superior consistente.
- Conteúdo de artigos deve priorizar legibilidade, não ocupar toda a largura disponível.
- Mobile não deve herdar grandes espaços verticais da versão desktop.

## 5. Componentes compartilhados

- Um único `BaseLayout.astro` fornece metadados, cabeçalho, navegação, rodapé, skip link, tokens e regras globais.
- Não criar cabeçalhos ou rodapés locais duplicados.
- A navegação deve ter nomes claros, área clicável adequada e estado da página atual.
- Links devem permanecer identificáveis sem depender exclusivamente de cor.
- Estados vazios e páginas 404 devem orientar o próximo passo.
- Listas e divisores são preferidos a cartões decorativos quando a informação é editorial.

## 6. Acessibilidade

- Meta de conformidade: WCAG 2.2 AA.
- Idioma do documento: `pt-BR`.
- Navegação completa por teclado e foco visível.
- Skip link para o conteúdo principal em todas as páginas HTML.
- Contraste mínimo AA para texto normal e ampliado.
- Rótulos explícitos em campos; resultados dinâmicos anunciados com regiões apropriadas.
- Respeitar `prefers-reduced-motion`.
- Não comunicar estado somente por cor.
- Títulos e landmarks semânticos, com um H1 principal por página.

## 7. Responsividade e performance

- Começar pelo layout móvel e expandir progressivamente.
- Evitar rolagem horizontal em larguras de 320px.
- Usar fontes externas com parcimônia e fallback local.
- Evitar JavaScript quando HTML e CSS resolvem a tarefa.
- Preservar conteúdo principal e navegação mesmo quando scripts não executarem.

## 8. Critério de mudança

Qualquer alteração de cor, tipografia, largura, escala ou componente deve respeitar este documento. Melhorias de UX podem ajustar a implementação, mas não podem alterar silenciosamente a identidade aprovada.
