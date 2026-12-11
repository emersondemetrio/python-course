# 11 · AI

Every workshop could use an apprentice who has read every book ever written but has never touched the clay. That is what an AI model is: it knows a lot about words, and nothing about your work unless you show it.

In this module your programs learn to ask such a model for help. You will understand what a large language model (LLM) really is, call one from Python, and write prompts that give useful, predictable answers. By the end you will know exactly what the model receives, what it sends back, what it costs, and when a simple `if` is a better choice than AI.

## What you will learn

- What an LLM is, what it is good and bad at, and what tokens, cost and privacy mean in practice.
- How to keep an API key secret and call a model from Python.
- How to write clear prompts, ask for JSON and read it safely.
- How to decide between simple rules and AI, and how to combine both.

## Lessons, in order

| # | Lesson | Time |
|---|---|---|
| 1 | [What is an LLM](01-what-is-an-llm.md): how these models work, tokens, cost and privacy | about 45 minutes |
| 2 | [Calling an LLM](02-calling-an-llm.md): API keys, environment variables and your first call | about 60 minutes |
| 3 | [Prompts](03-prompts.md): clear prompts, JSON answers, and rules versus AI | about 75 minutes |

The whole module takes about 3 hours.

## Before you start

- You can call an API with `requests` and read JSON ([module 10](../10-web/02-calling-apis.md)).
- You can add libraries to a project with `uv add` and run code with `uv run` ([module 7](../07-organizing-code/03-uv-and-ruff.md)).
- You know `try` and `except` ([module 7](../07-organizing-code/02-exceptions.md)) and functions that `return` values ([module 3](../03-functions/01-functions.md)).
- For lessons 2 and 3 you need an API key from an AI provider. Creating one is explained step by step in lesson 2. Calls cost a small amount of money per use, so read the cost section of lesson 1 first. You can do lesson 1, and every exercise that does not call the model, without a key.

## You are ready for the final project when you can...

- [ ] Explain in your own words what an LLM does and why it can be confidently wrong.
- [ ] Explain what a token is and why a longer prompt costs more.
- [ ] Keep an API key out of your code using an environment variable or a `.env` file.
- [ ] Call an LLM from Python and print its answer.
- [ ] Build a prompt from your own data with a function.
- [ ] Ask the model for JSON and read it safely with `json.loads`.
- [ ] Decide, for a given feature, whether simple rules or an LLM is the better tool.

<!-- nav:start -->

---

[← Previous: Building an API](../10-web/03-building-an-api.md) · [Index](../README.md) · [Next: What is an LLM →](01-what-is-an-llm.md)

<!-- nav:end -->
