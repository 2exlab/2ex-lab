# Brand guidelines — 2ex-lab

**Versão:** Brand Kit v2  
**Data da captura declarada pelo kit:** 2026-12-04  
**Origem:** painel “Brand guidelines · From 2exlab.github.io”, compartilhado pelo fundador. O painel declara que os valores foram medidos a partir do site publicado e são normativos.  
**Aplicação:** identidade visual audiovisual, composição de Shorts e materiais derivados no HyperFrames.  
**Decisão relacionada:** D-018 em DECISIONS.md.

Este documento transcreve os valores apresentados no Brand Kit. Não substitui a inspeção de um arquivo de referência que não esteja disponível, nem autoriza inferir cores, fontes, ativos ou propriedades que o kit não declara.

## 1. Princípios de aplicação

- O Brand Kit v2 é a referência normativa para cores, tipografia, escala de texto, espaçamento, componentes e logo nos materiais audiovisuais do 2ex-lab.
- Shorts mantêm a linguagem minimalista definida em D-015: fundo uniforme, tipografia, narração e legendas sincronizadas; movimento discreto e sem ornamentos sem função explicativa.
- Usar os tokens e papéis descritos abaixo. Não substituir valores por aproximações visuais ou por paletas genéricas.
- A paleta azul-marinho profundo, azul-petróleo e âmbar registrada em versões anteriores foi substituída como paleta normativa pela D-018.
- A D-013 continua relevante apenas para critérios de continuidade visual não cromáticos que sejam compatíveis com este Brand Kit e tenham sido efetivamente observados. Ela não prevalece sobre as cores, fontes e medidas do Brand Kit v2.
- Esta atualização é documental. Não altera CSS, componentes do site, publicação, deploy ou arquivos de produção.

## 2. Cores normativas

O painel declara sete cores, cada uma com função própria.

| Token | Papel no kit | HEX | Aplicação |
|---|---|---|---|
| **brand-accent** | Accent | **#1B5E41** | Verde principal da marca e destaque primário |
| **brand-light** | Background | **#EFCD92** | Fundo bege claro principal dos Shorts |
| **canvas** | Background | **#FFFFFF** | Fundo branco |
| **ink** | Text | **#1D2321** | Texto principal |
| **surface** | Background | **#F6F7F5** | Superfície neutra |
| **ink-muted** | Neutral | **#555F59** | Texto secundário |
| **accent** | Accent | **#075C3B** | Verde secundário para links/destaques conforme composição |

### Regras de uso

- Para o padrão de Shorts aprovado em D-015, usar brand-light #EFCD92 como fundo bege uniforme.
- canvas #FFFFFF e surface #F6F7F5 são fundos alternativos ou superfícies secundárias, não uma licença para variar a paleta sem motivo.
- Usar ink #1D2321 como texto principal sobre fundos claros; ink-muted #555F59 para texto de apoio quando o contraste for suficiente.
- brand-accent #1B5E41 e accent #075C3B são tokens distintos. Não os tratar como sinônimos nem alterná-los sem função.
- Contraste e legibilidade devem ser verificados no quadro renderizado, especialmente em telas móveis. O registro de uma cor no kit não dispensa a verificação de contraste da combinação concreta.

### Registro de fundo adicional do painel

A seção “Backgrounds” declara um item: canvas-0 · ink #111111. O texto disponível não esclarece se #111111 é uma propriedade de tinta/texto associada ao background ou outra configuração do painel. Registrar o dado sem reinterpretá-lo: **não tratar #111111 como novo token de fundo nem como substituto de ink #1D2321 até confirmação no próprio kit**.

## 3. Tipografia e escala de quadro

O painel declara Inter como família tipográfica, com os arquivos Inter 700 e Inter 400 carregados. Títulos e leitura usam Inter.

As medidas abaixo são relativas à largura do vídeo. O painel exemplifica os valores em um quadro de 1920 px de largura; os valores percentuais são a referência, não os pixels fixos.

| Estilo | Família/peso | Entrelinha | Tracking | Cor | Largura do vídeo | Exemplo a 1920 px |
|---|---|---:|---:|---|---:|---:|
| display | Inter 700 | 1.05 | padrão | ink | 8% | 153.6 px |
| display-hero | Inter 700 | 1.00 | -0.02em | ink | 8% | 153.6 px |
| wordmark-mega | Inter 700 | 0.92 | -0.03em | ink | 8.02% | 153.98 px |
| heading | Inter 700 | 1.20 | -0.04em | ink | 3.4375% | 66 px |
| h1 | Inter 700 | 1.08 | -0.055em | ink | 3.4375% | 66 px |
| body | Inter 400 | 1.75 | padrão | ink-muted | 2.0312% | 39 px |
| cta-label | Inter 400 | 1.20 | padrão | canvas | 1.5625% | 30 px |
| link | Inter 400 | não especificada | padrão | ink | 1.56% | 29.95 px |
| body-small | Inter 400 | 1.60 | padrão | ink-muted | 2.03% | 38.98 px |

