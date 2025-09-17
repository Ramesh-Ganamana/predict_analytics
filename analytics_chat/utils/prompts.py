# prompts.py

def build_prompt(question, detailed=False):
    """
    Build the AI prompt.
    - concise (default) → numbers + percentage only
    - detailed → explanation + reasoning
    """
    if detailed:
        return f"""
You are a data analyst assistant.

User Question:
{question}

Guidelines:
1. Provide insights in plain English.
2. Include **both absolute numbers and percentages** when relevant.
3. Summarize results clearly.
4. Avoid raw code blocks.
"""
    else:
        return f"""
You are a concise prediction assistant.

User Question:
{question}

Guidelines:
1. Provide the **final answer or prediction** in 1–2 sentences.
2. Always include **both the numeric value and the percentage change** when applicable.
   Example: "There will be 120 Data Engineer roles next quarter, a 15% increase."
3. Do not explain steps unless explicitly asked.
4. No code snippets or technical breakdowns.
5. Keep it clean, concise, and to the point.
"""
