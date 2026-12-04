#!/usr/bin/env python3
"""Build a metadata-only Markdown work package for article/video editorial review."""
from __future__ import annotations
import json, os, re
from pathlib import Path
try:
    from scripts.research_records import contains_protected_content, normalize_doi, normalize_record
except ModuleNotFoundError:
    from research_records import contains_protected_content, normalize_doi, normalize_record

ROOT = Path(__file__).resolve().parents[1]
INBOX = ROOT / "data" / "discovery" / "inbox.json"
OUT = ROOT / "data" / "editorial-packages"

def safe_slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")[:72] or "pauta-em-definicao"

def text(value: object) -> str:
    if value is None or value == "":
        return "A definir após leitura e revisão humana."
    if isinstance(value, list):
        return ", ".join(str(item).replace("\n", " ").strip() for item in value) or "A definir após leitura e revisão humana."
    return str(value).replace("\n", " ").replace("|", "\\|").strip()

def safe_link(label: str, value: object) -> str:
    url = str(value or "").strip()
    return f"[{label}]({url})" if url.startswith(("https://", "http://")) and ")" not in url else "Link não disponível ou não validado."

def selected_records(records: list[dict], requested_dois: set[str]) -> list[dict]:
    normalized = [normalize_record(record) for record in records]
    known = {record.get("doi") for record in normalized if record.get("doi")}
    missing = sorted(requested_dois - known)
    if missing:
        raise ValueError("DOI(s) ausente(s) no inbox: " + ", ".join(missing))
    chosen = [record for record in normalized if record.get("editorial_status") == "selected-for-synthesis" or record.get("doi") in requested_dois]
    return sorted(chosen, key=lambda r: (r.get("doi") or r.get("pmid") or r.get("pmcid") or r.get("title") or "").casefold())

