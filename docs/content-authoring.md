# Conteúdo científico sobre 2e e neurodivergências

Add one Markdown file per research synthesis in `src/content/pesquisas/`. The filename becomes the permanent article slug.

Only entries with `editorialStatus: published` are exposed as public article pages. A published entry must include both `reviewedBy` and `reviewedAt`; the content schema rejects publication without those human-review fields.

## Frontmatter template

```yaml
---
title: "A descriptive title for the research synthesis"
description: "A concise summary between 40 and 180 characters, grounded in the cited research."
pubDate: 2026-11-27
authors:
  - "2ex-lab Editorial Team"
category: "dupla-excepcionalidade-2e"
tags:
  - "dupla-excepcionalidade"
  - "neurodivergencia"
sourceType: "systematic-review"
evidenceStatus: "peer-reviewed"
editorialStatus: "in-review"
sourceUrl: "https://doi.org/10.xxxx/example"
citations:
  - title: "Title of the original research"
    url: "https://doi.org/10.xxxx/example"
    doi: "10.xxxx/example"
---
```

Allowed source types: original-study, systematic-review, meta-analysis, review, dataset, preprint, report.

Allowed evidence statuses: peer-reviewed, preprint, official-report, evidence-uncertain.

Editorial workflow: discovered → metadata-checked → synthesis-draft → in-review → approved → published. Use correction-needed when a published article requires investigation or correction.

Never invent DOI values, source metadata, authors, review status, or evidence. Keep drafts unpublished until the source has been checked and a human reviewer has approved the final text.
