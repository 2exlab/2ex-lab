# Automated literature discovery

The weekly discovery job queries the OpenAlex Works API using the editable profile in `config/research-topics.json`. It stores normalized metadata in `data/discovery/inbox.json` and opens a pull request for editorial review.

## Schedule and manual run

- Schedule: Mondays at 09:00 UTC.
- Manual run: GitHub → Actions → Discover scientific literature → Run workflow.
- No API key or repository secret is required for the initial OpenAlex integration.

## What the collector does

- Searches across the initial 11 editorial categories.
- Looks back 30 days by default (configurable), with an upper publication-date bound of the current UTC runner date.
- Rejects future-dated records defensively and removes previously cached records whose publication dates are in the future.
- Stores title, authors, publication date, work type, venue, DOI, OpenAlex ID, open-access metadata, citation count and source URL when available.
- Deduplicates by DOI, falling back to OpenAlex ID.
- Preserves existing editorial metadata when records are encountered again.
- Flags retracted works out of the discovery query and retains a retraction field in normalized records.

## Editorial safeguards

Discovery is not peer review. Citation counts are contextual metadata, not a quality score. Open-access status does not automatically grant permission to republish full text. Records must be checked against the publisher or repository source before synthesis. Automated discovery does not create or publish article pages.

The pull request is the human review boundary. Editors should verify DOI resolution, author list, publication type, retraction/correction notices, relevance, licensing and evidence limitations before promoting a record into a synthesis workflow.

## Data location

- Profile: `config/research-topics.json`
- Collector: `scripts/discover_research.py`
- Inbox: `data/discovery/inbox.json`
- Workflow: `.github/workflows/discover-research.yml`

The inbox is a discovery queue, not a bibliography of endorsed 2ex-lab conclusions.
