# app.py
import streamlit as st
import os
import json
from dotenv import load_dotenv
from ui_components import render_main_ui, render_sidebar, display_chat_messages, show_download_button, render_quick_reply_buttons
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from chatbot_engine import ChatbotEngine 
from textblob import TextBlob
from prompts import question_generation_prompt
import time


# Load environment variables
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

# Define the Pydantic model for candidate information
class CandidateInfo(BaseModel):
    full_name: str = Field(description="Candidate's full name")
    email_address: str = Field(description="Candidate's email address")
    phone_number: str = Field(description="Candidate's phone number")
    years_of_experience: int = Field(description="Candidate's years of experience")
    desired_positions: list[str] = Field(description="A list of desired job positions")
    current_location: str = Field(description="Candidate's current location")
    tech_stack: list[str] = Field(description="A list of programming languages, frameworks, and databases")

parser = PydanticOutputParser(pydantic_object=CandidateInfo)


# UI 
st.set_page_config(page_title="TalentScout Hiring Assistant", page_icon="🤖")

# Custom CSS
st.markdown("""
<style>
/* Main app container */
.stApp {
    background-color: #F0F2F6;
    color: #333333;
}
/* Header */
.stApp > header {
    background-color: #0078D4;
    color: white;
    padding: 10px;
}
.stApp h1 {
    color: #1a1a1a;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    font-size: 2.5em;
    font-weight: 600;
}
/* Chat bubbles */
.stChatMessage {
    padding: 10px 15px;
    border-radius: 20px;
    margin: 10px 0;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
}
.stChatMessage.user {
    background-color: #E6F2FF;
    color: #333333;
    align-self: flex-end;
    border-top-right-radius: 5px;
}
.stChatMessage.assistant {
    background-color: #FFFFFF;
    color: #333333;
    align-self: flex-start;
    border-top-left-radius: 5px;
}
/* Sidebar */
.sidebar .sidebar-content {
    background-color: #2D3E50; /* Darker shade for professional look */
    color: white;
}
/* Input box */
.stTextInput > div > div > input {
    border-radius: 20px;
    border: 1px solid #ddd;
    padding: 10px 15px;
}
/* Buttons */
.stButton>button {
    border-radius: 20px;
    background-color: #0078D4;
    color: white;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}
/* Loader spinner */
.stSpinner > div > div > div {
    border-top-color: #0078D4;
}
</style>
""", unsafe_allow_html=True)




# Initialize ChatbotEngine
chatbot_engine = ChatbotEngine(openai_api_key, parser, question_generation_prompt)
state_manager = chatbot_engine.state_manager

# Initial greeting 
if not state_manager.get_messages():
    initial_response = "Hello! I'm TalentScout's AI Hiring Assistant. What is your full name?"
    state_manager.append_message("assistant", initial_response)

# Render UI 
render_main_ui()
render_sidebar(st.session_state.chat_state, st.session_state.gathered_info, st.session_state.sentiment_scores)
display_chat_messages(st.session_state.messages)



# Main app
if user_input := st.chat_input("Start the conversation..."):
    st.chat_message("user").markdown(user_input)
    state_manager.append_message("user", user_input)
    response = chatbot_engine.process_input(user_input)
    with st.chat_message("assistant"):
        state_manager.append_message("assistant", response)
        st.markdown(response)
    
if state_manager.get_state("chat_state") == "question_generation" and not state_manager.get_state("questions_generated"):
    with st.spinner("Generating technical questions..."):
        questions = chatbot_engine.generate_questions()
        state_manager.append_message("assistant", questions)
        with st.chat_message("assistant"):
            st.markdown(questions)




# Render quick reply buttons and download button
render_quick_reply_buttons(state_manager.get_state("chat_state"), chatbot_engine) # Pass chatbot_engine instance
show_download_button(state_manager.get_gathered_info(), state_manager.get_messages(), state_manager.get_sentiment_scores(), state_manager.is_conversation_ended())