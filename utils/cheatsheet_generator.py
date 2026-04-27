from utils.llm import call_llm


def generate_cheatsheet(topic_text: str, subject: str, difficulty: str) -> str:
    """
    Generate a compact cheat sheet with key terms, definitions, and important formulas.
    Returns markdown-formatted cheat sheet.
    """

    prompt = f"""You are an expert academic tutor for the subject: {subject}.
Create a concise, exam-ready cheat sheet for the following topic:

TOPIC:
{topic_text}

DIFFICULTY: {difficulty}

The cheat sheet must include:
1. **Key Terms & Definitions** — a table or list of the most important terms and their one-line definitions
2. **Important Formulas / Rules** — list any formulas, laws, or key rules (if applicable)
3. **Quick Comparison Table** — compare 2-4 related concepts side by side if relevant
4. **Common Exam Tricks / Tips** — 3-5 bullet points on what students often get wrong or forget

Format everything in clean markdown. Keep it compact — it should fit on 1 page.
Output only the cheat sheet. No extra text.
"""

    return call_llm(prompt, max_tokens=900)
