import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="AI Feedback Loop Collector",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- PREMIUM STYLING ---
def local_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
        
        * {
            font-family: 'Outfit', sans-serif;
        }

        .main {
            background: radial-gradient(circle at top left, #0f172a, #020617);
        }

        /* Glassmorphism containers */
        .stMarkdown div[data-testid="stVerticalBlock"] > div:has(div.glass-card) {
            background: rgba(255, 255, 255, 0.03);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 2rem;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        }

        .glass-card {
            background: rgba(255, 255, 255, 0.03);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 1.5rem;
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 1rem;
        }

        /* Gradient Text */
        .gradient-text {
            background: linear-gradient(90deg, #00f2fe 0%, #4facfe 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700;
        }

        /* Modern Headers */
        h1, h2, h3 {
            color: #ffffff !important;
        }

        /* Input styling */
        .stTextInput input, .stTextArea textarea, .stSelectbox select {
            background-color: rgba(255, 255, 255, 0.05) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            color: white !important;
            border-radius: 10px !important;
        }

        /* Button styling */
        .stButton button {
            background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
            color: white !important;
            border: none !important;
            padding: 0.6rem 2rem !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(79, 172, 254, 0.3);
        }

        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(79, 172, 254, 0.4);
        }

        /* Sidebar Glass */
        section[data-testid="stSidebar"] {
            background-color: rgba(15, 23, 42, 0.95) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }

        /* Hide Streamlit Footer */
        footer {visibility: hidden;}
        #MainMenu {visibility: hidden;}
        </style>
    """, unsafe_allow_html=True)

local_css()

# --- CONTENT ---
st.markdown("### AI ECOSYSTEM TOOLS | DAY 44")
st.markdown("<h1 class='gradient-text'>AI Feedback Collection System</h1>", unsafe_allow_html=True)
st.markdown("#### Structured feedback ingestion for continuous model improvement.")

# Simulation data for the dashboard
if 'df' not in st.session_state:
    data = {
        'timestamp': [datetime.now()] * 10,
        'model_id': ["GPT-4o", "Claude 3.5 Sonnet", "Llama 3", "GPT-3.5", "Gemini Pro", "GPT-4o", "Llama 3", "Claude 3.5 Sonnet", "GPT-4o", "Llama 3"],
        'category': ["Hallucination", "Tone/Style", "Accuracy", "Latency", "Policy Violation", "Hallucination", "Accuracy", "Formatting", "Tone/Style", "Latency"],
        'rating': [1, 3, 2, 4, 1, 2, 1, 5, 3, 2],
        'comment': ["Gave wrong recipe", "Too formal", "Calculated wrong math", "Reasonable speed", "Blocked valid request", "Imagined factual event", "Wrong date given", "Perfect table format", "A bit dry", "Slow response"]
    }
    st.session_state.df = pd.DataFrame(data)

tabs = st.tabs(["📥 Feedback Ingestion", "📈 Analytics Dashboard", "💡 Improvement Engine"])

# --- TAB 1: FEEDBACK INGESTION ---
with tabs[0]:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("Capture AI Performance Issue")
    
    col1, col2 = st.columns(2)
    with col1:
        model_name = st.selectbox("System / Model ID", ["GPT-4o", "Claude 3.5 Sonnet", "Gemini Pro", "Llama 3", "Mistral Large", "Custom Internal Model"])
        feedback_category = st.selectbox("Feedback Category", ["Hallucination", "Accuracy", "Tone/Style", "Latency", "Policy Violation", "Formatting", "Instruction Following", "Other"])
    
    with col2:
        rating = st.slider("Quality Rating (1-5)", 1, 5, 3)
        user_prompt = st.text_input("Original User Prompt")

    ai_response = st.text_area("AI Response Snippet")
    feedback_text = st.text_area("User Observation / Complaint")

    if st.button("Submit Feedback Entry"):
        new_entry = {
            'timestamp': datetime.now(),
            'model_id': model_name,
            'category': feedback_category,
            'rating': rating,
            'comment': feedback_text
        }
        st.session_state.df = pd.concat([st.session_state.df, pd.DataFrame([new_entry])], ignore_index=True)
        st.success("Feedback successfully ingested into the improvement pipeline!")
        st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 2: ANALYTICS DASHBOARD ---
with tabs[1]:
    df = st.session_state.df
    
    # KPIs
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Reports", len(df))
    c2.metric("Avg Rating", f"{df['rating'].mean():.2f}/5")
    c3.metric("Critical Alerts", len(df[df['rating'] == 1]))
    c4.metric("Categories", df['category'].nunique())

    col_l, col_r = st.columns(2)
    
    with col_l:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("Issue Distribution")
        fig_pie = px.pie(df, names='category', hole=0.4, 
                         color_discrete_sequence=px.colors.sequential.Tealgrn_r)
        fig_pie.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', 
                             font_color='white', margin=dict(t=50, b=50, l=0, r=0))
        st.plotly_chart(fig_pie, width='stretch')
        st.markdown("</div>", unsafe_allow_html=True)

    with col_r:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("Model Performance Comparison")
        avg_rating = df.groupby('model_id')['rating'].mean().reset_index()
        fig_bar = px.bar(avg_rating, x='model_id', y='rating', 
                         color='rating', color_continuous_scale='Tealgrn')
        fig_bar.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', 
                              font_color='white', margin=dict(t=50, b=50, l=0, r=0))
        st.plotly_chart(fig_bar, width='stretch')
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### 📄 Raw Feedback Logs")
    st.dataframe(df, width='stretch')
    
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Export Feedback to CSV",
        data=csv,
        file_name='ai_feedback_logs.csv',
        mime='text/csv',
    )

# --- TAB 3: IMPROVEMENT ENGINE ---
with tabs[2]:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("🧠 Automated Improvement Roadmap")
    
    # Grouped logic for suggestions
    top_categories = df[df['rating'] < 3]['category'].value_counts()
    
    if not top_categories.empty:
        st.write("Based on recent failure patterns, the system suggests the following actions:")
        
        for cat, count in top_categories.items():
            st.markdown(f"#### Priority: {cat} ({count} reports)")
            
            if cat == "Hallucination":
                st.info("💡 **Suggestion:** Implement RAG (Retrieval-Augmented Generation) validation or increase few-shot examples for grounding.")
            elif cat == "Latency":
                st.warning("⚡ **Suggestion:** Evaluate token streaming, model quantization (FP16/INT8), or context window reduction.")
            elif cat == "Policy Violation":
                st.error("🛡️ **Suggestion:** Audit safety filters and refine system prompt constraints for edge cases.")
            elif cat == "Tone/Style":
                st.success("🎭 **Suggestion:** Fine-tune model with specific brand voice datasets or add explicit persona instructions.")
            else:
                st.write("🛠️ **Suggestion:** Review test coverage for this category and expand gold-standard evaluation sets.")
    else:
        st.success("High performance detected. No critical improvements required based on current feedback datasets.")
    
    st.markdown("</div>", unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("---")
st.markdown("<div style='text-align: center; color: #666;'>Built for Day 44 of the 50 Day AI Challenge | Antigravity AI</div>", unsafe_allow_html=True)
