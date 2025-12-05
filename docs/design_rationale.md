\# Cognitive Crowbar – Design Rationale



Cognitive Crowbar is built around a few core design goals:



---



\## 1. Mechanism-Only Operation



The tool works only with:



\- observable text properties (length, variety)

\- explicit user input (their written descriptions)



It does not:



\- infer states or traits

\- use hidden models

\- attempt to reason about the user’s psychology



This keeps its behavior simple, explainable, and ethically conservative.



---



\## 2. Transparency Over Complexity



Many analysis tools rely on complex models. Crowbar takes the opposite

approach:



\- Use basic, well-understood metrics (e.g. type–token ratio).

\- Display raw text to the user.

\- Store exact copies of user responses.



If a user or reviewer wants to know “Why did it pick this snippet?” the answer

is always expressible in terms of simple text statistics and sort order.



---



\## 3. User as the Only Interpreter



The tool never suggests interpretations. It only asks:



\- whether an internal state is noticed at all

\- how that state might be described

\- whether it feels helpful, hindering, or neutral



The user can:



\- skip any question

\- change their wording at any time by re-running `reflect`

\- treat the outputs as drafts or scratch material



Crowbar is a structured notepad, not an evaluator.



---



\## 4. Minimal Dependencies



The entire tool is implemented in a single Python file using only the standard

library. This makes it easier to:



\- audit

\- package

\- port to other environments

\- integrate into existing toolchains



---



\## 5. Interoperability



The outputs are plain JSON and Markdown files:



\- they can be consumed by other tools or scripts

\- they can be version-controlled in Git

\- they can be used as input to more advanced systems if desired



Cognitive Crowbar does not prescribe how these outputs should be used; it only

promises that they will be simple to work with.



---



\## 6. Compatibility with Mechanism-Based Research



Although Crowbar is self-contained, it is designed to be compatible with

mechanism-based approaches to cognition (e.g. entropy-focused frameworks,

explicit cognitive architecture models). It provides a low-level, conservative

data-collection substrate that can be layered into more complex work if needed.



This is why the design emphasizes:



\- explicitness

\- simplicity

\- well-defined boundaries

\- user-authored content



