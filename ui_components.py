# ui_components.py

import streamlit as st
from report_generator import generate_pdf_report
from chatbot_state import ChatbotState 
from textblob import TextBlob 
import time

def render_main_ui():
    """Renders the main title and introduction of the app."""
    st.title("TalentScout Hiring Assistant 🤖")
    st.markdown("Hello, welcome to the TalentScout automated hiring process. I'm here to guide you through a brief Q&A session to get to know your skills and experience. Let's get started!")

def render_sidebar(chat_state, gathered_info, sentiment_scores):
    """Renders the sidebar with progress and candidate details."""
    with st.sidebar:
        st.subheader("Progress 📈")
        
        stages = ["Name", "Email", "Phone", "Experience", "Position", "Location", "Tech Stack"]
        progress_percentage = 0
        current_stage_index = -1
        
        state_to_progress = {
            "greeting": 0,
            "info_gathering_email": 14,
            "info_gathering_phone": 28,
            "info_gathering_experience": 42,
            "info_gathering_position": 56,
            "info_gathering_location": 70,
            "tech_stack_declaration": 85,
            "question_generation": 100,
            "end_conversation": 100
        }
        progress_percentage = state_to_progress.get(chat_state, 0)
        
        st.progress(progress_percentage, text=f"Progress: {progress_percentage}%")
        
        st.subheader("Candidate Details 👤")
        if gathered_info:
            for key, value in gathered_info.items():
                if value:
                    st.write(f"**{key.replace('_', ' ').capitalize()}**: {value}")

        if sentiment_scores:
            avg_sentiment = sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else 0
            st.markdown(f"**Average Sentiment:** `{avg_sentiment:.2f}`")
            
            if avg_sentiment > 0.1:
                st.success("😊 Positive Tone")
            elif avg_sentiment < -0.1:
                st.error("😞 Negative Tone")
            else:
                st.info("😐 Neutral Tone")

def display_chat_messages(messages):
    """Displays all messages from the session state."""
    for message in messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

def show_download_button(gathered_info, messages, sentiment_scores, conversation_ended):
    """Shows a download button for the report if the conversation has ended."""
    if conversation_ended:
        try:
            avg_sentiment = sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else 0
            pdf_report = generate_pdf_report(gathered_info, messages, avg_sentiment)
            
            st.download_button(
                label="Download Report",
                data=pdf_report,
                file_name=f"TalentScout_Report_{gathered_info.get('full_name', 'candidate').replace(' ', '_')}.pdf",
                mime="application/pdf",
                type="primary",
            )
        except Exception as e:
            st.error(f"Error generating report: {e}")

def render_quick_reply_buttons(chat_state, chatbot_engine):
    """Renders quick-reply buttons based on the current chat state."""
    if chat_state == "info_gathering_experience":
        st.write("Or select from the options below:")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("0-2 years"):
                user_input = "0-2 years" # Get the input from the button
                analysis = TextBlob(user_input) # Calculate sentiment
                chatbot_engine.state_manager.add_sentiment_score(analysis.sentiment.polarity) # Add score
                
                response = chatbot_engine.process_input(user_input)
                
                chatbot_engine.state_manager.append_message("user", user_input)
                chatbot_engine.state_manager.append_message("assistant", response)
                
                st.rerun()

        with col2:
            if st.button("3-5 years"):
                user_input = "3-5 years"
                analysis = TextBlob(user_input)
                chatbot_engine.state_manager.add_sentiment_score(analysis.sentiment.polarity)
                
                response = chatbot_engine.process_input(user_input)
                
                chatbot_engine.state_manager.append_message("user", user_input)
                chatbot_engine.state_manager.append_message("assistant", response)
                
                st.rerun()

        with col3:
            if st.button("5+ years"):
                user_input = "5+ years"
                analysis = TextBlob(user_input)
                chatbot_engine.state_manager.add_sentiment_score(analysis.sentiment.polarity)
                
                response = chatbot_engine.process_input(user_input)
                
                chatbot_engine.state_manager.append_message("user", user_input)
                chatbot_engine.state_manager.append_message("assistant", response)
                
                st.rerun()