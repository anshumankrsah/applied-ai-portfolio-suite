# Multi-stage chatbot scoring — public demo

An original, AI-assisted **portfolio reference** demonstrating the multi-stage scoring and state-management concept listed on my CV. This is not the original PixwingAI assignment, and it contains no employer-provided source, assignment text, rules, customer information, or proprietary assets. It is a fictional learning quiz, not an automated hiring decision system.

[Download complete reference source](chatbot-scoring-demo.zip).

## Features

- Deterministic three-stage learning quiz.
- Explicit per-conversation state, input validation and reset/help commands.
- Transparent point-by-point score and stage summary; invalid inputs do not advance the workflow.
- Terminal demo with no external dependencies; optional Microsoft Bot Framework SDK adapter for a local Bot Emulator conversation.

## Run the local demo

```sh
python chatbot.py
python -m unittest discover -v
```

Type `start`, then answer A, B or C; type `score` or `reset` at any time. Sample sequence: B, A, C.

## Optional local Bot Framework adapter

The Microsoft Bot Framework SDK is a legacy SDK. This optional adapter illustrates its activity and turn patterns for an educational local emulator scenario, not a recommended new production architecture.

```sh
python -m pip install -r requirements-bot.txt
python bot_app.py
```

Use the Bot Framework Emulator with `http://127.0.0.1:3978/api/messages` and blank app credentials for local testing only. The server binds to localhost. It has in-memory state that resets on restart, no cloud deployment, and no persistent personal records. The terminal workflow and scoring tests were executed; the optional SDK runtime was not available in the authoring environment and is not claimed as live-tested.

## What to discuss

Stage transitions, invalid input, isolation between conversations, reproducible scoring and what would change for persistent storage, authentication and asynchronous bot delivery.

