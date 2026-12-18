# Recall Board

When a new AI conversation opens, how much of the last one should you have to repeat?

Recall Board is a portable way to manage ongoing work with an AI assistant. Keep decisions and reasons in project pages, active tasks in a mission list, and links to the original evidence. A small board helps you decide which page to open. You can inspect every file.

[Explore the interactive example](https://recallboard.org/#demo) · [How it evolved](STORY.md) · [Implementation roadmap](START-HERE.md) · [Worked example](OPERATIONS.md)

## Try it in two minutes

1. Read the first four lines of each file in [projects](projects/). Alternatively, review [board.py](board.py) and run `python -B board.py` with Python 3.9 or later. Run `python -B board.py --all` for the complete list. No dependencies or account required.
2. Give a fresh assistant access to this fictional folder. Ask “Why the courtyard? Have we booked the hall if it rains?” See whether it can point to the original source.
3. Check [the organizer’s words](evidence/venue.md). The courtyard has step-free access. The hall is only a proposal.
4. In a disposable copy try the [correction exercise](OPERATIONS.md). Start a new chat. Does it retrieve the corrected decision?

## Adapt the whole workflow

Give your assistant [the roadmap](https://recallboard.org/agents/). Agree on what it may read and update, where to keep a record and how to undo changes. Start with [one project](TEMPLATE.md). Add task handoffs, repeatable procedures and local search when you encounter a reason to use them.

Only the board script runs here. It reads local project headers and prints a short list. Chat lookup, automated updates, search indexing and startup behavior depend on the assistant and your setup. This example grants no access to private chats. An AI service can receive whatever material you share with it.

## Improve it

[Send a field report](https://recallboard.org/#community) or read [how to contribute](CONTRIBUTING.md). We particularly want examples of missed cues, stale decisions and cases where a smaller system worked better.

[Permission to use and adapt the kit](LICENSE.txt)

[Roadmap and open experiments](ROADMAP.md)
