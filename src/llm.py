from groq import Groq
import os
from dotenv import load_dotenv

# ==========================
# LOAD ENVIRONMENT VARIABLES
# ==========================

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

ENV_PATH = os.path.join(
    PROJECT_ROOT,
    ".env"
)

load_dotenv(
    dotenv_path=ENV_PATH,
    override=True
)

# ==========================
# GROQ CLIENT
# ==========================

def get_client():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("API KEY NOT FOUND")

    return Groq(api_key=api_key)


# ==========================
# DETECT USER INTENT
# ==========================

def get_answer_mode(question):

    q = question.lower().strip()


    # One line
    if any(x in q for x in [
        "one line",
        "1 line",
        "single line",
        "one sentence"
    ]):
        return "one_line"


    # Two lines
    elif any(x in q for x in [
        "two line",
        "2 line",
        "two sentence",
        "2 sentence"
    ]):
        return "two_line"


    # Bullet Points
    elif any(x in q for x in [
        "bullet",
        "bullet point",
        "bullet points",
        "list",
        "points"
    ]):
        return "bullet"


    # Summary
    elif any(x in q for x in [
        "summarize",
        "summary",
        "summarise",
        "brief",
        "short answer",
        "concise",
        "in short"
    ]):
        return "summary"


    # Default
    # Explain / Tell me about / Describe will come here
    # and return complete answer
    else:
        return "full"


# ==========================
# GENERATE ANSWER
# ==========================

def generate_answer(context, question):

    client = get_client()

    mode = get_answer_mode(question)

    if mode == "full":

        instruction = """
Return the complete answer from the context.

Important:
- "Explain", "Tell me about", "Describe", or similar words do NOT mean to explain in your own words.
- They only indicate the user wants information about that topic.

Rules:
- Copy the answer from the context.
- Preserve the original wording as much as possible.
- Preserve all important details.
- Do not summarize.
- Do not shorten.
- Do not create bullet points.
- Do not add your own explanation.
- Do not add an introduction.
"""

    elif mode == "summary":

        instruction = """
Summarize the answer using ONLY the provided context.

Rules:
- Keep it within 3-5 sentences.
- Preserve the important information.
- Do not add outside knowledge.
"""

    elif mode == "one_line":

        instruction = """
Answer in EXACTLY one sentence using only the provided context.
"""

    elif mode == "two_line":

        instruction = """
Answer in EXACTLY two sentences using only the provided context.
"""

    elif mode == "bullet":

        instruction = """
Answer using bullet points only.
Use only the provided context.
"""

    else:

        instruction = """
Return the complete answer from the context.
"""

    prompt = f"""
You are an exact document question answering assistant.

Your task is to extract answers from the provided context.

Rules:

1. Use ONLY the provided context.
2. Never use outside knowledge.
3. Similar questions, rephrased questions, and different wording should map to the same answer.
4. "Explain", "Tell me about", "Describe", "What is", "Give details about" are normal questions.
5. These words do NOT request a summary or explanation.
6. Only change the answer format when the user explicitly requests:
   - summary
   - short answer
   - one line
   - two lines
   - bullet points

If the answer exists:
Return the complete answer.

If the answer does not exist:
Reply:
"I do not know."

FORMAT INSTRUCTION:

{instruction}


Context:
{context}


User Question:
{question}


Answer:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_tokens=4096
    )

    return (
        response
        .choices[0]
        .message
        .content
        .strip()
    )