def render_package(records: list[dict], brief: dict, slug: str) -> str:
    if not records:
        raise ValueError("Nenhum registro foi selecionado editorialmente.")
    records = [normalize_record(record) for record in records]
    if any(contains_protected_content(record) for record in records):
        raise ValueError("Registro contém campos protegidos após normalização; pacote cancelado por D-014.")
    source_blocks = []
    for index, record in enumerate(records, 1):
        doi, pmid, pmcid = record.get("doi"), record.get("pmid"), record.get("pmcid")
        access = record.get("access") if isinstance(record.get("access"), dict) else {}
        license_status = text(access.get("license")) if access.get("license_verified") is True else "Não verificada; não presumir permissão de reprodução."
        ids = ", ".join(f"{key.upper()}: {value}" for key, value in (("doi", doi), ("pmid", pmid), ("pmcid", pmcid)) if value) or "Identificadores persistentes não disponíveis."
        provenance = record.get("provenance") if isinstance(record.get("provenance"), list) else []
        dossier_id = doi or pmid or pmcid or str(record.get("openalex_id") or "").replace("https://openalex.org/", "openalex-") or record.get("title") or "fonte"
        dossier_slug = safe_slug(str(dossier_id))
        provenance_lines = []
        for item in provenance:
            if isinstance(item, dict):
                provenance_lines.append(f"  - {text(item.get('source'))}; coletado em {text(item.get('retrieved_at'))}; {safe_link('consulta de origem', item.get('source_url'))}")
        if not provenance_lines:
            provenance_lines = ["  - Proveniência detalhada não disponível."]
        conflicts = record.get("metadata_conflicts") if isinstance(record.get("metadata_conflicts"), list) else []
        conflict_lines = [
            f"  - {text(item.get('field'))}: {text(item.get('values'))}; {text(item.get('note'))}"
            for item in conflicts if isinstance(item, dict)
        ] or ["  - Nenhum conflito bibliográfico registrado pelas bases consultadas."]
        source_blocks.append(f"""### Fonte {index} — {text(record.get('title'))}

- **Autores:** {text(record.get('authors'))}
- **Publicação:** {text(record.get('venue'))} · {text(record.get('publication_date'))}
- **Tipo:** {text(record.get('type'))}
- **Identificadores:** {ids}
- **Link persistente:** {safe_link('abrir fonte primária', record.get('landing_page_url') or (f'https://doi.org/{doi}' if doi else None))}
- **Bases de origem:** {text(record.get('source_databases'))}
- **Acesso aberto indicado:** {text(access.get('is_open_access'))}
- **Licença:** {license_status}
- **Dossiê individual:** [abrir dossiê](../synthesis/{dossier_slug}.md)

**Proveniência:**
{chr(10).join(provenance_lines)}

**Conflitos bibliográficos preservados:**
{chr(10).join(conflict_lines)}

**Leitura da publicação original:** pendente. Metadados não substituem a leitura.
""")
    formats = brief.get("formats") or "artigo e vídeo"
    return f"""---
title: {json.dumps(brief.get('title') or slug, ensure_ascii=False)}
package_id: {json.dumps(slug, ensure_ascii=False)}
package_type: editorial-research-workspace
formats: {json.dumps(formats, ensure_ascii=False)}
publication_status: internal-review-only
source_count: {len(records)}
---

# Pacote editorial — {text(brief.get('title') or slug)}

> **Documento interno de trabalho.** Não é artigo pronto, roteiro aprovado, página pública ou autorização de publicação. Todas as afirmações científicas dependem da leitura das fontes originais e de revisão humana.

## 1. Brief editorial — preenchimento humano

- **Pergunta central:** {text(brief.get('question'))}
- **Público:** {text(brief.get('audience'))}
- **Pilar editorial:** {text(brief.get('pillar'))}
- **Promessa editorial e limites:** {text(brief.get('promise'))}
- **Formatos previstos:** {text(formats)}
- **Responsável pela pauta:** Pendente.

## 2. Fontes selecionadas

{chr(10).join(source_blocks)}

## 3. Leitura e dossiê científico consolidado — não automatizar

Preencher somente após abrir e ler cada publicação original. Não copiar abstracts/resumos ou texto integral de terceiros.

### Pergunta de pesquisa e contexto
Pendente de leitura das fontes.

### Métodos, populações e contextos
Pendente de leitura das fontes.

### Resultados observados
Pendente de leitura das fontes. Não estimar nem inferir resultados a partir de título, metadados, citações ou indicadores de acesso.

### Limitações, vieses e validade externa
Pendente de leitura e avaliação crítica.

### Financiamento, conflitos, correções e retratações
Pendente de verificação nas fontes oficiais.

### Convergências, divergências e lacunas
Pendente de leitura comparativa. Não contar registros duplicados como estudos independentes.

### Matriz de afirmações rastreáveis

| Afirmação proposta | Fonte(s) e localização | Evidência observada | Limite/ressalva | Revisão humana |
| --- | --- | --- | --- | --- |
| Pendente | Pendente | Pendente | Pendente | Não revisado |

## 4. Entregável artigo — estrutura de trabalho

1. **Resposta inicial à pergunta:** Pendente de síntese autoral após leitura.
2. **Contexto e conceitos:** Pendente.
3. **O que as fontes investigaram:** Pendente.
4. **Resultados e qualidade da evidência:** Pendente.
5. **Limitações e o que não se pode concluir:** Pendente.
6. **Implicações proporcionais:** Pendente; não converter em recomendação clínica.
7. **Relação entre ciência e tecnologia/UX/acessibilidade:** incluir somente se houver pertinência demonstrável; avaliar privacidade, segurança, custo e alternativas não digitais.
8. **Referências verificáveis:** usar a seção 2 e conferir cada link.
9. **SEO/GEO:** intenção de busca, título, descrição, slug e links internos — pendentes de definição editorial.

## 5. Entregável vídeo — estrutura de trabalho

- **Pergunta narrativa:** Pendente.
- **Público e promessa:** usar o brief da seção 1; validar se é adequado ao audiovisual.
- **Tese proporcional às fontes:** Pendente de leitura e revisão.
- **Arco narrativo:** abertura/pergunta → contexto → evidências → limites/divergências → implicações humanas → conclusão proporcional.
- **Roteiro falado autoral:** Pendente. Não adaptar mecanicamente o artigo nem inventar falas, dados ou exemplos como se fossem evidência.
- **Plano visual/storyboard:** Pendente de criação com dados e elementos visuais rastreáveis.
- **NotebookLM ou ferramenta auxiliar:** usar apenas como ferramenta de produção; inserir fontes originais e este pacote manualmente. Saídas geradas devem ser verificadas contra as fontes.
- **Acessibilidade:** legendas revisadas, contraste, legibilidade móvel, ritmo compreensível e descrição verbal de informação visual.

### Pacote SEO/GEO para YouTube — completar após leitura e decisão editorial
- **Intenção de busca:** Pendente; formular a partir da pergunta central, não apenas do título do artigo.
- **Palavra-chave principal:** Pendente.
- **Termos relacionados/cauda longa (3–6):** Pendente.
- **Título principal e alternativas honestas:** Pendente; sem clickbait ou promessas que excedam a evidência.
- **Descrição:** Pendente; abrir com resposta direta, identificar estudo/autores/ano/periódico, apontar para artigo canônico e fontes originais, explicitar limites.
- **Tags e hashtags:** Pendente; usar apenas termos realmente relacionados ao episódio.
- **Capítulos:** Pendente até existir a edição final; não inventar timestamps.
- **Transcrição:** Pendente; revisar nomes, siglas, números e links.
- **GEO:** definir termos com precisão, responder à pergunta central de forma citável, identificar fontes e contexto, manter as mesmas ressalvas no vídeo, descrição e transcrição. Não fabricar FAQ, autoridade ou citações.

### Thumbnail e embalagem visual
- **Conceito:** Pendente de storyboard e da imagem-mestra.
- **Texto curto:** Pendente; legível em tamanho móvel e sem exagero.
- **Verificação:** conferir contraste, margens seguras, direitos e fidelidade científica; não inserir números sem denominador, contexto e fonte.

### Direção de arte obrigatória
- Seguir docs/audiovisual-editorial.md, seção 13, e D-013.
- Paleta-base: azul-marinho profundo, azul-petróleo e âmbar, com neutros para respiro.
- Uma ideia por quadro, composição arejada, tipografia legível e infográficos verificáveis.
- Reproduzir a gramática visual da imagem-mestra; não inventar HEX, fonte específica, espessura de traço, geometria ou textura sem inspecionar o arquivo original.
- Preferir diagramas a B-roll genérico; não usar estética infantil, 3D, clichês de neurodivergência ou imagens sem função narrativa.
- Prever formato 16:9, área segura para legendas, ritmo confortável e descrição verbal de informação visual.

### Pacote NotebookLM
- Incluir neste Markdown um manifesto de fontes com metadados, DOI/PMID/PMCID, URLs originais, proveniência e estado de licença verificada.
- O NotebookLM deve receber este pacote e as fontes originais por URLs quando a ferramenta permitir; não presumir que adicionar o pacote faça o NotebookLM importar automaticamente todos os links externos.
- Para notebook pessoal, manter importação manual; somente API oficial, gratuita e autorizada pode automatizar a inclusão direta.
- Prompt de produção: usar exclusivamente as fontes adicionadas e o brief; distinguir achados, interpretação, lacunas e limites; não inventar dados, citações, imagens ou depoimentos.
- Saída do NotebookLM é rascunho e deve ser confrontada com as fontes originais.

## 6. Integridade científica e direitos — D-014

- O pacote contém apenas metadados bibliográficos, identificadores, links, proveniência e informações de acesso/licença quando verificadas.
- Não armazenar nem reproduzir abstracts/resumos de terceiros ou textos integrais, mesmo quando o acesso for gratuito ou aberto.
- Open Access não equivale a licença de reprodução. Licença ausente, ambígua ou não verificada deve permanecer como tal.
- Sínteses originais só podem ser incorporadas após leitura e verificação humana, com atribuição e links rastreáveis.
- Não declarar eficácia clínica sem evidência adequada e específica.

## 7. Revisão humana e portões independentes

- [ ] Leitura da publicação original concluída para cada fonte.
- [ ] Identificadores, metadados e links conferidos.
- [ ] Métodos, população, resultados e limitações registrados a partir da fonte.
- [ ] Retratações, correções, financiamento e conflitos verificados.
- [ ] Cada afirmação do artigo ligada a uma fonte.
- [ ] Artigo revisado por pessoa humana.
- [ ] Roteiro revisado separadamente por pessoa humana.
- [ ] Vídeo, áudio, imagens, legendas, thumbnail e descrição revisados separadamente.
- [ ] Direitos, privacidade, consentimento e acessibilidade conferidos.
- [ ] Aprovação explícita do fundador para cada publicação/agendamento.

**Revisor humano:** Pendente.  
**Data:** Pendente.  
**Decisão editorial:** Pendente.  
**Autorização de publicação:** Não concedida.

---
*Gerado pelo 2ex-lab. A seleção editorial autoriza preparação de material de trabalho, não validação científica, publicação ou agendamento.*
"""

