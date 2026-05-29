# AI Policy

## Boundaries

- The app must not generate buy, sell, or hold recommendations.
- The app must not provide personalized financial advice.
- The LLM assists with drafting thesis candidates, risk checklists, exit conditions, and review checkpoints.
- The user owns the final decision and must review all generated content.

## Required Disclaimer

Generated drafts include:

> This is not investment advice. It is a structured draft for user review.

## Prompting Rules

- Ask for balanced thesis candidates and risks.
- Avoid imperative investment actions.
- Avoid ranking the stock as attractive or unattractive.
- Prefer neutral language such as "possible reason to investigate" and "condition to review."

## Auditability

LLM inputs and outputs are stored separately in `llm_outputs` so future versions can audit prompts, model names, and generated content.

## Provider Fallback

The API can use OpenAI/GPT, Gemini, Claude, or another OpenAI-compatible provider. If no provider key is configured, or if `LLM_FALLBACK_TO_DEFAULTS=true` and a provider call fails, the app returns separately managed default tracking copy instead of model-generated text.
