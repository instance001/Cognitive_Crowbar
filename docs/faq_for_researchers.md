\# Cognitive Crowbar – FAQ for Researchers



---



\### Is Cognitive Crowbar a psychological or clinical tool?



No. Crowbar is not a diagnostic or therapeutic tool. It does not attempt to

identify traits, conditions, or symptoms. It simply helps users record their own

descriptions of how certain text patterns relate to their internal experience.



---



\### What kind of data does it produce?



Crowbar produces:



\- Text snippets identified as relatively “high-entropy” or “low-entropy”

\- Self-reported descriptions of associated internal states

\- A small list of frequently used descriptive terms



All outputs are plain-text JSON and Markdown files.



---



\### Can it be used in human-subjects research?



Potentially, yes, but you should treat it as a \*\*self-report data collection

aid\*\* and follow your institution’s ethics or IRB requirements. For example:



\- Obtain informed consent where applicable.

\- Make it clear that the tool is non-diagnostic and non-evaluative.

\- Explain what data is collected and how it will be stored.



---



\### Does it use any machine learning or AI?



No. Crowbar uses only simple text statistics from the Python standard library.

There are no trained models, neural networks, or probabilistic components.



---



\### Can the metrics be customized?



Yes. The current implementation uses type–token ratio as a simple “entropy-ish”

score. Researchers are free to modify `crowbar\_v0\_1.py` to:



\- add or replace metrics

\- change how snippets are selected

\- integrate Crowbar into larger pipelines



---



\### How does this relate to broader mechanism-based cognition frameworks?



Cognitive Crowbar is designed as a small, conservative component that can plug

into mechanism-based cognition research (e.g. frameworks that treat entropy and

structure as core variables). It does not depend on any specific theory but is

intended to be interoperable with those that:



\- emphasize explicit mechanisms over black-box models

\- separate measurement from interpretation

\- respect user agency in how internal states are described



---



\### Are there plans for future versions?



Future versions may explore:



\- richer sampling strategies

\- configurable prompt sets

\- support for CSV or other output formats

\- optional integration with visualization tools



Any such changes will aim to preserve the current safety, transparency, and

non-diagnostic nature of the tool.



