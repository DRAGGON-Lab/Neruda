# Scientific writing guide

Follow the target journal’s current author instructions for structure,
abstract length, required statements, reference style and submission files.
Use the sections below to develop the manuscript before adapting it for
submission. Check the author and affiliation list with the responsible
scientific authors.

## Connect question, result and consequence

Open with the observation or problem a broad scientific reader needs to
understand. Narrow to a specific question and state what the work can
establish. Give the main result with the comparison that makes it meaningful,
then explain what the result changes for a reader. Use the journal’s required
abstract format. [Nature’s annotated summary guide](https://www.nature.com/documents/nature-summary-paragraph.pdf)

### Worked abstract for the synthetic capacitor example

> A charged capacitor loses voltage when it discharges through a resistor.
> We asked how closely a fixed-step forward Euler approximation tracks the
> ideal analytic discharge. We evaluated both predictions on a 0.5 s grid
> for a circuit with a 2 s time constant and an initial voltage of 4 V.
> The largest absolute gap on that grid was 0.206 V at 2 s, when the
> approximation gave the lower voltage. The analytic solution provides
> a benchmark for the chosen time step under these ideal conditions.

The first sentence gives readers the physical setting. The next two
define the comparison and its conditions. The fourth reports a magnitude,
a direction and the time at which the gap is largest. The last explains
the use of the result and bounds it to the ideal model. These are synthetic
predictions. Check the numbers against the article's generated sample
table if you change the parameters. Ask a scientist outside the specialty
to read the title and abstract and describe the question, main result and
scope in their own words. [Scientific writing 101](https://www.nature.com/articles/nsmb0210-139)

## Develop and revise the article

- Use the introduction to identify the question, scope and established basis.
- Explain the mathematical model before asking readers to interpret its
  output. Follow each display with a vertical list of symbols in reading order.
  State units, domains and assumptions next to the equation. Describe
  what a change in an input does to the output. Give the reader a value
  or limiting case they can check. In the capacitor example, increasing
  the resistance stretches the decay over time, and both predictions
  must give the specified voltage at the start.
- Organize the results around the question. Report conditions, comparisons,
  denominators and uncertainty where applicable. Mark simulated or theoretical
  quantities as such in the text, captions and slides.
- In the methods, record enough source, parameter and procedure detail for a
  reader to reproduce the comparison. Give figures versioned sources and
  explain what each line, marker and axis represents.
- Use the discussion to explain the result, identify its limits and state
  which evidence would be needed to draw a broader conclusion.

## Revise sentences and paragraphs

Give each paragraph one job. Its first sentence usually identifies the
question, result or interpretation the paragraph will develop. Follow it
with the evidence and the reasoning that connects the evidence to the
claim. Put a condition beside the claim it qualifies. If the paragraph
moves to a different question or comparison, start a new paragraph.

Place the subject and its main verb close together. Carry a familiar
term from the preceding sentence into the beginning of the next, then add
one new idea. Define a necessary technical term when it first appears and
use it consistently. For example, write “The generator computes two
predictions on the same grid. It uses the paired grid values to find the
largest absolute gap.” A reader can see the operation and the inputs to
the comparison in that order. [Effective Writing](https://www.nature.com/scitable/topicpage/effective-writing-13815989/)

## Choose tense and voice

Use the past tense for a specific completed procedure or observation.
“We evaluated both predictions at 13 times” describes this run. The
present tense suits an equation, a figure in the paper or a relationship
that holds under stated assumptions. “The Euler update scales the voltage
by the retention factor” describes the model. Mark future work and
proposed experiments explicitly.

Use active voice when the actor matters, as in “We evaluated both
predictions on the same grid.” Passive voice can keep a method or sample
in focus when its actor is already clear. Check for missing actors when
responsibility or the source of an interpretation matters. Prefer a
direct verb such as “compared” to “performed a comparison of.”
[Writing for Greater Impact](https://www.nature.com/masterclasses/writing-for-greater-impact/50732650)

## Prepare declarations and apply journal requirements

Choose the journal and article type before formatting for submission.
Their current instructions govern required headings and statements,
reference style, limits, figure and supplement formats, and submission
files. Check the instructions again before sending the manuscript.

With the responsible authors, verify author contributions, funding,
competing interests and any acknowledgements or required disclosures.
State where the data and code can be found and explain any access
conditions. Record ethics approvals and consent where the study and
journal require them. Confirm permissions for reused material. Check
that each statement describes the actual project, and get approval for
the final wording from the responsible authors.
[Nature Portfolio author guidance](https://www.nature.com/nature-portfolio/for-authors/write)

## Adapt the narrative for slides

Give each frame one message. Use the title to state that message and keep
definitions, units and relevant evidence on the same frame as the result.
Use overlays to reveal a comparison in a useful order. Check that the
handout contains the complete argument on the corresponding single page.
Give technical details their own frame when the main narrative needs space.
