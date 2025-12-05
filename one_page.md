\# Cognitive Crowbar – One-Page Overview



\*\*What it is:\*\*  

Cognitive Crowbar is a small, local command-line tool that helps users explore

how different patterns in their writing relate to their own internal states. It

does this in a strictly transparent, mechanism-based way, without any hidden

models or psychological inference.



---



\## How it works



1\. \*\*Input\*\*  

&nbsp;  The user points Crowbar at a directory of `.txt` or `.md` files

&nbsp;  (e.g. notes, journals, exported conversations).



2\. \*\*Pattern sampling\*\*  

&nbsp;  Crowbar splits the text into chunks, computes simple metrics (length, word

&nbsp;  count, type–token ratio), and selects a few representative snippets at the

&nbsp;  “high-entropy” and “low-entropy” ends of that spectrum.



3\. \*\*Reflection prompts\*\*  

&nbsp;  For each snippet, the tool displays the text and optionally asks:

&nbsp;  - Whether this kind of text corresponds to any noticeable internal state.

&nbsp;  - How that state might be described in the user’s own words.

&nbsp;  - Whether that state tends to help, hinder, or feel neutral.



4\. \*\*Summary\*\*  

&nbsp;  Crowbar then produces:

&nbsp;  - `pattern\_samples.json` – the sampled text snippets  

&nbsp;  - `introspective\_notes.json` – the user’s answers  

&nbsp;  - `mechanisms.json` – a basic summary of frequently used descriptive terms  

&nbsp;  - A short Markdown summary of the user’s own wording



---



\## What it is not



\- Not a diagnostic, therapeutic, or psychological tool  

\- Not a personality test or typing system  

\- Not an AI model or machine learning pipeline  

\- Not a replacement for professional advice



Crowbar does not infer traits or conditions. It only records what the user

chooses to say about their own text.



---



\## Design principles



\- \*\*Local-only\*\*: All processing happens on the user’s machine.  

\- \*\*Transparent\*\*: Uses simple, explainable metrics only.  

\- \*\*Non-diagnostic\*\*: No labels, types, or scores are assigned.  

\- \*\*User-authored\*\*: The content of the “profile” is entirely the user’s own text.



---



\## Intended use



Cognitive Crowbar is designed as a safe, low-level building block for:



\- Individuals interested in understanding their own thinking patterns  

\- Researchers exploring mechanism-based cognition tools  

\- Educators teaching structured self-reflection or meta-cognition  

\- Developers building higher-level systems that respect user agency



It can be used on its own or as a component in larger open-source cognition

toolchains.