def main() -> None:
    if not INBOX.exists():
        raise SystemExit("Discovery inbox not found. Run the literature discovery workflow first.")
    payload = json.loads(INBOX.read_text(encoding="utf-8"))
    requested = set()
    for item in os.environ.get("SELECT_DOIS", "").split(","):
        if not item.strip():
            continue
        doi = normalize_doi(item.strip())
        if not doi:
            raise SystemExit(f"DOI inválido na seleção editorial: {item.strip()}")
        requested.add(doi)
    records = selected_records(payload.get("records", []), requested)
    slug = safe_slug(os.environ.get("PACKAGE_SLUG", "pauta-em-definicao"))
    brief = {
        "title": os.environ.get("PACKAGE_TITLE", ""),
        "question": os.environ.get("EDITORIAL_QUESTION", ""),
        "audience": os.environ.get("EDITORIAL_AUDIENCE", ""),
        "pillar": os.environ.get("EDITORIAL_PILLAR", ""),
        "promise": os.environ.get("EDITORIAL_PROMISE", ""),
        "formats": os.environ.get("EDITORIAL_FORMATS", "artigo e vídeo"),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / f"{slug}.md"
    if target.exists():
        print(f"Keeping existing editorial package (manual edits preserved): {target.relative_to(ROOT)}")
        return
    target.write_text(render_package(records, brief, slug), encoding="utf-8")
    print(f"Editorial package generated: {target.relative_to(ROOT)}; sources: {len(records)}.")

if __name__ == "__main__":
    main()
