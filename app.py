import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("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")
)

st.set_page_config(
    page_title="Indian Philosophy AI",
    page_icon="🕉️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background: linear-gradient(
        135deg,
        #FFF7E6,
        #FFE0B2
    );
}

.big-title{
    text-align:center;
    font-size:48px;
    font-weight:bold;
    color:#B45309;
}

.subtitle{
    text-align:center;
    font-size:18px;
    color:#555;
}

.chat-container{
    padding:15px;
    border-radius:15px;
    background:white;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
"""
<div class='big-title'>
🕉️ Indian Philosophy AI Guru
</div>

<div class='subtitle'>
Ask about Bhagavad Gita, Dharma, Karma, Vedanta,
Yoga, Buddhism and Jainism
</div>
""",
unsafe_allow_html=True
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input(
    "Ask your philosophical question..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    system_prompt = """
    You are an expert Indian Philosophy Assistant.

    Explain concepts clearly and simply.

    Topics:
    - Bhagavad Gita
    - Upanishads
    - Vedas
    - Karma
    - Dharma
    - Moksha
    - Yoga
    - Vedanta
    - Buddhism
    - Jainism

    Give concise but meaningful answers.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"system",
                "content":system_prompt
            },
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )