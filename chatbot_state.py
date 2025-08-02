# chatbot_state.py

import streamlit as st

class ChatbotState:
    def __init__(self):
        """Initializes all necessary session state variables for the chatbot."""
        if "messages" not in st.session_state:
            st.session_state.messages = []
            st.session_state.chat_state = "greeting"
            st.session_state.gathered_info = {}
            st.session_state.questions_generated = False
            st.session_state.sentiment_scores = []
            st.session_state.conversation_ended = False

    def get_state(self, key):
        """Retrieves a value from the session state."""
        return st.session_state.get(key)

    def set_state(self, key, value):
        """Sets a value in the session state."""
        st.session_state[key] = value

    def append_message(self, role, content):
        """Appends a message to the chat history."""
        st.session_state.messages.append({"role": role, "content": content})

    def get_messages(self):
        """Returns the entire chat history."""
        return st.session_state.messages

    def get_gathered_info(self):
        """Returns the gathered candidate information."""
        return st.session_state.gathered_info

    def update_gathered_info(self, key, value):
        """Updates a specific piece of gathered candidate information."""
        st.session_state.gathered_info[key] = value

    def get_sentiment_scores(self):
        """Returns the list of sentiment scores."""
        return st.session_state.sentiment_scores

    def add_sentiment_score(self, score):
        """Adds a new sentiment score to the list."""
        st.session_state.sentiment_scores.append(score)

    def transition_state(self, new_state):
        """Transitions the chatbot to a new conversation state."""
        st.session_state.chat_state = new_state

    def is_conversation_ended(self):
        """Checks if the conversation has ended."""
        return st.session_state.get("conversation_ended", False)

    def end_conversation(self):
        """Sets the flag to indicate the conversation has ended."""
        st.session_state.conversation_ended = True