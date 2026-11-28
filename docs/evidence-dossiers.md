# Evidence dossiers and synthesis workflow

The synthesis-preparation step is deliberately gated by an explicit editorial decision.

## Select records

1. Run [Discover scientific literature](../.github/workflows/discover-research.yml) or open an existing discovery inbox.
2. Review a candidate in `data/discovery/inbox.json`.
3. Only after deciding it is relevant, change its `editorial_status` from `discovered` to `selected-for-synthesis`.
4. Commit the editorial selection.

## Generate dossiers

Open GitHub Actions → **Prepare evidence dossiers** → **Run workflow**.

The workflow creates a pull request containing one Markdown dossier per selected record under `data/synthesis/`.

## What the dossier contains

- Bibliographic metadata and links to the primary source.
- Verification tasks for DOI, publication type, peer-review status, corrections/retractions, licensing, funding and conflicts of interest.
- A structured template for question, methods, sample/data, results, limitations and proportional conclusions.
- An editorial decision record.

## Important boundaries

The generator does not write findings, infer outcomes from citation counts, or copy abstracts/full text into the repository. Every scientific statement must be checked against the original publication. OpenAlex metadata and open-access flags are discovery aids, not proof of peer review, methodological quality, or reuse permission.

A dossier is not an article and does not enter the Astro content collection. Publication still requires a separately authored article, human review, and the repository's editorial metadata checks.
