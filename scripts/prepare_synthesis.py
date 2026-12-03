#!/usr/bin/env python3
"""Build evidence-review dossiers for records explicitly selected by an editor.

This step organizes traceable metadata and review questions. It does not generate
scientific findings, infer results, or reproduce copyrighted abstracts/full text.
"""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INBOX = ROOT / "data" / "discovery" / "inbox.json"
OUT = ROOT / "data" / "synthesis"
SELECTED_STATUS = "selected-for-synthesis"


def safe_slug(value: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return value[:72] or "untitled-record"


def md(value: object) -> str:
    if value is None or value == "":
        return "Não informado na fonte consultada."
    if isinstance(value, list):
        return ", ".join(str(item) for item in value) or "Não informado na fonte consultada."
    return str(value).replace("\n", " ").strip()


def render(record: dict) -> str:
    title = md(record.get("title"))
    doi = record.get("doi")
    doi_link = f"https://doi.org/{doi}" if doi else None
    source = record.get("landing_page_url") or record.get("openalex_id")
    source_link = f"[Registro na fonte]({source})" if source else "Link da fonte não disponível."
    if doi_link:
        source_link += f" · [DOI]({doi_link})"

    topics = record.get("topic_ids") or [record.get("topic_id")]
    topics = [topic for topic in topics if topic]
    authors = record.get("authors") or []
    return f"""---
title: {json.dumps(title, ensure_ascii=False)}
doi: {json.dumps(doi, ensure_ascii=False)}
openalex_id: {json.dumps(record.get("openalex_id"), ensure_ascii=False)}
editorial_status: evidence-dossier
generated_at: {datetime.now(timezone.utc).isoformat(timespec="seconds")}
---

# {title}

## Identificação bibliográfica

- **Autores:** {md(authors)}
- **Data de publicação:** {md(record.get("publication_date"))}
- **Periódico/fonte:** {md(record.get("venue"))}
- **Tipo de publicação:** {md(record.get("type"))}
- **DOI:** {md(doi)}
- **Acesso aberto indicado pelo OpenAlex:** {md(record.get("is_open_access"))}
- **Citações registradas pelo OpenAlex:** {md(record.get("cited_by_count"))}
- **Categorias de descoberta:** {md(topics)}
- **Origem dos metadados:** {md(record.get("source_database"))}
- **Fonte primária:** {source_link}

## Estado da evidência

- **Situação de revisão por pares:** A confirmar diretamente na fonte editorial.
- **Retratação/correção:** Verificar avisos de retratação, correção ou expressão de preocupação.
- **Licença e permissões:** Verificar antes de reproduzir texto, tabelas, figuras ou dados.
- **Conflitos de interesse e financiamento:** Extrair e conferir no artigo original.
- **Protocolo/registro prévio:** Verificar quando aplicável.

## Síntese científica — preencher após leitura da fonte

> Não há resultados ou conclusões preenchidos automaticamente neste dossiê. Os campos abaixo exigem leitura e verificação do artigo original.

### Pergunta e objetivo
Pendente de leitura.

### Desenho do estudo e métodos
Pendente de leitura.

### População, amostra, dados ou materiais
Pendente de leitura.

### Resultados principais
Pendente de leitura. Registrar estimativas, unidades, intervalos de confiança e valores relevantes quando disponíveis.

### Limitações declaradas pelos autores
Pendente de leitura.

### Limitações identificadas na revisão
Pendente de avaliação independente.

### Conclusão proporcional às evidências
Pendente de leitura e avaliação.

## Avaliação crítica

- [ ] A fonte primária foi aberta e conferida.
- [ ] Título, autores, data e DOI correspondem à publicação.
- [ ] Tipo de estudo e estado de revisão por pares foram confirmados.
- [ ] Métodos e tamanho amostral foram extraídos.
- [ ] Resultados foram conferidos nas tabelas/figuras originais.
- [ ] Limitações e potenciais vieses foram avaliados.
- [ ] Retratações, correções e conflitos de interesse foram verificados.
- [ ] A conclusão não excede o que os dados permitem afirmar.
- [ ] Referências relevantes foram rastreadas.

## Decisão editorial

- **Recomendação:** Pendente.
- **Revisor responsável:** Pendente.
- **Data da revisão:** Pendente.
- **Justificativa:** Pendente.

---
*Documento de trabalho do 2ex-lab. Metadados de descoberta não equivalem a validação científica, endosso editorial ou revisão por pares.*
"""


def main() -> None:
    if not INBOX.exists():
        raise SystemExit("Discovery inbox not found. Run the literature discovery workflow first.")
    payload = json.loads(INBOX.read_text(encoding="utf-8"))
    records = payload.get("records", [])
    # Optional: DOIs passed by the workflow input, so the editor need not edit the inbox JSON.
    requested = {
        item.strip().lower().removeprefix("https://doi.org/")
        for item in os.environ.get("SELECT_DOIS", "").split(",")
        if item.strip()
    }
    known = {(r.get("doi") or "").lower() for r in records}
    for missing in sorted(requested - known):
        print(f"Warning: DOI not found in discovery inbox: {missing}")
    selected = [
        r for r in records
        if r.get("editorial_status") == SELECTED_STATUS or (r.get("doi") or "").lower() in requested
    ]
    if not selected:
        raise SystemExit(
            "No records selected. In data/discovery/inbox.json, change editorial_status "
            f"to '{SELECTED_STATUS}' only for records approved for synthesis."
        )

    OUT.mkdir(parents=True, exist_ok=True)
    created = 0
    for record in selected:
        identifier = record.get("doi") or record.get("openalex_id") or record.get("title", "")
        slug = safe_slug(str(identifier).replace("https://openalex.org/", "openalex-"))
        target = OUT / f"{slug}.md"
        if target.exists():
            print(f"Keeping existing dossier (manual edits preserved): {target.name}")
            continue
        target.write_text(render(record), encoding="utf-8")
        created += 1
    print(f"Evidence dossiers created: {created}; selected records: {len(selected)}.")


if __name__ == "__main__":
    main()
