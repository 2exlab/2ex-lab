#!/usr/bin/env python3
"""Build evidence-review dossiers for explicitly selected scientific records."""
from __future__ import annotations
import json, os, re
from datetime import datetime, timezone
from pathlib import Path
try:
    from scripts.research_records import normalize_doi
except ModuleNotFoundError:
    from research_records import normalize_doi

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

def _safe_url(value: object) -> str | None:
    value = str(value or "").strip()
    return value if value.startswith(("https://", "http://")) else None

def render(record: dict) -> str:
    title, doi = md(record.get("title")), record.get("doi")
    source = _safe_url(record.get("landing_page_url"))
    source_link = f"[Registro na fonte]({source})" if source else "Link da fonte não disponível."
    if doi:
        source_link += f" · [DOI](https://doi.org/{doi})"
    topics = [topic for topic in (record.get("topic_ids") or [record.get("topic_id")]) if topic]
    authors = record.get("authors") or []
    access = record.get("access") if isinstance(record.get("access"), dict) else {}
    provenance = record.get("provenance") if isinstance(record.get("provenance"), list) else []
    provenance_lines = []
    for item in provenance:
        if not isinstance(item, dict):
            continue
        url = _safe_url(item.get("source_url"))
        source_value, query, retrieved = md(item.get("source")), md(item.get("query")), md(item.get("retrieved_at"))
        link = f" · [consulta]({url})" if url else ""
        provenance_lines.append(f"- **{source_value}:** consulta {query}; coletado em {retrieved}{link}")
    if not provenance_lines:
        provenance_lines = ["- Proveniência detalhada não disponível no registro."]
    license_verified = access.get("license_verified") is True
    license_text = md(access.get("license")) if license_verified else "Não verificada. Não presumir permissão de reprodução."
    license_url = _safe_url(access.get("license_url")) if license_verified else None
    license_line = f"{license_text} · [licença]({license_url})" if license_url else license_text
    conflicts = record.get("metadata_conflicts") or []
    conflict_lines = [f"- Campo {md(item.get('field'))}: {md(item.get('values'))}" for item in conflicts if isinstance(item, dict)]
    if not conflict_lines:
        conflict_lines = ["- Nenhum conflito bibliográfico registrado pelas bases consultadas."]
    return f"""---
title: {json.dumps(title, ensure_ascii=False)}
doi: {json.dumps(doi, ensure_ascii=False)}
pmid: {json.dumps(record.get('pmid'), ensure_ascii=False)}
pmcid: {json.dumps(record.get('pmcid'), ensure_ascii=False)}
openalex_id: {json.dumps(record.get('openalex_id'), ensure_ascii=False)}
editorial_status: evidence-dossier
generated_at: {datetime.now(timezone.utc).isoformat(timespec='seconds')}
---

# {title}

## Identificação bibliográfica

- **Autores:** {md(authors)}
- **Data de publicação:** {md(record.get('publication_date'))}
- **Periódico/fonte:** {md(record.get('venue'))}
- **Tipo de publicação:** {md(record.get('type'))}
- **DOI:** {md(doi)}
- **PMID:** {md(record.get('pmid'))}
- **PMCID:** {md(record.get('pmcid'))}
- **OpenAlex ID:** {md(record.get('openalex_id'))}
- **Acesso aberto indicado pela fonte:** {md(access.get('is_open_access', record.get('is_open_access')))}
- **Licença verificada:** {license_line}
- **Categorias de descoberta:** {md(topics)}
- **Bases que forneceram metadados:** {md(record.get('source_databases') or record.get('source_database'))}
- **Fonte primária:** {source_link}

## Proveniência dos metadados

{chr(10).join(provenance_lines)}

## Conflitos e avisos bibliográficos

{chr(10).join(conflict_lines)}

## Estado da evidência — verificar na publicação original

- **Situação de revisão por pares:** A confirmar diretamente na fonte editorial.
- **Retratação/correção/expressão de preocupação:** Verificar em registros oficiais e na publicação.
- **Financiamento e conflitos de interesse:** Extrair e conferir no artigo original.
- **Protocolo/registro prévio:** Verificar quando aplicável.
- **População e contexto:** Pendente de leitura da fonte primária.

## Registro de leitura científica — preenchimento humano obrigatório

> Nenhum resultado, método, limitação ou conclusão é inferido dos metadados. Leia a publicação original e registre abaixo notas autorais, sem copiar abstracts/resumos ou texto integral.

### Pergunta e objetivo
Pendente de leitura.

### Desenho do estudo e métodos
Pendente de leitura.

### População, amostra, dados ou materiais
Pendente de leitura.

### Resultados principais e medidas
Pendente de leitura. Registrar estimativas, unidades, intervalos de confiança e valores relevantes após conferência na publicação.

### Limitações declaradas pelos autores
Pendente de leitura.

### Limitações identificadas na revisão independente
Pendente de avaliação.

### O que a fonte permite afirmar
Pendente de leitura e avaliação.

### O que a fonte não permite afirmar
Pendente de leitura e avaliação.

### Relação com outras evidências e divergências
Pendente de leitura comparativa.

## Avaliação crítica e integridade da fonte

- [ ] A publicação original foi aberta e lida; metadados de indexadores não substituíram a leitura.
- [ ] Título, autores, data, periódico e identificadores correspondem à publicação.
- [ ] Tipo de estudo e estado de revisão por pares foram confirmados.
- [ ] Métodos, população e tamanho amostral foram conferidos.
- [ ] Resultados foram conferidos nas tabelas/figuras originais.
- [ ] Limitações, vieses e validade externa foram avaliados.
- [ ] Retratações, correções, financiamento e conflitos foram verificados.
- [ ] Licença foi conferida na fonte; OA/gratuidade não foram tratados como licença.
- [ ] Nenhum abstract/resumo ou texto integral de terceiro foi copiado para este repositório.
- [ ] Cada afirmação editorial está ligada a uma fonte verificável.

## Decisão editorial humana

- **Recomendação:** Pendente.
- **Revisor humano responsável:** Pendente.
- **Data da revisão:** Pendente.
- **Decisão:** Pendente (seleção para dossiê não equivale a aprovação de publicação).
- **Justificativa:** Pendente.

---
*Documento interno de trabalho do 2ex-lab. Metadados de descoberta não equivalem a validação científica, endosso editorial ou revisão por pares.*
"""

def main() -> None:
    if not INBOX.exists():
        raise SystemExit("Discovery inbox not found. Run the literature discovery workflow first.")
    records = json.loads(INBOX.read_text(encoding="utf-8")).get("records", [])
    requested = set()
    for item in os.environ.get("SELECT_DOIS", "").split(","):
        if not item.strip():
            continue
        doi = normalize_doi(item.strip())
        if not doi:
            raise SystemExit(f"Invalid DOI in editorial selection: {item.strip()}")
        requested.add(doi)
    known = {normalize_doi(record.get("doi")) for record in records if record.get("doi")}
    missing = sorted(requested - known)
    if missing:
        raise SystemExit("Requested DOI(s) missing from inbox: " + ", ".join(missing) + ". No partial dossiers generated.")
    selected = [record for record in records if record.get("editorial_status") == SELECTED_STATUS or normalize_doi(record.get("doi")) in requested]
    if not selected:
        raise SystemExit("No records selected. Mark records selected-for-synthesis or provide exact DOIs in workflow input.")
    OUT.mkdir(parents=True, exist_ok=True)
    created = 0
    for record in selected:
        identifier = record.get("doi") or record.get("pmid") or record.get("pmcid") or record.get("openalex_id") or record.get("title", "")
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
