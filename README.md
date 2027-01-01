![Prompter Improver: bring a rough idea, leave with a clear prompt](banner.png)

# OpenPromptImprover

The open-source web app behind [prompterimprover.com](https://prompterimprover.com). Type a rough request, and it gives you a clear prompt for ChatGPT, Claude, Gemini or any other AI.

It is one HTML file. There is nothing to install, no account, and no server.

**[Use it online](https://prompterimprover.com)** · **[Download it](https://prompterimprover.com/download/OpenPromptImprover)** · **[See every method](METHODS.md)**

> This is a preview, and it is still being built.

## Use it offline

1. [Download OpenPromptImprover.html](https://prompterimprover.com/download/OpenPromptImprover), or save `index.html` from this repo.
2. Open it in a modern browser on your computer.

It improves prompts with no connection. History, settings and backups stay in that browser. The file does not update itself.

## What it does

- **Clear Prompt**, the default, works out what kind of task you have: an email, a summary, writing, code, a comparison, a plan, a lesson, data or a review. It keeps your words and adds a role, rules, an output format and a final check. Facts only you know are marked `[add]`.
- **Improve Again** builds on the result. It asks for the facts still marked `[add]` and for what should be better, such as shorter or simpler, then adds both to the prompt. Long answers, such as code, are kept whole.
- **74 engines** add a named prompting method to your prompt, such as Chain-of-Verification, CO-STAR or Tree-of-Thoughts.
- **Two methods of our own.** *METACEPTION* tells the AI that its prompt was improved automatically, and asks it to interpret, improve and check the prompt before answering. *Say No First* has the AI refuse and ask questions until it knows enough. Both are labeled weak and experimental for now. METACEPTION did not help in [our pilot study](research/metaception), on a small 1.7B model, and has not been tested on a strong one. Each has a switch under the prompt box, and both are off every time you open the app.
- **26 short lessons** explain when to use them.
- **Agent loops** for AI that works in passes: 10 loop types with a check command, limits and 6 guards. The loop script runs Claude Code or Codex on your computer pass by pass, runs your check and holds the limits. It lets the AI change files, so commit your work first.
- **Context rules** tell the AI how to treat what it is given, with or without a loop.
- **Tools** for comparing versions, catching dropped rules, hiding secrets, saving skills, and exporting to Markdown, JSON, YAML, `SKILL.md`, DSPy or a loop script.

## What it does not do

- **It does not use AI by default.** It follows rules. You can add your own OpenAI, Anthropic or OpenRouter key to have a model do the rewriting.
- **It does not run optimizers.** GEPA, MIPROv2 and similar methods run and score many versions of a prompt. This app writes a prompt that asks an AI to follow those steps by hand. Every engine is labeled with how much one prompt can do, and [METHODS.md](METHODS.md) shows the exact text and source.
- **The score is not a quality test.** It checks structure, such as whether there is a task and an output format. The engine ratings are our opinion. Test prompts on your own examples.
- **OptimaLab is a simulation.** It scores structure and does not run your test cases.

## Privacy

The app sends nothing by default. Text leaves your device only if you open it in another service, or add an API key and run it live. Keys are kept in your browser's local storage and are left out of backups.

## Develop

Everything is in `index.html`. The tests need Node.js 22 or later and nothing else:

```bash
node --test
```

They check that each engine still matches the method it is named after. If you find one that does not, please [open an issue](https://github.com/NinthSubstrate/OpenPromptImprover/issues) with a link to the paper.

This repo is a published copy of the web app. Accepted changes are added to our main copy first, then released here.

## License

[MIT](LICENSE). Made by [Ninth Substrate](https://ninthsubstrate.com). The methods belong to their authors, who are not connected with this project.
