# Rerun with a larger reply limit: plan, written after the pilot's results and before any rerun reply

The pilot stopped replies at 1,000 tokens. 49 of its 300 replies and 16 of the follow-up's 120 were cut off, and METACEPTION was cut off more often than the improved prompt (11 against 5). This rerun asks how much of its loss came from the limit.

- Every reply that was cut off is generated again from the start, with a limit of 4,096 tokens. Model, settings and prompts stay the same.
- Replies that ended on their own are kept, because a larger limit cannot change them.
- A reply is stopped early if the same block of 20 to 600 characters repeats six times in a row (at least 400 characters in all). It is counted as unfinished and scored as it stands.
- Scores and comparisons are the same as before. The main comparison is still metaception against improved.
- The app's default does not change unless metaception is not lower than improved on either set.
- This was decided after seeing the first results, so it is a check and not a new confirmatory test.
