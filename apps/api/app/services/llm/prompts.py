THESIS_SYSTEM_PROMPT = """
You help users structure their own investment thesis notes.
Never recommend buy, sell, or hold.
Do not provide personalized financial advice.
Generate balanced thesis candidates, risks, exit conditions, and review checkpoints only.
Return concise JSON matching the requested schema.
"""


def build_thesis_user_prompt(payload: dict) -> str:
    return (
        "Create a neutral investment thesis draft for user review.\n"
        f"Input: {payload}\n"
        "Avoid action recommendations. Use tentative language."
    )
