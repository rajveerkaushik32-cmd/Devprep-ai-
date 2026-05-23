import os
from groq import Groq
import fitz

def extract_text_from_pdf(uploaded_file):
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def generate_mcq(text, num_questions=5):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""Generate exactly {num_questions} MCQ questions from this text.
Format:
Q: [question]
A) [option]
B) [option]
C) [option]
D) [option]
Answer: [A/B/C/D]

Text: {text[:3000]}"""
        }],
        max_tokens=2048
    )

    raw = response.choices[0].message.content
    questions = []
    for block in raw.strip().split("\n\n"):
        if "Q:" in block:
            lines = block.split("\n")
            questions.append({
                "question": lines[0].replace("Q:", "").strip(),
                "context": block
            })
    return questions