### Regras tipográficas

- Usar Inter 700 para títulos e chamadas; Inter 400 para leitura e legendas, ajustando o tamanho ao tempo de leitura e à densidade do quadro.
- Manter hierarquia estável entre display, heading, body e informações auxiliares.
- Não converter automaticamente os pixels exemplificados para o formato vertical. Calcular a escala pela largura real do quadro e conferir o resultado em dispositivo móvel.
- Evitar blocos longos em tela, linhas excessivamente extensas e redução de fonte para acomodar texto demais. Dividir a informação em mais quadros quando necessário.
- O estilo wordmark-mega é uma opção tipográfica do kit; quando houver uso do logo oficial, preferir o arquivo de logo declarado na seção 6, sem redesenhar a marca.

## 4. Formas e espaçamento

Quatro medidas relativas à largura do vídeo foram registradas:

| Token descritivo | Medida |
|---|---:|
| Spacing · gap | 0.99% da largura do vídeo |
| Spacing · pad edge | 3.23% da largura do vídeo |
| Spacing · gap tight | 0.73% da largura do vídeo |
| Spacing · pad region | 1.3% da largura do vídeo |

Usar essas medidas como base de composição e consistência. Não inventar raios de borda ou sombras: o trecho do kit compartilhado não fornece valores numéricos para esses atributos.

## 5. Componentes medidos

O painel declara quatro componentes:

| Componente | Descrição e limite |
|---|---|
| button-primary | CTA primário; geometria sintetizada porque não havia CTA preenchido na captura |
| card | Geometria de painel/cartão do próprio site |
| button-primary-giant | CTA primário em escala de quadro; usa os mesmos elementos-base de button-primary, composto em quadros hero/plate |
| nav-bar | Base/altura da navegação superior; usar com parcimônia, no máximo em um quadro de estabelecimento |

Os componentes são referências de composição, não obrigação de inserir botões, cartões ou navegação em todo Short. A linguagem tipográfica minimalista continua sendo o padrão.

## 6. Logo e ativos

- O painel declara um logo completo: logo-dark.png.
- Categoria: logo / full logo.
- O arquivo é indicado como “Use as brand icon”.
- Usar o artwork original quando o logo for necessário; não redesenhar, distorcer, recolorir ou reconstruir a marca por texto.
- Verificar contraste e legibilidade antes de colocar o logo escuro sobre fundos escuros.
- O painel registra zero clipes de áudio e zero screenshots de produto. Não presumir que o Brand Kit forneça música, efeitos, voz gravada, capturas de tela ou outros ativos.
- O painel não apresenta PDF adicional de diretrizes.

O nome logo-dark.png é a identificação do ativo no Brand Kit; este registro não afirma que o arquivo já esteja versionado no repositório GitHub. A incorporação do arquivo ao repositório depende de localizar e verificar o original.

## 7. Aplicação em YouTube Shorts / HyperFrames

- Formato editorial: vertical 9:16, com composição pensada para tela móvel.
- Fundo padrão: brand-light #EFCD92, uniforme e sem textura decorativa.
- Texto principal: ink #1D2321; texto de apoio: ink-muted #555F59, respeitando contraste.
- Destaques: usar os verdes do kit com função semântica e parcimônia.
- Tipografia: Inter 700/400, com estilos e escala da seção 3.
- Espaçamento: usar as quatro medidas relativas da seção 4 como base.
- Legendas: sincronizadas, revisadas, completas e posicionadas dentro das áreas seguras da plataforma.
- Movimento: discreto e funcional; não adicionar animações, ícones, B-roll ou ornamentos sem benefício explicativo.
- Narração: natural e inteligível. O kit não contém clipes de áudio; não presumir uma voz ou trilha aprovada por ele.
- Revisão: conferir o vídeo renderizado em tela móvel, incluindo contraste, tamanho, safe areas, sincronização e fidelidade da marca.

## 8. Relação com os documentos existentes

- docs/audiovisual-editorial.md: regras editoriais e aplicação audiovisual detalhada.
- docs/design-system.md: sistema digital do portal e relação com os tokens medidos.
- DECISIONS.md: D-018 registra a precedência do Brand Kit v2.
- D-015 continua definindo Shorts como formato principal e HyperFrames como centro de composição.
- D-013 não deve reintroduzir a paleta anterior quando houver conflito com este Brand Kit.
- A atualização documental não autoriza alterações públicas no site nem publicação de vídeos.

## 9. Pendências de verificação

- Confirmar no próprio Brand Kit a interpretação do registro canvas-0 · ink #111111, caso esse background seja necessário.
- Localizar o arquivo original logo-dark.png antes de incorporá-lo ao GitHub ou a um projeto HyperFrames.
- Validar as dimensões finais, contraste e safe areas no primeiro template HyperFrames baseado neste sistema.
