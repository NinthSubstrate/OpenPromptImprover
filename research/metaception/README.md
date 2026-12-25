# METACEPTION: a pilot study

**[Read the paper (PDF)](METACEPTION.pdf)** by Ninth Substrate, 25 December 2026. It is a small pilot and has not been peer reviewed.

METACEPTION is a closing note that tells an AI its prompt was improved automatically, and asks it to improve the prompt once more before answering. We tested it on one small model, LFM3-1.7B. **It did not help.** Items correct out of 30:

| Test | Reply limit | Improved prompt | With METACEPTION |
|---|---|---|---|
| GSM8K (math) | 1,000 tokens | 27 | 23 |
| GSM8K (math) | 4,096 tokens | 29 | 24 |
| IFEval (following instructions) | 1,000 tokens | 15 | 11 |
| IFEval (following instructions) | 4,096 tokens | 15 | 11 |

With 30 items per test, each gap on its own could still be chance (p = 0.062 to 0.125). The method is meant for strong models, and none has been tested.

## Files

- `PROTOCOL.md`: the plan, written before any results.
- `items.json`, `prompts.json`, `replies.jsonl`, `results.json`: the items, prompts, replies and scores.
- `prompts.mjs` builds the prompts from the app, `run.py` gets the replies from a llama.cpp server on port 8791, `score.py` scores them, and `test_score.py` tests the scorer.
- `longer/`: the 65 replies that hit the 1,000-token limit, generated again with a limit of 4,096. `LIMIT.md` is the plan.
- `followup/`: a separate test of a change to Clear Prompt, the app's default. `FOLLOWUP.md` is the plan.
- `followup/say-no-first.json`: a quick check of Say No First, another of our methods, on ten vague requests. Its first replies are also in `replies.jsonl`, marked `gate`. The paper does not report it.
- `paper.py` and `tables.py` build `paper.html` from `text/`, the results and arXiv records.

**The replies are raw output from a small model.** Many are wrong, and some make up facts about real people and companies. Do not use them as a source.

## Run it again

1. Copy the files in this folder, `followup/` and `longer/` into one folder.
2. Add GSM8K's `test.jsonl` as `data/gsm8k_test.jsonl`, IFEval's `input_data.jsonl` as `data/ifeval.jsonl`, and Google's `instruction_following_eval` code as `ifeval/`. Install that code's requirements.
3. To check our scores, run `score.py replies.jsonl results.json`, `score2.py` and `score3.py`.
4. To rebuild the prompts, use the app from the [OpenPromptImprover](https://github.com/NinthSubstrate/OpenPromptImprover) history. The pilot used `index.html` at commit `a1dda39`. The follow-up compared that version, saved as `app-before.html`, with the one at `8d16413`.

New replies can differ from ours even at temperature 0, because the server works on several requests at once.

## Licenses

Our text, code and results are under the [MIT License](https://github.com/NinthSubstrate/OpenPromptImprover/blob/main/LICENSE). The test items belong to their authors. See [THIRD_PARTY.md](THIRD_PARTY.md).
