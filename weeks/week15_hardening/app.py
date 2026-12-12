
"""Week 15: AI Study Guide Generator — App Hardening Challenge.

This starter works for normal inputs but intentionally handles
some failures poorly. Investigate its behavior, then improve it.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st
from common import get_client, get_model


st.title("📚 AI Study Guide Generator")
st.caption("Week 15: Investigate, fix, retest")

st.info(
    "Use fictional or non-sensitive notes. "
    "Do not upload private files."
)

topic = st.text_input("What topic are you studying?")

notes = st.text_area(
    "Paste study notes (optional)",
    height=140
)

uploaded = st.file_uploader("Or upload study notes")

num_questions = st.number_input(
    "Practice questions",
    min_value=1,
    max_value=10,
    value=5
)


# ============================================
# SAFE FAILURE SIMULATIONS
# ============================================

with st.expander("🧪 Safe failure simulations"):

    simulate_missing_key = st.checkbox(
        "Simulate missing API key"
    )

    simulate_timeout = st.checkbox(
        "Simulate network timeout"
    )


# ============================================
# GENERATE THE STUDY GUIDE
# ============================================

def generate_study_guide(topic, notes, count):

    if simulate_missing_key:
        raise RuntimeError("Simulated missing API key")

    if simulate_timeout:
        raise TimeoutError("Simulated network timeout")

    client = get_client()

    prompt = f"""
Create a simple study guide for a high school student.

Topic: {topic}

Notes: {notes}

Include:
1. A short explanation
2. Five key concepts
3. {count} practice questions
4. Answers to the practice questions

Do not invent facts supposedly taken from the notes.
"""

    response = client.models.generate_content(
        model=get_model(),
        contents=prompt
    )

    return response.text


# ============================================
# GENERATE BUTTON
# ============================================

if st.button("Generate Study Guide"):

    # CHECKPOINT A — EMPTY INPUT
    #
    # Test: Click Generate without a topic or notes.
    #
    # FIX: Add a condition that checks whether
    # BOTH inputs are empty before calling Gemini.
    #
    # HINT: .strip(), if, st.warning(), st.stop()


    # CHECKPOINT B — FILE UPLOAD
    #
    # Test: Upload a PNG instead of a TXT file.
    #
    # FIX: Check the filename extension
    # BEFORE trying to decode the file.
    #
    # HINT: uploaded.name.lower().endswith(".txt")

    if uploaded is not None:
        notes = uploaded.getvalue().decode("utf-8")


    # CHECKPOINT C — NETWORK FAILURE
    #
    # Test: Simulate a network timeout.
    #
    # FIX: Catch TimeoutError and show
    # a friendly message instead of crashing.
    #
    # HINT: try, except TimeoutError, st.error()

    study_guide = generate_study_guide(
        topic,
        notes,
        num_questions
    )

    st.subheader("Your Study Guide")
    st.write(study_guide)


    # OPTIONAL CHALLENGES:
    #
    # 1. Add a loading spinner.
    # 2. Reject text longer than 12,000 characters.
    # 3. Avoid repeating an identical Gemini request.
