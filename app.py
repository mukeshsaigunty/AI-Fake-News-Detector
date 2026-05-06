import streamlit as st
from fake_news_detector import check_news
import json

# Set page config for dark theme
st.set_page_config(
    page_title="AI Fake News Detector",
    page_icon="🔍",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom CSS for dark theme and styling
st.markdown("""
    <style>
    /* Dark theme background */
    .stApp {
        background: linear-gradient(135deg, #1e1e2e 0%, #2d2d44 100%);
    }
    
    /* Main title styling */
    h1 {
        color: #00d4ff;
        text-align: center;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
    }
    
    /* Subtitle styling */
    .subtitle {
        color: #b0b0c0;
        text-align: center;
        font-size: 0.95rem;
        margin-bottom: 2rem;
    }
    
    /* Input area styling */
    .stTextArea textarea {
        background-color: #2d2d44 !important;
        color: #ffffff !important;
        border: 2px solid #00d4ff !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #00d4ff, #0099cc) !important;
        color: #1e1e2e !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        font-weight: bold !important;
        font-size: 1.1rem !important;
        cursor: pointer !important;
        transition: all 0.3s !important;
    }
    
    .stButton > button:hover {
        transform: scale(1.02) !important;
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.6) !important;
    }
    
    /* Result card styling */
    .result-card {
        background-color: #2d2d44;
        border-radius: 15px;
        padding: 20px;
        border-left: 5px solid #00d4ff;
        margin-top: 20px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    /* Status badges */
    .status-real {
        background-color: #28a745 !important;
        color: white !important;
    }
    
    .status-fake {
        background-color: #dc3545 !important;
        color: white !important;
    }
    
    .status-unclear {
        background-color: #ffc107 !important;
        color: #1e1e2e !important;
    }
    
    /* Text color adjustments */
    .stMarkdown, p {
        color: #ffffff !important;
    }
    
    </style>
""", unsafe_allow_html=True)

# Title and description
st.markdown("<h1>🔍 AI Fake News Detector</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='subtitle'>LangChain + Gemini 2.5 Flash + Tavily Search</p>",
    unsafe_allow_html=True
)

# Initialize session state
if "result" not in st.session_state:
    st.session_state.result = None
if "loading" not in st.session_state:
    st.session_state.loading = False

# Input area
st.markdown("### 📰 Enter News to Check")
news_claim = st.text_area(
    label="news_input",
    placeholder="Example: India successfully landed Chandrayaan-3 near the Moon's south pole",
    height=100,
    label_visibility="collapsed"
)

# Check News button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("✨ Check News", use_container_width=True):
        if news_claim.strip():
            st.session_state.loading = True
            with st.spinner("🔍 Searching evidence and analyzing..."):
                try:
                    result = check_news(news_claim)
                    st.session_state.result = result
                    st.session_state.loading = False
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.session_state.loading = False
        else:
            st.warning("⚠️ Please enter a news claim to check!")

# Display results
if st.session_state.result:
    result = st.session_state.result
    
    st.markdown("---")
    st.markdown("<div class='result-card'>", unsafe_allow_html=True)
    
    # Status badge with color coding
    status = result.get("status", "UNKNOWN")
    confidence = result.get("confidence", 0)
    summary = result.get("summary", "")
    
    # Determine color based on status
    if status == "REAL":
        status_color = "#28a745"
        status_emoji = "✅"
    elif status == "FAKE":
        status_color = "#dc3545"
        status_emoji = "❌"
    elif status == "NOT ENOUGH EVIDENCE":
        status_color = "#ffc107"
        status_emoji = "⚠️"
    else:
        status_color = "#6c757d"
        status_emoji = "❓"
    
    # Display status badge
    st.markdown(f"""
        <div style="text-align: center; margin-bottom: 15px;">
            <span style="
                background-color: {status_color};
                color: {'#1e1e2e' if status == 'NOT ENOUGH EVIDENCE' else 'white'};
                padding: 10px 20px;
                border-radius: 20px;
                font-weight: bold;
                font-size: 1.3rem;
                display: inline-block;
            ">
                {status_emoji} {status}
            </span>
        </div>
    """, unsafe_allow_html=True)
    
    # Display confidence
    st.markdown(f"### 📊 Confidence Level: **{confidence}%**")
    
    # Confidence bar visualization
    progress_color = status_color
    st.markdown(f"""
        <div style="
            width: 100%;
            height: 8px;
            background-color: #404050;
            border-radius: 10px;
            overflow: hidden;
            margin-bottom: 15px;
        ">
            <div style="
                width: {confidence}%;
                height: 100%;
                background-color: {progress_color};
                transition: width 0.3s;
            "></div>
        </div>
    """, unsafe_allow_html=True)
    
    # Display summary
    st.markdown(f"### 📝 Summary\n{summary}")
    
    # Display raw JSON (for developers)
    with st.expander("📋 View Raw JSON Response"):
        st.json(result)
    
    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #808090; font-size: 0.85rem; margin-top: 2rem;">
        <p>🚀 Powered by LangChain, Gemini 2.5 Flash, and Tavily Search API</p>
        <p>⚠️ Always verify information from multiple sources</p>
    </div>
""", unsafe_allow_html=True)
