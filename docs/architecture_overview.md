\# Cognitive Crowbar – Architecture Overview



Cognitive Crowbar is intentionally small and transparent. It is built as a

three-stage command-line tool:



1\. `init` – pattern sampling

2\. `reflect` – guided user reflection

3\. `summarize` – simple summary generation



All code lives in a single Python file (`crowbar\_v0\_1.py`) and uses only the

standard library.



---



\## Stage 1: `init` (pattern sampling)



\*\*Inputs:\*\*



\- `--input`: directory containing `.txt` or `.md` files

\- `--out`: profile directory to write outputs into

\- `--samples`: number of examples to select at each end of the spectrum



\*\*Process:\*\*



1\. Recursively scans the input directory for `.txt` and `.md` files.

2\. Splits each file into chunks using a simple double-newline rule.

3\. Computes basic metrics for each chunk:

&nbsp;  - character length

&nbsp;  - word count

&nbsp;  - number of unique words

&nbsp;  - type–token ratio (unique / total words)

4\. Uses type–token ratio as a simple “entropy-ish” score:

&nbsp;  - higher ratio → more varied vocabulary

5\. Sorts all chunks by this score and selects:

&nbsp;  - N highest-scoring chunks → `high\_entropy\_examples`

&nbsp;  - N lowest-scoring chunks → `low\_entropy\_examples`

6\. Saves results to `pattern\_samples.json`.



No semantic analysis is performed. The metrics are purely mechanical.



---



\## Stage 2: `reflect` (guided reflection)



\*\*Inputs:\*\*



\- `--profile`: profile directory containing `pattern\_samples.json`



\*\*Process:\*\*



1\. Loads `pattern\_samples.json`.

2\. Iterates over each sampled chunk.

3\. For each chunk:

&nbsp;  - Prints the text to the terminal.

&nbsp;  - Asks the user a small set of optional questions:

&nbsp;    - Whether any internal state is associated with this kind of text.

&nbsp;    - How it might be described.

&nbsp;    - Whether it typically helps, hinders, or feels neutral.

&nbsp;  - Accepts `yes / no / unsure / skip` for the main “feel” question.

&nbsp;  - Accepts `help / hinder / neutral / skip` for valence.

4\. Stores responses in `introspective\_notes.json`.



All prompts are optional; users can always skip or close the program.



---



\## Stage 3: `summarize` (term aggregation)



\*\*Inputs:\*\*



\- `--profile`: profile directory containing `introspective\_notes.json`



\*\*Process:\*\*



1\. Loads `introspective\_notes.json`.

2\. Extracts the `description` field from each answered entry.

3\. Tokenizes into words using simple whitespace and punctuation stripping.

4\. Counts frequency of words with length ≥ 4.

5\. Writes:

&nbsp;  - `mechanisms.json` with:

&nbsp;    - `common\_terms`: a list of frequent descriptive terms

&nbsp;    - `notes\_summary`: explanation of how these terms were obtained

&nbsp;  - `README.md` summarizing the common terms in a human-readable format.



Again, no typing or classification is performed; this is simply a compact view

of the user’s own wording.



---



\## Extensibility



The current architecture is intentionally minimal. Extensions could include:



\- Additional sampling strategies (e.g. time-based segments, file-level filters)

\- Alternate metrics beyond type–token ratio

\- Configurable prompts for `reflect`

\- More advanced summaries (e.g. grouping terms manually specified by the user)

\- Integration with visualization tools or external analysis pipelines



Any such extensions should preserve the core design constraints described in

`docs/safety\_protocols.md`.



