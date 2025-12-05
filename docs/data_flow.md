\# Cognitive Crowbar – Data Flow



This document provides a simple overview of how data moves through Cognitive

Crowbar across its three stages.



---



\## 1. Input Stage



\*\*Source:\*\* User-provided text files



\- Location: directory specified via `--input`

\- Types: `.txt` and `.md`

\- Scope: only files under the specified directory (recursive)



Data is read into memory in small chunks at a time, processed, and discarded.

Crowbar does not maintain a persistent database.



---



\## 2. Pattern Sampling (`init`)



From input text:



1\. Files are scanned recursively.

2\. Each file is split into chunks using double newlines as separators.

3\. Each chunk is:

&nbsp;  - Trimmed of leading/trailing whitespace

&nbsp;  - Measured using simple text metrics

4\. Chunks are sorted by a basic entropy-like score (type–token ratio).

5\. The top N and bottom N chunks are selected as examples.



\*\*Output:\*\*



\- `pattern\_samples.json` in the profile directory, containing:

&nbsp; - High-entropy examples

&nbsp; - Low-entropy examples

&nbsp; - Reserved field for possible future “transition” examples



---



\## 3. Reflection Stage (`reflect`)



From `pattern\_samples.json`:



1\. Each example is printed to the terminal.

2\. The user is asked optional questions.

3\. The user’s responses are stored per example.



\*\*Output:\*\*



\- `introspective\_notes.json` in the profile directory, containing:

&nbsp; - Whether the user reported any associated internal state

&nbsp; - Any descriptive text they entered

&nbsp; - A simple help/hinder/neutral label if provided



---



\## 4. Summary Stage (`summarize`)



From `introspective\_notes.json`:



1\. All descriptive fields are concatenated.

2\. A basic tokenization process extracts words with length ≥ 4.

3\. A frequency count is computed.

4\. The most common terms are taken as a compact summary of the user’s wording.



\*\*Outputs:\*\*



\- `mechanisms.json`:

&nbsp; - `common\_terms`: list of frequent terms

&nbsp; - `notes\_summary`: explanation of what the terms represent

\- `README.md`:

&nbsp; - Human-readable summary of common terms and a reminder that the file is

&nbsp;   generated from the user’s own descriptions



---



\## 5. Deletion and Portability



The profile directory is fully self-contained:



\- It can be backed up, moved, or deleted.

\- No external dependencies are required to inspect the files.

\- Any plain-text editor can open the JSON and Markdown outputs.



There is no hidden state outside the profile directory.



This simple data flow is intentional: it keeps the system inspectable, portable,

and easy to reason about for both users and reviewers.



