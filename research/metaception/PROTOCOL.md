# METACEPTION pilot: plan, written before any results were seen

**Question.** Does ending an automatically improved prompt with METACEPTION change how well a model does the task?

**Reader.** LFM3-1.7B (community "Uncensored" build, Q6_K), run locally on a processor with llama.cpp, thinking off, temperature 0, at most 1,000 tokens per reply. This is a small reader. METACEPTION is meant for strong ones, so this pilot cannot show that it works for them.

**Conditions.** Every item gets all five.
1. raw: the item as written
2. improved: the app's Clear Prompt output for the item
3. rar: improved, ending with "Rephrase and expand the question, and respond." (Deng et al., 2023)
4. noframe: improved, ending with METACEPTION without its first paragraph, which holds the "simpler system to a smarter one" framing
5. metaception: improved, ending with the full text

**Items.** Random samples, Python seed 2026: 30 from the GSM8K test set, 30 from IFEval. GSM8K items end with a request for the line "Answer: <number>".

**Measures.** GSM8K: exact match on the final number. IFEval: every instruction in the item followed, by Google's own checker. Main score: the part after the last "## Answer" heading if there is one, otherwise the whole reply. Second score: the whole reply, because that is what a person sees. Also: reply length, and how many replies were cut off.

**Comparisons.** metaception against improved (main), against rar, and against noframe. Paired, exact McNemar test, two-sided. Differences with 95% bootstrap intervals.

**Decision for the app.** The ending is on by default only if metaception is not lower than improved on either set. Otherwise it stays a choice.

**What this size can show.** With 30 items per set, only large differences (about 25 points) can be told from chance.
