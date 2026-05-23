import streamlit as st
import os
import json
from datetime import datetime
from dsa_explainer import explain_dsa_problem
from quiz_generator import extract_text_from_pdf, generate_mcq

st.set_page_config(
    page_title="DevPrep AI",
    page_icon="🤖",
    layout="wide"
)

# Session state initialize karo
if "explanation" not in st.session_state:
    st.session_state.explanation = ""
if "problem_saved" not in st.session_state:
    st.session_state.problem_saved = ""
if "difficulty_saved" not in st.session_state:
    st.session_state.difficulty_saved = "Easy"

st.title("🤖 DevPrep AI")
st.caption("Your DSA + Study Companion")

tab1, tab2 = st.tabs([
    "💡 DSA Problem Explainer",
    "🧠 Quiz Generator"
])

# ─── TAB 1 ───
with tab1:
    st.header("DSA Problem Explainer")
    st.write("LeetCode problem paste karo → AI explain karega")

    problem = st.text_area(
        "Problem statement yahan paste karo:",
        height=200,
        placeholder="E.g. Given an array of integers..."
    )

    col1, col2 = st.columns(2)
    with col1:
        difficulty = st.selectbox("Difficulty:", ["Easy", "Medium", "Hard"])
    with col2:
        language = st.selectbox("Explanation Language:", ["English", "Hinglish"])

    if st.button("Explain karo 🚀", key="dsa"):
        if problem:
            with st.spinner("AI soch raha hai..."):
                st.session_state.explanation = explain_dsa_problem(problem, difficulty, language)
                st.session_state.problem_saved = problem
                st.session_state.difficulty_saved = difficulty
        else:
            st.warning("Problem paste karo pehle!")

    # Explanation dikhao — session state se
    if st.session_state.explanation:
        st.success("Explanation ready!")
        st.markdown(st.session_state.explanation)

        st.divider()
        st.subheader("✍️ My Own Solution & Thoughts")

        my_solution = st.text_area(
            "Apna solution yahan likho (code ya approach):",
            height=150,
            key="my_solution"
        )
        my_thoughts = st.text_area(
            "Apne thoughts / notes yahan likho:",
            height=100,
            key="my_thoughts"
        )

        if st.button("💾 Save karo", key="save"):
            if my_solution or my_thoughts:
                save_data = {
                    "problem": st.session_state.problem_saved,
                    "difficulty": st.session_state.difficulty_saved,
                    "ai_explanation": st.session_state.explanation,
                    "my_solution": my_solution,
                    "my_thoughts": my_thoughts,
                    "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
                save_file = "my_solutions.json"
                if os.path.exists(save_file):
                    with open(save_file, "r") as f:
                        all_data = json.load(f)
                else:
                    all_data = []
                all_data.append(save_data)
                with open(save_file, "w") as f:
                    json.dump(all_data, f, indent=2)
                st.success("✅ Saved! Check `my_solutions.json` in project folder.")
            else:
                st.warning("Kuch toh likho pehle!")

    st.divider()
    if st.button("📂 Saved Solutions Dekho", key="view"):
        if os.path.exists("my_solutions.json"):
            with open("my_solutions.json", "r") as f:
                all_data = json.load(f)
            st.success(f"{len(all_data)} solutions saved hain!")
            for i, item in enumerate(reversed(all_data), 1):
                with st.expander(f"#{i} — {item['difficulty']} | {item['saved_at']}"):
                    st.write("**Problem:**", item['problem'][:100] + "...")
                    st.write("**My Solution:**", item['my_solution'])
                    st.write("**My Thoughts:**", item['my_thoughts'])
        else:
            st.info("Abhi koi solution saved nahi hai!")

# ─── TAB 2 ───
with tab2:
    st.header("MCQ Quiz Generator")
    st.write("PDF upload karo → Auto MCQ quiz banega")

    uploaded_file = st.file_uploader(
        "PDF upload karo:",
        type="pdf"
    )

    num_q = st.slider(
        "Kitne questions chahiye?",
        3, 10, 5
    )

    if st.button("Quiz Generate karo 📝", key="quiz"):
        if uploaded_file:
            with st.spinner("PDF padh raha hai..."):
                text = extract_text_from_pdf(uploaded_file)
            with st.spinner("Questions bana raha hai..."):
                questions = generate_mcq(text, num_q)
            st.success(f"{len(questions)} questions ready!")
            for i, q in enumerate(questions, 1):
                with st.expander(f"Q{i}: {q['question']}"):
                    st.info(f"{q['context']}")
        else:
            st.warning("Pehle PDF upload karo!")