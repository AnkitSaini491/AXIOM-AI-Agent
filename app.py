

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(
    page_title="AXIOM AI System",
    page_icon="🤖",
    layout="wide"
)

# SESSION MEMORY
if "history" not in st.session_state:
    st.session_state.history = []

if "messages" not in st.session_state:
    st.session_state.messages = []

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #F8FAFC;
}

h1, h2, h3, h4 {
    color: #38BDF8 !important;
}

p, label, li, span {
    color: #E2E8F0;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg,#172554,#312E81);
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #3B82F6;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}

[data-testid="stMetricValue"] {
    color: #38BDF8 !important;
}

.stButton button {
    background: linear-gradient(90deg,#2563EB,#7C3AED);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

.stButton button:hover {
    border: 1px solid #38BDF8;
    box-shadow: 0 0 12px #2563EB;
}

.stTextInput input,
.stTextArea textarea,
[data-testid="stChatInput"] textarea {
    background-color: #1E293B !important;
    color: white !important;
    border: 1px solid #38BDF8 !important;
}

[data-testid="stFileUploader"] {
    background: #172554;
    border: 1px dashed #38BDF8;
    border-radius: 12px;
    padding: 15px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 10px;
}

.stTabs [data-baseweb="tab"] {
    color: #CBD5E1 !important;
}

.stTabs [aria-selected="true"] {
    color: #38BDF8 !important;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# RESPONSE ENGINE
def generate_response(text):
    q = text.lower()

    if "hello" in q or "hi" in q:
        return "Hello Boss! 👋 AXIOM is online. How can I help you?"

    elif "time" in q:
        return datetime.now().strftime("Current time: %I:%M:%S %p")

    elif "date" in q:
        return datetime.now().strftime("Today's date: %d-%m-%Y")

    elif "python" in q:
        return "🐍 Python is a powerful programming language used in AI, automation and data analytics."

    elif "pandas" in q:
        return "📊 Pandas is used for data analysis and manipulation."

    elif "numpy" in q:
        return "🔢 NumPy is used for numerical calculations and array operations."

    elif "machine learning" in q:
        return "🧠 Machine Learning helps computers learn patterns from data."

    elif "ai" in q:
        return "🤖 Artificial Intelligence enables machines to perform intelligent tasks."

    else:
        return "⚡ I am AXIOM, your Python-based assistant. Ask me about Python, AI, Pandas, NumPy, date or time."


# SIDEBAR
st.sidebar.markdown(
    "<h1 style='color:#38BDF8'>🤖 AXIOM</h1>",
    unsafe_allow_html=True
)

st.sidebar.caption("AUTONOMOUS AI SYSTEM")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "AI Assistant", "Data Analytics", "Memory", "About"]
)

st.sidebar.divider()
st.sidebar.success("SYSTEM ONLINE 🟢")
st.sidebar.metric("Total Tasks", len(st.session_state.history))


# DASHBOARD
if page == "Dashboard":

    st.markdown(
        "<h1 style='font-size:42px;color:#38BDF8'>AXIOM CONTROL CENTER</h1>",
        unsafe_allow_html=True
    )

    st.caption("Your intelligent Python-based digital assistant.")
    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("System Status", "ONLINE")
    c2.metric("Total Tasks", len(st.session_state.history))
    c3.metric("AI Engine", "ACTIVE")
    c4.metric("Data Engine", "READY")

    st.divider()

    st.subheader("⚡ Quick Actions")

    a, b, c = st.columns(3)

    with a:
        if st.button("💬 AI Assistant", use_container_width=True):
            st.session_state.quick = "AI Assistant"
            st.rerun()

    with b:
        if st.button("📊 Data Analytics", use_container_width=True):
            st.session_state.quick = "Data Analytics"
            st.rerun()

    with c:
        if st.button("🧠 Memory", use_container_width=True):
            st.session_state.quick = "Memory"
            st.rerun()

    if "quick" in st.session_state:
        st.info("Open " + st.session_state.quick + " from the sidebar.")

    st.divider()
    st.subheader("📈 System Performance")

    performance = pd.DataFrame({
        "Module": ["Python", "Pandas", "NumPy", "Streamlit"],
        "Performance": [95, 90, 98, 96]
    })

    st.bar_chart(
        performance.set_index("Module"),
        color="#38BDF8"
    )


# AI ASSISTANT
elif page == "AI Assistant":

    st.markdown("<h1 style='color:#38BDF8'>AXIOM AI CHAT</h1>",
                unsafe_allow_html=True)

    st.caption("Interact with your Python assistant.")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    prompt = st.chat_input("Ask AXIOM anything...")

    if prompt:
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        answer = generate_response(prompt)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.session_state.history.append(prompt)
        st.rerun()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# DATA ANALYTICS
elif page == "Data Analytics":

    st.markdown("<h1 style='color:#38BDF8'>DATA ANALYTICS</h1>",
                unsafe_allow_html=True)

    st.caption("Upload CSV and explore your dataset.")

    file = st.file_uploader(
        "📂 Upload CSV File",
        type=["csv"]
    )

    if file:

        df = pd.read_csv(file)

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Rows", df.shape[0])
        c2.metric("Total Columns", df.shape[1])
        c3.metric("Missing Values", int(df.isnull().sum().sum()))

        tab1, tab2, tab3 = st.tabs([
            "📋 Dataset",
            "📊 Statistics",
            "📈 Visualization"
        ])

        with tab1:
            st.dataframe(df, use_container_width=True)

        with tab2:
            st.dataframe(df.describe(), use_container_width=True)

        with tab3:

            numeric = df.select_dtypes(include=np.number)

            if not numeric.empty:

                column = st.selectbox(
                    "Select column",
                    numeric.columns
                )

                st.subheader("Bar Chart")
                st.bar_chart(numeric[column], color="#38BDF8")

                st.subheader("Line Chart")
                st.line_chart(numeric[column], color="#A78BFA")

                if len(numeric.columns) > 1:
                    st.subheader("Correlation Matrix")
                    st.dataframe(
                        numeric.corr(),
                        use_container_width=True
                    )

            else:
                st.warning("No numerical columns found.")

        st.download_button(
            "⬇️ Download CSV",
            df.to_csv(index=False),
            "axiom_data.csv",
            "text/csv"
        )

    else:
        st.info("Upload a CSV file to start analysis.")


# MEMORY
elif page == "Memory":

    st.markdown("<h1 style='color:#38BDF8'>AXIOM MEMORY</h1>",
                unsafe_allow_html=True)

    st.metric("Saved Tasks", len(st.session_state.history))

    if st.session_state.history:

        for i, task in enumerate(reversed(st.session_state.history), 1):
            st.info(f"{i}. {task}")

        if st.button("Clear All Memory"):
            st.session_state.history = []
            st.session_state.messages = []
            st.rerun()

    else:
        st.warning("No tasks saved yet.")


# ABOUT
elif page == "About":

    st.markdown("<h1 style='color:#38BDF8'>ABOUT AXIOM</h1>",
                unsafe_allow_html=True)

    st.markdown("""
    ### 🤖 AXIOM v2.0

    A modern Python-based interactive assistant.

    **Technology Stack**
    - Python
    - Pandas
    - NumPy
    - Streamlit

    **Features**
    - Interactive chat assistant
    - CSV data analytics
    - Statistical analysis
    - Interactive charts
    - Task memory
    - Dark dashboard interface

    **System Status:** 🟢 Online
    """)
