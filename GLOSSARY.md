# Glossary (Repo Excerpt)

For the full glossary, see: https://github.com/instance001/Whatisthisgithub/blob/main/GLOSSARY.md

This file contains only the glossary entries for this repository. Mapping tag legends and global notes live in the full glossary.

## Cognitive_Crowbar
| Term | Alternate term(s) | Alt map | External map | Relation to existing terminology | What it is | What it is not | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cognitive Crowbar v0.1 | crowbar | ~ | ~ | Local reflection instrument | CLI tool that samples user text, prompts for subjective state notes, and writes structured outputs (pattern_samples.json, introspective_notes.json, mechanisms.json) | Not an AI/ML model; not diagnostic or psychological typing | Cognitive_Crowbar/README.md |
| Init stage | init | ~ | ~ | Data sampling step | Reads .txt/.md corpus, chunks text, computes simple metrics, selects high/low-entropy snippets, writes pattern_samples.json | Not analyzing meaning; no network calls | Cognitive_Crowbar/README.md |
| Reflect stage | reflect | ~ | ~ | Guided prompt step | Presents sampled snippets and records user-authored descriptions of internal states; allows skip/unsure; writes introspective_notes.json | Not imposing labels; not automated inference | Cognitive_Crowbar/README.md |
| Summarize stage | summarize | ~ | ~ | Term extraction step | Extracts frequent terms from notes, writes mechanisms.json and README summary of user wording | Not a classifier; no external data | Cognitive_Crowbar/README.md |
| Safety protocol | safety_protocols.md | = | ~ | Usage safeguard | Guidance for handling vulnerable users/sensitive material when running Crowbar | Not a compliance certification | Cognitive_Crowbar/docs/safety_protocols.md |
