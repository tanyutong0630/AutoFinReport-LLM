# Architecture

- `afr.ingest`: load TB and facts; validate schema
- `afr.generate`: assemble prompts; produce drafts (stubbed locally)
- `afr.controls`: red-team & guardrail checks
- `afr.tagging`: map to XBRL-like schema and export
- `afr.audit`: persist artifacts, metadata, versions
