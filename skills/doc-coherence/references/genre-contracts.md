# Genre Contracts

A document can be coherent within a genre and still fail because it is two
genres at once. A README that alternates between a manifesto, a reference
manual, a tutorial, and a validation report has four different evidence
standards and no declared throughline. The reader keeps switching registers
without being told.

Declare the genre in the argument map. If the document is mixed, label the parts
and say what each part is for.

| Genre | Reader's question | Must have | Fails when |
| --- | --- | --- | --- |
| **Manifesto / argument** | What should I believe or do, and why? | thesis, stakes, alternative, falsifier | it asserts the conclusion and never argues it; it has no falsifier |
| **Reference** | What are the parts, and how do they relate? | taxonomy, definitions, completeness, cross-links | it narrates instead of defining; it omits a part the reader needs |
| **Tutorial** | How do I do it, in what order? | prerequisites, sequence, checkpoints, failure modes | it explains why instead of how; it skips a prerequisite |
| **Research summary** | What is known, how confident, and what is unknown? | question, method, evidence, confidence, limits | it reports conclusions without the method or the confidence |
| **Decision record** | What was decided, among what options, and what would reopen it? | context, options, criteria, decision, consequences, revisit trigger | it lists options without a decision; it has no negative consequence |
| **Mixed** | Which part am I reading now? | explicit part labels and a single throughline | the genres blur; each section meets a different standard without warning |

## Rules for mixed documents

1. **Name the parts.** Use headings that tell the reader which contract applies:
   "The argument", "The reference", "The workflow", "The evidence".
2. **Give each part its own closing.** A manifesto ends with a falsifier. A
   reference ends with the map of what it covers. A tutorial ends with a
   checkpoint.
3. **Keep one throughline.** The parts can have different jobs, but the document
   still needs a thesis that the parts serve. If the reference does not serve the
   thesis, it belongs in an appendix or a separate document.
4. **Do not let a reference section carry the argument.** A table of features is
   not evidence that the features matter.

## Diagnosing the genre

Ask:

- What does the reader need to do after reading this: believe, look up, build, or
  decide?
- Which section would a reader quote to answer that question?
- Which sections would survive if the thesis were removed? Those are reference
  material; move them or label them.

If the answer changes between sections, the document is mixed. That is allowed;
the failure is mixing without signalling.
