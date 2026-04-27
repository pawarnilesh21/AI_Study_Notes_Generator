from utils.llm import call_llm


def generate_mcqs(topic_text: str, subject: str, difficulty: str) -> str:
    """
    Generate multiple choice questions (MCQs) for the given topic.
    Returns markdown-formatted questions with 4 options and the correct answer.
    """

    difficulty_instruction = {
        "Beginner":     "Ask straightforward recall-based questions.",
        "Intermediate": "Include application and understanding-based questions.",
        "Advanced":     "Include analysis, evaluation, and tricky conceptual questions.",
    }.get(difficulty, "")

    prompt = f"""You are an expert exam question setter for the subject: {subject}.
Generate exactly 10 multiple choice questions (MCQs) based on the following topic:

TOPIC:
{topic_text}

DIFFICULTY: {difficulty}
INSTRUCTION: {difficulty_instruction}

Format each question exactly like this:

**Q1. [Question text here]**
- A) Option A
- B) Option B
- C) Option C
- D) Option D
✅ Correct Answer: [letter]) [Option text]

Repeat this format for all 10 questions. Output only the questions. No extra text.
"""

    return call_llm(prompt, max_tokens=1400)
