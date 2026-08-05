import streamlit as st
import sys
import os
import numpy as np
import chromadb

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)
from sentence_transformers import SentenceTransformer
from src.llm import generate_answer
from sklearn.metrics.pairwise import cosine_similarity
from src.chat_storage import save_chat, load_chat, clear_chat, save_previous_chat

# ==========================
# PAGE CONFIG
# ==========================
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# ==========================
# THEME SETTINGS
# ==========================

if "theme" not in st.session_state:
    st.session_state.theme = "System"

with st.sidebar:

    st.markdown("---")
    st.subheader("🎨 Theme")

    st.session_state.theme = st.selectbox(
        "Select Theme",
        ["System", "Light", "Dark"]
    )

theme = st.session_state.theme

if theme == "Dark":

    bg_color = "#212121"
    card_color = "#2f2f2f"
    text_color = "#ffffff"
    subtext_color = "#b4b4b4"
    sidebar_color = "#171717"
    border_color = "#3f3f3f"

elif theme == "Light":

    bg_color = "#ffffff"
    card_color = "#ffffff"
    text_color = "#000000"
    subtext_color = "#6b7280"
    sidebar_color = "#1f2937"
    border_color = "#fed7aa"

else:
    bg_color = "var(--background-color)"
    card_color = "var(--secondary-background-color)"
    text_color = "var(--text-color)"
    subtext_color = "var(--text-color)"
    sidebar_color = "#1f2937"
    border_color = "#555555"

# ==========================
# CUSTOM CSS
# ==========================
st.markdown(f"""
<style>

/* APP */

.stApp {{
    background:{bg_color};
}}

.block-container {{
    max-width:85% !important;
    padding-top:2rem;
}}

/* SIDEBAR */

[data-testid="stSidebar"] {{
    background:{sidebar_color};
}}

[data-testid="stSidebar"] * {{
    color:white !important;
}}

/* TITLES */

.main-title {{
    text-align:center;
    font-size:42px;
    font-weight:700;
    color:#f97316;
}}

.sub-title {{
    text-align:center;
    color:{subtext_color};
    margin-bottom:30px;
}}

/* CHAT MESSAGE */

[data-testid="stChatMessage"] {{
    background:{card_color};
    border-radius:20px;
    padding:15px;
    margin-bottom:15px;
    border:1px solid {border_color};
    color:{text_color};
}}

/* CHAT INPUT */

[data-testid="stChatInput"] {{
    max-width:900px;
    margin:auto;
}}

[data-testid="stChatInput"] > div {{
    background:transparent !important;
    border:none !important;
}}

.stChatInput textarea {{
    background:{card_color} !important;
    color:{text_color} !important;
    border:2px solid #f97316 !important;
    border-radius:35px !important;
    padding:14px 65px 14px 20px !important;
    font-size:16px !important;
}}

[data-testid="stChatInput"] button {{
    position:absolute !important;
    right:12px !important;
    top:50% !important;
    transform:translateY(-50%) !important;
    width:40px !important;
    height:40px !important;
    border-radius:50% !important;
    border:none !important;
    background:#f97316 !important;
    color:white !important;
}}

/* BUTTONS */

.stButton button {{
    background:#f97316;
    color:white;
    border:none;
    border-radius:12px;
}}

.stButton button:hover {{
    background:#ea580c;
}}

/* ALERT */

[data-testid="stAlert"] {{
    border-radius:12px !important;
}}

/* SCROLLBAR */

::-webkit-scrollbar {{
    width:8px;
}}

::-webkit-scrollbar-thumb {{
    background:#f97316;
    border-radius:20px;
}}

</style>
""", unsafe_allow_html=True)

# ==========================
# CHROMADB
# ==========================
@st.cache_resource
def load_llm_db():

    client = chromadb.PersistentClient(
        path="vectordb"
    )

    return client.get_collection(
        "insurance_pdf"
    )


@st.cache_resource
def load_qa_db():

    client = chromadb.PersistentClient(
        path="vectordbqa"
    )

    return client.get_collection(
        "insurance_qa"
    )


llm_collection = load_llm_db()
qa_collection = load_qa_db()

# ==========================
# MODEL
# ==========================
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

# ==========================
# SESSION STATES
# ==========================
if "llm_history" not in st.session_state:

    saved_chat = load_chat()

    st.session_state.llm_history = saved_chat["llm_history"]

    st.session_state.qa_history = saved_chat["qa_history"]

    st.session_state.sidebar_history = saved_chat["sidebar_history"]

# ==========================
# RESPONSE CACHE
# ==========================

