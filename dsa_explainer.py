import os
from groq import Groq

def explain_dsa_problem(problem_text, difficulty="Medium", language="English"):
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    if language == "Hinglish":
        lang_instruction = "Explain in Hinglish (Hindi + English mix)."
    else:
        lang_instruction = "Explain in English."

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""{lang_instruction}
Problem: {problem_text}
Difficulty: {difficulty}

## 🧠 Problem Understanding
## ⚙️ Algorithm/Approach
## ⏱️ Time Complexity
## 💾 Space Complexity
## 💻 Code Solution
## 📌 Key Points to Remember"""
        }],
        max_tokens=1500
    )
    return response.choices[0].message.content