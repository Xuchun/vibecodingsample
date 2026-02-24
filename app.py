import streamlit as st
import os
from dotenv import load_dotenv
from trip_agents import get_trip_plan

# Page Configuration
st.set_page_config(
    page_title="AI Multi-Agent Trip Planner",
    page_icon="✈️",
    layout="wide",
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
        color: #f8fafc;
    }
    .stTextInput > div > div > input {
        background-color: #1e293b;
        color: white;
        border: 1px solid #334155;
    }
    .stTextArea > div > div > textarea {
        background-color: #1e293b;
        color: white;
        border: 1px solid #334155;
    }
    .stButton > button {
        background: linear-gradient(90deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        padding: 0.5rem 1.5rem;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        opacity: 0.9;
        transform: scale(1.02);
    }
    .agent-card {
        background-color: #1e293b;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid #334155;
        margin-bottom: 1rem;
    }
    .header-text {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(90deg, #60a5fa 0%, #c084fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar for Configuration
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    api_key = st.text_input("OpenAI API Key", type="password")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
    
    st.divider()
    st.markdown("""
    ### About
    This system uses **Multi-Agent Orchestration** to plan your perfect trip.
    
    **Agents involved:**
    - 🗺️ **Planner Agent**
    - 💰 **Budget Agent**
    - 🏮 **Local Guide Agent**
    - 👨‍✈️ **Travel Agent (Orchestrator)**
    """)

# Main UI
st.markdown('<h1 class="header-text">Multi-Agent Trip Planner</h1>', unsafe_allow_html=True)
st.markdown("Enter your destination and preferences below, and our team of AI agents will craft a custom itinerary for you.")

col1, col2 = st.columns([2, 1])

with col1:
    query = st.text_area(
        "Describe your dream trip:", 
        placeholder="e.g., I want to visit Tokyo for 5 days in April. I'm interested in sushi, anime, and tech. My budget is around $2000.",
        height=150
    )

with col2:
    st.info("💡 **Tips:** Mention your interests, duration, and budget for the best results!")

if st.button("🚀 Generate Trip Plan"):
    if not os.getenv("OPENAI_API_KEY"):
        st.error("Please provide an OpenAI API Key in the sidebar to continue.")
    elif not query.strip():
        st.warning("Please enter some details about your trip.")
    else:
        plan = None
        with st.status("👨‍✈️ Travel Agent is coordinating with specialists...", expanded=True) as status:
            st.write("🗺️ Planner is sketching the itinerary...")
            try:
                plan = get_trip_plan(query)
                status.update(label="✅ Trip Plan Completed!", state="complete", expanded=False)
            except Exception as e:
                status.update(label="❌ Error occurred", state="error")
                st.error(f"An error occurred: {e}")

        if plan:
            st.divider()
            st.markdown("### ✈️ Your Customized Trip Plan")
            st.markdown(plan)
            st.balloons()

# Footer
st.markdown("---")
st.markdown("<div style='text-align: center; color: #64748b;'>Built with OpenAI Agents SDK & streamlit</div>", unsafe_allow_html=True)
