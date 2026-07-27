\# Cognitive Crowbar v0.1

![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)
![Local Only](https://img.shields.io/badge/Network-None-brightgreen)
![AI-Free](https://img.shields.io/badge/AI-0%25-lightgrey)
![Dependencies](https://img.shields.io/badge/Dependencies-StdLib_only-informational)
![Platform](https://img.shields.io/badge/Platform-CLI-lightblue)

Work continues at:
https://github.com/instance001/entropy-folding-eureka-cascade-hypothesis
and
https://github.com/instance001/entropy-folding-cross-domain-signal-atlas

Cognitive Crowbar is a \*\*local, text-based reflection tool\*\* that helps users explore structural patterns in their own writing and record self-authored descriptions of how different states of thinking feel.



It does \*\*not\*\* analyze, diagnose, type, or classify people.

It does \*\*not\*\* contact any external service or use AI.

It simply:



1\. Samples patterns from a folder of text files

2\. Asks the user a few gentle, optional questions

3\. Saves the answers in a structured, inspectable format



Cognitive Crowbar is designed as a \*\*mechanism-only tool\*\*:

it works with text patterns and user-provided descriptions, nothing else.



---

## Reflection Flow Map

```mermaid
flowchart TB
    corpus["User text folder<br/>.txt / .md writing samples"] --> init["init<br/>mechanical pattern sampling"]
    init --> chunks["Text chunks<br/>temporary processing"]
    chunks --> metrics["Simple visible metrics<br/>length, word count, variety"]
    metrics --> samples["pattern_samples.json<br/>selected high/low variety examples"]

    samples --> reflect["reflect<br/>guided optional questions"]
    user["User<br/>only source of interpretation"] --> reflect
    reflect --> notes["introspective_notes.json<br/>self-authored descriptions"]

    notes --> summarize["summarize<br/>basic term extraction"]
    summarize --> mechanisms["mechanisms.json<br/>common user-provided terms"]
    summarize --> profile["Profile README<br/>human-readable summary"]

    guardrails["Safety boundary<br/>no diagnosis, no labels,<br/>no AI, no external service"] -. applies to .-> init
    guardrails -. applies to .-> reflect
    guardrails -. applies to .-> summarize

    profile --> user
```



\## Key Properties



\- \*\*Local-only\*\*: All processing happens on the user’s machine.

\- \*\*Transparent\*\*: Uses simple, explainable text statistics (length, variety, etc.).

\- \*\*Non-diagnostic\*\*: No personality typing, no mental health inference.

\- \*\*User-authored\*\*: The only “interpretation” is what the user chooses to write.

\- \*\*Portable\*\*: Outputs are plain JSON and Markdown files.



---



\## What Cognitive Crowbar Is For



Cognitive Crowbar is intended for:



\- Individuals who want to better understand their own thinking patterns

\- Researchers exploring mechanism-based cognition tools

\- Developers who want a simple, inspectable substrate for future tooling

\- Educators who want to teach structured self-reflection without psychological labels



Typical use:



\- Point Crowbar at a folder of text (journal entries, exported chats, notes)

\- Let it select a few representative snippets

\- Answer optional, plain-language questions about how those states feel

\- Save the results as a small “pattern profile”



The outcome is a \*\*user-authored mini-profile\*\* of how different text patterns correspond to different internal states.



---



\## What Cognitive Crowbar Is Not



Cognitive Crowbar is \*\*not\*\*:



\- A medical, therapeutic, or psychological instrument

\- A personality test or typing system

\- A tool for detecting or inferring mental health conditions

\- An AI or machine learning model



It \*\*must not\*\* be used as a basis for diagnosis, treatment, or labeling individuals.



---



\## How It Works (High Level)



Cognitive Crowbar runs in three stages:



1\. \*\*Init – Pattern Sampling\*\*



&nbsp;  ```bash

&nbsp;  python crowbar\_v0\_1.py init --input ./my\_text\_corpus --out ./my\_crowbar\_profile



&nbsp;   Reads .txt and .md files from --input



&nbsp;   Splits them into chunks



&nbsp;   Calculates basic metrics (length, word count, variety)



&nbsp;   Selects a few examples of:



&nbsp;       relatively “high-entropy” text (more varied)



&nbsp;       relatively “low-entropy” text (more focused)



&nbsp;   Saves them to pattern\_samples.json in the profile directory



&nbsp;   Reflect – Guided Questions



python crowbar\_v0\_1.py reflect --profile ./my\_crowbar\_profile



&nbsp;   Shows each sampled snippet in the terminal



&nbsp;   Asks optional questions, such as:



&nbsp;       “Does this kind of text correspond to any noticeable internal state?”



&nbsp;       “If yes, how would you describe it (images, textures, metaphors, etc.)?”



&nbsp;       “Does this state usually help, hinder, or feel neutral?”



&nbsp;   Allows “skip” and “unsure” at every step



&nbsp;   Saves answers to introspective\_notes.json



Summarize – Basic Term Extraction



&nbsp;   python crowbar\_v0\_1.py summarize --profile ./my\_crowbar\_profile



&nbsp;       Looks for frequently used terms in the descriptions



&nbsp;       Writes a small mechanisms.json file and a human-readable README.md



&nbsp;       These files summarize the user’s own wording (no extra interpretation)



Example Workflow



mkdir my\_crowbar\_profile



python crowbar\_v0\_1.py init \\

&nbsp;   --input ./my\_text\_corpus \\

&nbsp;   --out ./my\_crowbar\_profile



python crowbar\_v0\_1.py reflect \\

&nbsp;   --profile ./my\_crowbar\_profile



python crowbar\_v0\_1.py summarize \\

&nbsp;   --profile ./my\_crowbar\_profile



Output files in my\_crowbar\_profile/:



&nbsp;   pattern\_samples.json – text snippets Crowbar selected



&nbsp;   introspective\_notes.json – your answers to reflection prompts



&nbsp;   mechanisms.json – basic term summary



&nbsp;   README.md – a short plain-language summary of your own descriptions



Installation



Requirements:



&nbsp;   Python 3.8 or newer



&nbsp;   No external Python packages (standard library only)



Usage:



&nbsp;   Download crowbar\_v0\_1.py into a directory.



&nbsp;   Ensure Python is on your PATH.



&nbsp;   Run the commands shown above from a terminal or command prompt.



Safety and Scope



Cognitive Crowbar:



&nbsp;   Does not send data over the network



&nbsp;   Does not store or upload data anywhere by itself



&nbsp;   Only reads files from the folder you explicitly point it at



&nbsp;   Always allows “skip” or “unsure” as answers



&nbsp;   Writes outputs as plain text files you can inspect or delete at any time



If you are working with vulnerable users or sensitive material, please read:



&nbsp;   docs/safety\_protocols.md



before deploying or integrating Cognitive Crowbar into a workflow.

Relation to the Symbound Research Ecosystem



Cognitive Crowbar is a standalone tool. It does not require any additional systems or frameworks.



It is compatible with a broader line of mechanism-based cognition research (including work on entropy folding and the Perpetual Cognition Reactor) but does not depend on it. Crowbar can be used on its own, or as a building block within larger cognitive tooling pipelines.

Extending Cognitive Crowbar



Developers can extend Crowbar by:



&nbsp;   Adding new sampling strategies (e.g., time-based, file-based, topic-based)



&nbsp;   Changing or expanding the reflection prompts



&nbsp;   Adding new summary routines in the summarize step



&nbsp;   Integrating the JSON outputs into other tools or visualizations



See:



&nbsp;   docs/architecture\_overview.md



&nbsp;   docs/design\_rationale.md



for a more detailed discussion of the internals.

License



This project is licensed under the GNU Affero General Public License v3.0 (AGPL-3.0).



You are free to:



&nbsp;   Use the software



&nbsp;   Study and modify it



&nbsp;   Share it



&nbsp;   Build on it, including commercially



as long as:



&nbsp;   Your modified versions remain open under the same license



&nbsp;   Networked use also preserves user access to the corresponding source



See the LICENSE file for full details.

