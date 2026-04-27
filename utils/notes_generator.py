from utils.llm import call_llm


def generate_notes(topic_text: str, subject: str, difficulty: str) -> str:
    """
    Generate structured study notes for the given topic.
    Returns markdown-formatted text with headings and bullet points.
    """

    difficulty_instruction = {
        "Beginner":     "Use simple language, avoid jargon, include basic definitions.",
        "Intermediate": "Use standard academic language. Assume the student knows the basics.",
        "Advanced":     "Use precise technical language. Include deep insights and edge cases.",
    }.get(difficulty, "")

    prompt = f"""You are an expert academic tutor for the subject: {subject}.
Generate detailed, well-structured study notes for the following topic or syllabus:

TOPIC:
{topic_text}

DIFFICULTY: {difficulty}
INSTRUCTION: {difficulty_instruction}

Format the output as follows:
- Use markdown headings (##, ###) for each major topic and subtopic
- Use bullet points for key points under each heading
- Add a short 2-3 line introduction at the top
- End with a "Key Takeaways" section with 4-5 bullet points

Output only the notes. Do not add any extra commentary.
"""

    return call_llm(prompt, max_tokens=1200)
