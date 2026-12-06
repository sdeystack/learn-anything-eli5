# How RAG works — the librarian

## Metaphor
A library. A librarian who fetches only the 5 sticky notes that match your question. A student who reads only those 5 notes and writes the answer, showing which note each part came from.

## Concept
RAG (retrieval-augmented generation) has two jobs. Retrieval finds the relevant pieces of your documents. Generation writes an answer using only those pieces, with citations. If the answer is wrong, ask: did the librarian fetch the wrong notes, or did the student misread the right ones?

## Step
Ask a question. Watch which 5 chunks come back before any answer is written. Judge the chunks first.

## Check
In your own words: what does the librarian hand over, and what is the student allowed to use?

## Source
General knowledge — verify against the RAG from Scratch course by Lance Martin (freeCodeCamp) or your framework's official docs.
