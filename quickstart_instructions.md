🏁 Cognitive Crowbar – Quickstart (Example Run)



This example shows how to run Cognitive Crowbar end-to-end using the sample files included in the examples/ directory.



All commands assume you are in the root folder of the repository (where crowbar\_v0\_1.py lives).



1\. Create a profile from the example corpus

python crowbar\_v0\_1.py init \\

&nbsp; --input examples/sample\_corpus \\

&nbsp; --out examples/generated\_profile





This will:



read all .txt/.md files in examples/sample\_corpus/



extract several text samples



generate pattern\_samples.json in examples/generated\_profile/



2\. Run the guided reflection step

python crowbar\_v0\_1.py reflect \\

&nbsp; --profile examples/generated\_profile





You will be asked a few optional questions about the samples Crowbar extracted.



All answers are:



local-only



optional



non-psychological



stored as plain text in introspective\_notes.json



If you prefer not to answer a question, you can enter skip.



3\. Generate a mechanism summary

python crowbar\_v0\_1.py summarize \\

&nbsp; --profile examples/generated\_profile





This creates:



mechanisms.json



README.md inside the profile folder (human-readable summary)



The tool does not perform any interpretation.

It only organizes your own words into a structured profile.



4\. Review the example output



You can explore the files Crowbar produced:



examples/generated\_profile/

├── pattern\_samples.json

├── introspective\_notes.json

├── mechanisms.json

└── README.md





These show what a complete Crowbar run looks like.



5\. Run Crowbar on your own text



Replace the example folder with a folder of your choosing:



python crowbar\_v0\_1.py init \\

&nbsp; --input path/to/your\_text\_files \\

&nbsp; --out my\_profile



python crowbar\_v0\_1.py reflect --profile my\_profile

python crowbar\_v0\_1.py summarize --profile my\_profile





Crowbar works with any .txt or .md files you point it at.

