# Follow-up: does Clear Prompt respect a request's own format? Written before any replies.

In the pilot, the app's improved prompt followed fewer IFEval instructions than the raw request (15 against 21 of 30). Reading those failures suggested that the app's generic format and unfilled blanks compete with the request's own rules. The app was changed so that those rules come first.

Test: 40 IFEval items not used in the pilot (Python seed 2027). Conditions: raw, old (app before the change), new (app after it). Same reader, settings and checker; whole reply scored. Main comparison: new against old. The change ships if new is not lower than old. With 40 items only large differences can be told from chance.
