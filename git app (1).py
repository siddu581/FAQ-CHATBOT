import re
import streamlit as st

st.set_page_config(
    page_title="Student FAQ Chatbot",
    page_icon="🎓",
    layout="centered",
)

# IMPORTANT:
# These are demonstration answers, not verified college policies.
# Replace every sample answer with information confirmed by your institution.
FAQ = {
    "greeting": {
        "keywords": ["hello", "hi", "hey", "namaste"],
        "answer": "Hello! 👋 I’m the Student FAQ Assistant. You can ask me about college timings, attendance, examinations, the library, fees, or the examination section.",
    },
    "college_timings": {
        "keywords": ["college", "timing", "timings", "classes", "class", "working hours"],
        "answer": "Sample information: College timings are 9:00 AM to 4:30 PM, Monday to Saturday. Please confirm the official timings with your college.",
    },
    "attendance": {
        "keywords": ["attendance", "attend", "present", "percentage", "requirement"],
        "answer": "Sample information: A minimum of 75% attendance may be required. Please check your institution’s current academic regulations.",
    },
    "exams": {
        "keywords": ["exam", "exams", "examination", "examinations", "test", "tests", "semester", "schedule"],
        "answer": "Internal and semester-end examination dates are announced by the college. Please refer to the latest official academic calendar or examination notice.",
    },
    "exam_section": {
        "keywords": ["exam section", "examination section", "office", "located", "location", "where"],
        "answer": "Please contact your college office for the verified location and working hours of the examination section.",
    },
    "library": {
        "keywords": ["library", "books", "book", "borrow", "librarian", "reading room"],
        "answer": "Sample information: The library is open from 8:30 AM to 5:30 PM, Monday to Saturday. Please verify the current library schedule.",
    },
    "fees": {
        "keywords": ["fee", "fees", "pay", "payment", "tuition", "accounts"],
        "answer": "For fee amounts, due dates, and payment methods, please check the official college portal or contact the accounts office.",
    },
}

DEFAULT_RESPONSE = (
    "I couldn’t find a matching FAQ for that question. Try asking about "
    "college timings, attendance, examinations, the library, fees, or the "
    "examination section. You can also contact the college office."
)

EXIT_WORDS = {"exit", "quit", "bye"}


def clean_text(text: str) -> str:
    """Lowercase text, remove punctuation, and normalize whitespace."""
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", text.lower())).strip()


def find_answer(user_input: str) -> str:
    """Choose the FAQ topic with the highest whole-word keyword match."""
    cleaned = clean_text(user_input)
    if not cleaned:
        return "Please type a question so I can help."

    words = set(cleaned.split())
    best_answer = None
    best_score = 0

    # Prefer multi-word phrases when present, then score individual words.
    for topic in FAQ.values():
        score = 0
        for keyword in topic["keywords"]:
            normalized = clean_text(keyword)
            if " " in normalized:
                if normalized in cleaned:
                    score += 2
            elif normalized in words:
                score += 1

        if score > best_score:
            best_score = score
            best_answer = topic["answer"]

    return best_answer if best_answer else DEFAULT_RESPONSE


def main():
    st.title("🎓 Student FAQ Chatbot")
    st.caption("A simple rule-based educational chatbot built with Python and basic NLP.")

    with st.expander("About this project"):
        st.write(
            "This chatbot cleans the question, identifies predefined keywords, "
            "and returns the answer associated with the best-matching FAQ topic. "
            "It is a rule-based demonstration; it does not use a trained ML model "
            "or an external LLM API."
        )

    st.info(
        "Demo notice: Some answers are illustrative. Replace them with verified "
        "college information before publishing for real students."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Welcome! Ask me about college timings, attendance, examinations, library facilities, or fees.",
            }
        ]

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Type your question here...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})

        cleaned = clean_text(prompt)
        if cleaned in EXIT_WORDS:
            response = "Goodbye! Have a great day. 👋"
        else:
            response = find_answer(prompt)

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )
        st.rerun()

    if st.button("Clear conversation"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Conversation cleared. What would you like to know?",
            }
        ]
        st.rerun()

    st.divider()
    st.caption("Academic demonstration project • Python • Keyword matching • Basic text processing")


if __name__ == "__main__":
    main()