if "response_cache" not in st.session_state:
    st.session_state.response_cache = {}

# ==========================
# SIDEBAR
# ==========================

with st.sidebar:

    st.title("🤖 AI Assistant")

    if st.button("➕ New Chat"):

        save_previous_chat(
            st.session_state.llm_history,
            st.session_state.qa_history,
            st.session_state.sidebar_history
        )

        clear_chat()

        st.session_state.llm_history = []

        st.session_state.qa_history = []

        st.session_state.sidebar_history = []

        st.session_state.response_cache = {}

        st.rerun()


    if st.button("🗑 Clear Chat"):

        clear_chat()

        st.session_state.llm_history = []

        st.session_state.qa_history = []

        st.session_state.sidebar_history = []

        st.session_state.response_cache = {}

        st.rerun()

    st.markdown("---")

    st.subheader("📚 Chat History")

    if st.session_state.sidebar_history:

        for i, item in enumerate(
            reversed(st.session_state.sidebar_history)
        ):

            st.markdown(
                f" {item['question'][:100]}"
            )

    else:
        st.info("No chats yet.")

# ==========================
# HEADER
# ==========================
st.markdown("""
<div class="main-title">
AI Assistant
</div>

<div class="sub-title">
Ask questions from your Insurance PDF knowledge base
</div>
""", unsafe_allow_html=True)

# ==========================
# TABS
# ==========================
tab1, tab2 = st.tabs(
    [
        "🔍 Search Through LLM",
        "📚 Search Through QA Set"
    ]
)

# ==========================
# TAB 1 - LLM SEARCH
# ==========================
with tab1:

    for msg in st.session_state.llm_history:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_question = st.chat_input(
        "Ask from PDF..."
    )

    if user_question:

        st.session_state.llm_history.append(
            {
                "role": "user",
                "content": user_question
            }
        )

        save_chat(
            st.session_state.llm_history,
            st.session_state.qa_history,
            st.session_state.sidebar_history
        )

        st.session_state.sidebar_history.append(
            {
                "type": "LLM",
                "question": user_question
            }
        )

        query_embedding = model.encode(
            user_question
        ).tolist()

        results = llm_collection.query(
            query_embeddings=[query_embedding],
            n_results=1
        )

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        sorted_data = sorted(
            zip(documents, metadatas, distances),
            key=lambda x: x[2]
        )

        best_meta = sorted_data[0][1]
        best_distance = sorted_data[0][2]

        page = best_meta.get(
            "page",
            "Unknown"
        )

        if best_distance > 1.6:

            answer = (
                "I do not know. "
                "This information is not available in the PDF."
            )

        else:

            context = "\n\n".join(
                [
                    doc
                    for doc, meta, dist
                    in sorted_data[:5]
                ]
            )

            cache_key = user_question.strip().lower()

            if cache_key in st.session_state.response_cache:

                print("Cache Hit")

                answer = st.session_state.response_cache[cache_key]

            else:

                print("Cache Miss")

                answer = generate_answer(
                    context,
                    user_question
                )

                st.session_state.response_cache[cache_key] = answer

        if "I do not know" not in answer:
            answer += f"\n\n📄 Page Number: {page}"

        st.session_state.llm_history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        save_chat(
            st.session_state.llm_history,
            st.session_state.qa_history,
            st.session_state.sidebar_history
        )

        st.rerun()

# ==========================
# TAB 2 - QA SEARCH
# ==========================
with tab2:

    for msg in st.session_state.qa_history:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])


    qa_question = st.chat_input(
        "Ask from QA Set..."
    )


    if qa_question:

        st.session_state.qa_history.append(
            {
                "role": "user",
                "content": qa_question
            }
        )


        st.session_state.sidebar_history.append(
            {
                "type": "QA",
                "question": qa_question
            }
        )


        query_embedding = model.encode(
            qa_question
        ).tolist()


        results = qa_collection.query(
            query_embeddings=[query_embedding],
            n_results=1
        )


        distance = results["distances"][0][0]


        if distance > 0.8:

            final_answer = """
**Answer:**

I do not know. This information is not available in the QA dataset.
"""


        else:

            answer = results["metadatas"][0][0]["answer"]

            page = results["metadatas"][0][0]["page"]


            final_answer = f"""
**Answer:**

{answer}

📄 Page Number: {page}
"""


        st.session_state.qa_history.append(
            {
                "role": "assistant",
                "content": final_answer
            }
        )


        save_chat(
            st.session_state.llm_history,
            st.session_state.qa_history,
            st.session_state.sidebar_history
        )


        st.rerun()