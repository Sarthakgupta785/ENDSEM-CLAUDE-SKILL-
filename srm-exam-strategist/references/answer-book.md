# The answer book PDF

## Contents of the PDF, in order

Put a clickable **Contents** page straight after the cover.

1. **Cover:** subject, code, regulation, papers used (exam, month, year), and "Based on past papers. Doesn't guarantee future questions."
2. **Paper pattern (1 page):** parts, marks, choices, unit mapping, time per answer.
3. **Common topics at a glance:** unit | master question | papers it appeared in | marks.
4. **One chapter per unit**, each starting on a new page:
   - Unit topics, and the pair to prepare for an either/or
   - Common topics, most-asked first
   - Backup topics
   - Not asked yet (2-line summaries)
5. **Last pages:** formulas and differences, errors found in the notes, files not used or not readable.

## Each common topic has these parts

| Part | What it holds |
|---|---|
| **Heading** | Topic, class badge, "Asked in N of M papers", marks |
| **Asked as** | Paper, question number and marks for each time, with how the wording varied |
| **Answer structure** | Headings in writing order with the marks each earns (label "Estimated split" unless an official scheme exists) |
| **Full answer** | What the student writes: definition, headed explanation, diagram, example, conclusion. Long enough for the marks |
| **Diagram** | Drawn, labelled, simple enough to copy by hand, with a one-line caption |
| **Keywords** | Terms to underline |
| **If asked for other marks** | What to add for 15 or drop for 8 |
| **Lose-marks traps** | Common mistakes, only real ones |

Backup topics: asked as, structure, a shorter answer, keywords.

**Numerical topics:** solve the actual past question step by step, then give the general method and one variation to practise with its answer. Compute with a tool. **Code topics:** run the code if possible and show real output.

## Writing for marks

- Write the answer itself, not advice about the answer.
- Match length to marks and time: roughly 1 page of handwriting per 3–4 marks (Assumption).
- Start each answer with a definition that could score on its own. Use headings, numbered points and a diagram or table in every long answer.
- Use the faculty notes' terms first. Content added from general knowledge is fine when the notes have gaps: mark that topic "Notes incomplete: written from general knowledge, check against your text".
- Past questions: cite paper and number. Don't copy whole papers into the PDF, and leave out watermarks, names and register numbers.

## Diagrams: add one wherever the answer needs it

Add a diagram when the question says draw, diagram, architecture, flow, structure or tree, or when the topic is a system, process, protocol, network, circuit, cycle, parse, layered model or algorithm. Also add one if a sketch would earn marks. Skip it for pure definitions, derivations without geometry, and short lists: a decorative diagram wastes exam time.

- Draw inline SVG with the template's `.b` (box) and `.l` (line) styles: labelled boxes, arrows, at most about 10 parts, copyable by hand in 2–3 minutes. Give every `marker` id a unique name.
- Use real notation for the subject: parse trees, gate symbols, plots with axes and units, stack layers.
- Trees, charts and matrices must be correct for the actual question. Check each one against the worked answer.
- Every figure has a caption and a one-line drawing order. Use a comparison table, not a diagram, for differences.
- If an important diagram is only in an unreadable slide, redraw it from sound knowledge and mark it "Redrawn: compare with your slide".

## Interactive parts

- Clickable contents, with tick boxes to mark by hand or with a PDF pen
- Unit menu at the start of each unit, "Related" links between connected topics, and "Back to contents" after every topic
- PDF bookmarks from the headings (made by the Chrome and Edge converter; not guaranteed in others, so keep the in-page links)

Give every topic a unique id (`u2t3`), and point links only at ids that exist. Don't use JavaScript, forms, hidden answers or outside links: most phone PDF readers ignore them.

## Building it

1. Copy `templates/answer-book.html` and fill it in. Draw diagrams as inline SVG or as a `<pre class="fig">` block. Keep everything in one file with no internet links.
2. Run `python scripts/make_pdf.py <book.html> <book.pdf>`. It uses whichever converter is installed.
3. If the script finds no converter, build the PDF with any PDF tool available in the session. If there is none, deliver the HTML and say how to print it to PDF. Don't claim a PDF was made.
4. **Check the PDF before delivering:** it opens, page count is sensible, every unit and every common topic is present, symbols and formulas show correctly, no text or diagram is cut off, no MCQs, every link works, and every topic that needs a diagram has one. View the pages as images if possible; otherwise extract the text and say the layout wasn't viewed.
