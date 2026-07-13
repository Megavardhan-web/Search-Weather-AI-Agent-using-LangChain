import streamlit as st
from agent import ask_agent   # Change this if your function is in another file

st.set_page_config(
    page_title="Agentic AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# ---------- CSS ----------
st.markdown("""
<style>

.stApp{
    background: linear-gradient(to bottom,#0f172a,#111827);
}

.main > div{
    padding-top:2rem;
}

h1{
    text-align:center;
    color:white;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    margin-bottom:30px;
}

.response-box{
    background:#1e293b;
    padding:20px;
    border-radius:15px;
    border-left:6px solid #38bdf8;
    color:white;
}

div[data-testid="stTextInput"] input{
    border-radius:12px;
}

.stButton>button{
    width:100%;
    border-radius:12px;
    background:#2563eb;
    color:white;
    font-size:18px;
    height:3em;
}

.stButton>button:hover{
    background:#1d4ed8;
}

</style>
""", unsafe_allow_html=True)

# ---------- Header ----------

st.markdown("<h1>🤖 Agentic AI Assistant</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='subtitle'>Search + Weather AI Agent using LangChain</p>",
    unsafe_allow_html=True,
)

# ---------- Example prompts ----------

st.markdown("#### 💡 Try these")

c1, c2 = st.columns(2)

with c1:
    st.info("🌦 Weather in Hyderabad")
    st.info("🏆 Latest Wimbledon News")

with c2:
    st.info("🌍 Capital of Argentina")
    st.info("🤖 Explain LangChain")

st.write("")

# ---------- Input ----------

query = st.text_input(
    "Enter your query",
    placeholder="Find the capital of France and weather in Vizianagaram..."
)

if st.button("🚀 Run Agent"):

    if query:

        with st.spinner("🤖 Agent is thinking..."):

            answer = ask_agent(query)

        st.success("Response Generated")

        st.markdown("## 📌 Final Response")

        st.markdown(
            f"""
            <div class="response-box">
            {answer}
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------- Sidebar ----------

with st.sidebar:

    st.header("⚙️ Agent")

    st.success("🟢 Groq Connected")
    st.success("🟢 Tavily Search")
    st.success("🟢 Weather API")

    st.divider()

    st.markdown("### About")

    st.write("""
This AI Agent can

- 🔍 Search the web
- 🌦 Get weather
- 🤖 Answer questions
""")