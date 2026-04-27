from utils.llm import call_llm


def generate_flashcards(topic_text: str, subject: str, difficulty: str) -> str:
    """
    Generate Q&A flashcard pairs for last-minute revision.
    Returns markdown-formatted flashcards.
    """

    prompt = f"""You are an expert academic tutor for the subject: {subject}.
Create 15 flashcard-style question and answer pairs for the following topic:

TOPIC:
{topic_text}

DIFFICULTY: {difficulty}

Format each flashcard exactly like this:

---
🃏 **Card 1**
**Q:** [Short question here]
**A:** [Concise but complete answer here]

Repeat for all 15 cards. Keep questions short and answers under 3 lines.
Output only the flashcards. No extra text.
"""

    return call_llm(prompt, max_tokens=1200)
