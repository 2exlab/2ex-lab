# Editorial and evidence policy

## Purpose

2ex-lab helps readers discover and understand scientific research. It does not replace peer review, clinical advice, or the judgment of qualified specialists.

## Source hierarchy

Prefer sources in this order, according to the claim being made:

1. Original research articles and official datasets.
2. Systematic reviews and meta-analyses.
3. Peer-reviewed review articles and scholarly books.
4. Official reports from recognized scientific institutions.
5. Preprints, clearly labeled as not yet peer reviewed.
6. Reputable secondary sources for context only.

A source's prestige does not remove the need to inspect its methods, limitations, date, and relevance.

## Internet trends and editorial discovery

Internet trends may be used as **signals for discovering and prioritizing topics**, never as evidence that a scientific or clinical claim is true.

When a topic is prompted by a trend, the editorial record must:
- Identify the public trend or discussion that prompted the topic and record its URL and the date it was observed.
- Describe the trend neutrally, without treating virality, search volume, influencer commentary, or social engagement as scientific validation.
- Search for relevant original studies, systematic reviews, meta-analyses, official datasets, and recognized institutional guidance.
- Compare each substantive claim with the underlying evidence and explain when evidence is absent, preliminary, conflicting, or indirect.
- Distinguish clearly between what is trending, what research supports, and what remains unknown.
- Avoid amplifying misinformation, sensational headlines, diagnostic self-tests, or causal claims unsupported by the evidence.
- If robust evidence is not yet available, either hold the article as a draft or publish only an explicitly exploratory “what we know so far” analysis, with the evidence gaps prominent.
- Keep the named human-review and publication gates unchanged. Trend-driven content is never auto-approved or auto-published.

On published articles prompted by an internet trend, display a transparent trend-origin label and link to the public source that prompted the topic. The trend source documents the origin of the question; scientific references support the article's findings.
## Required article metadata

Every research synthesis should record:
- Title and authors, when available.
- Publication venue and publication date.
- DOI or stable source URL.
- Source type and peer-review status, when known.
- Research question and methods.
- Main findings, with links to supporting sources.
- Limitations, uncertainty, and conflicts of interest when reported.
- Date accessed or last checked.
- Editorial status and reviewer.
- For approved or published content, the human reviewer's full name and review date in `humanReviewedBy` and `humanReviewedAt`.
- For trend-driven content, the public trend source URL and date observed.
- The 2ex-lab founder and human editorial reviewer is Rodolfo Calado, as recorded for the ten articles reviewed in November 2026.

## Writing rules

- Separate what the source reports from our interpretation.
- Never invent quotations, statistics, citations, methods, or author details.
- Attribute numerical claims to a specific source.
- Explain uncertainty and conflicting evidence.
- Avoid causal language when the study only supports association.
- Label preprints and non-peer-reviewed material prominently.
- Do not present automated summaries as expert or peer review.
- AI-assisted review may be disclosed in `reviewedBy`, but it never substitutes for a named human reviewer.

## Internet trends and editorial relevance

Trends from search, social platforms, news, communities, and public discussion may be used as discovery signals and to understand readers’ questions. They are not scientific evidence and do not, by themselves, justify an article. Before proposing a trend-led synthesis, the editor must verify that the subject is materially relevant to twice-exceptionality (2e), giftedness/high abilities, or neurodivergence, and locate reliable primary research or authoritative scientific sources. If evidence is weak, absent, contradictory, or not yet available, publish no scientific conclusion: either decline the topic or prepare a clearly labeled explainer about what is known, unknown, and still being studied.

Trend-led content must distinguish the viral claim or public narrative from what the research actually shows; link to the original trend signal and scientific sources; record when and where the signal was observed; avoid sensational headlines and unsupported causal claims; and disclose uncertainty, conflicts, and commercial interests. Never frame a trend as a diagnosis, treatment recommendation, or consensus. A trend does not bypass source verification, named human review, accessibility checks, or the normal publication gates. See `docs/trend-monitoring.md`.

## Publication gates

A draft may be approved or published only after:
1. Source links and bibliographic metadata are checked.
2. Claims are compared with the underlying source.
3. Limitations and uncertainty are represented fairly.
4. A human editor substantively reviews the work and records their identity and date in `humanReviewedBy` and `humanReviewedAt`.
5. Accessibility, metadata, and links are checked.

The content schema rejects `approved` and `published` records that lack the human review fields. The reviewer must be identified by name, not by a generic role or team label. This is a technical safeguard, not proof that the review was adequate: the named reviewer remains accountable for the actual review.

Automation may discover sources, normalize metadata, and prepare drafts. It must not silently approve or publish scientific claims.

## Corrections

Corrections should be visible, dated, and described. Preserve a revision history and update affected claims when source papers are corrected or retracted.
