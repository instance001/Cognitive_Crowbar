\# Cognitive Crowbar – Safety Protocols



Cognitive Crowbar is designed to be a conservative, low-risk tool. This document

describes its intended safety properties and constraints.



---



\## 1. Scope and Intended Use



Cognitive Crowbar is a \*\*reflection aid\*\*. It is intended for:



\- Individuals exploring how their own writing relates to their internal

&nbsp; experience

\- Researchers building mechanism-based cognitive tools

\- Educators teaching structured self-reflection



It is \*\*not\*\* intended for:



\- Psychological diagnosis

\- Mental health assessment

\- Personality typing

\- Any form of evaluation or labeling of individuals



---



\## 2. No Inference or Scoring



Crowbar does not:



\- Infer traits, types, or conditions

\- Assign scores or rankings to people

\- Perform sentiment analysis or emotion detection

\- Use any hidden models (statistical, ML, or otherwise)



The only “profile” it produces is:



\- the user’s own text snippets, and

\- their own descriptions and labels, as they choose to provide them.



---



\## 3. Local-Only Operation



Crowbar:



\- Does not send data over the network

\- Does not contact any remote API or service

\- Reads only from directories explicitly specified by the user

\- Writes only to the profile directory specified by the user



There is no background process or automatic data collection.



---



\## 4. User Control and Consent



Users maintain control at all times:



\- They choose which text files to include.

\- They can skip any reflection question by answering “skip” or closing the

&nbsp; program.

\- They can delete the output files after use.

\- They can review all generated files in a plain-text editor.



When using Crowbar with others (e.g. in a classroom or study):



\- Make sure participants understand what the tool does and does not do.

\- Clarify that they can decline to answer any questions.

\- Clarify that they can ask to delete their data at any time.



---



\## 5. Handling Sensitive Content



If working with sensitive text (e.g. journals, private notes, or exported

conversations):



\- Consider using encrypted storage or disk-level encryption.

\- Avoid copying sensitive text outside the machine where the tool is running.

\- Do not upload the generated JSONs or text files to public repositories unless

&nbsp; you are certain they contain no private information.



If you are not sure whether it is appropriate to use Crowbar in a particular

setting, err on the side of caution.



---



\## 6. Research and Ethics



When used in a research setting:



\- Obtain informed consent where appropriate.

\- Explain the tool’s mechanism and limitations.

\- Treat the outputs as self-report material, not as measurement of traits.

\- Follow relevant ethics review or IRB guidance for your institution.



---



\## 7. Modification and Redistribution



If you modify Crowbar:



\- Preserve the non-diagnostic, non-inferential nature of the tool unless you

&nbsp; very clearly state otherwise.

\- Update documentation to accurately describe any changes.

\- Keep safety considerations front and center in derivatives.



Cognitive Crowbar is released under AGPL-3.0; see the `LICENSE` file for full

details.



