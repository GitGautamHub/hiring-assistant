# TalentScout Hiring Assistant 🤖

![](Images/image1.png "Chat UI")

## Project Overview

This is an intelligent Hiring Assistant chatbot that uses AI and Machine Learning to screen candidates. The main purpose of this application is to gather essential candidate information, generate relevant technical questions based on their skills using a custom knowledge base, and create a detailed report after the conversation.

![](Images/image2.png "Chat UI")
---
![](Images/image3.png "Chat UI")
---
![](Images/image4.png "Chat UI")
---

## Features

* **Modular Architecture:** The codebase is organized into separate modules for the UI, state management, and the chatbot's core engine, making it highly scalable and easy to maintain.
* **Guided Conversation Flow:** The chatbot uses a multi-stage, rule-based system to guide the conversation, ensuring all required information is collected in a structured manner.
* **RAG-powered Question Generation:** It leverages **RAG (Retrieval-Augmented Generation)** to create relevant and specific technical questions tailored to the candidate's declared tech stack.
* **Interactive UI:** The user interface is built with Streamlit, featuring a progress bar, quick-reply buttons, and a professional design for a seamless user experience.
* **Detailed PDF Report:** At the end of the conversation, it generates a comprehensive PDF report containing the candidate's details, the full conversation history, and an overall sentiment analysis score.



## Installation Instructions

To set up and run this project on your local machine, follow these steps:

1.  **Clone the Repository:**
    ```bash
    git clone [repository-url]
    cd hiring-assistant
    ```

2.  **Set up a Virtual Environment:**
    ```bash
    python -m venv venv
    venv\Scripts\activate  # On Windows
    source venv/bin/activate  # On macOS/Linux
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Add your OpenAI API Key:**
    Create a `.env` file in the `hiring-assistant` directory and add your OpenAI API key to it:
    ```
    OPENAI_API_KEY="YOUR_API_KEY"
    ```

***

## Usage Guide

To run the application, execute the following command in your terminal:

```bash
streamlit run app.py
```

A web browser will open with the chatbot interface. Start the conversation, and the bot will guide you through the Q&A process.

Technical Details
-----------------

This application is built with a modular architecture, where core logic is separated into different files for better maintainability.

*   **Languages:** Python
    
*   **Libraries:** Streamlit for the UI, LangChain for LLM orchestration, TextBlob for sentiment analysis, FPDF for PDF generation, and FAISS for RAG.
    
*   **Architecture:** It utilizes **RAG (Retrieval-Augmented Generation)** with a custom knowledge base (tech\_questions.json) to retrieve questions. The state of the application is managed by a dedicated ChatbotState class, which encapsulates st.session\_state for cleaner code.
    

Prompt Design
-------------

The prompts are carefully crafted to ensure a smooth conversational flow. A specialized question\_generation\_prompt is designed with strict rules to prevent the LLM from generating irrelevant questions and to ensure it sticks to the candidate's declared tech stack.

Challenges & Solutions
----------------------

Several key challenges were faced during development and were addressed as follows:

*   **Abrupt Conversation Ending:** The chatbot would end the conversation without waiting for the user's answers. This was solved by modifying the state transition logic to only move to the final state after receiving a new user input following the question generation.
    
*   **Irrelevant Question Generation:** When a candidate listed a single skill, the LLM would generate questions for related technologies. This was fixed by making the question\_generation\_prompt more restrictive, explicitly instructing the LLM to stick only to the provided skills.
    
*   **"Stuck" UI on Button Clicks:** The app would get stuck after a button click due to a Streamlit rerun issue. This was resolved by correctly using st.rerun() along with manual state updates to ensure a proper UI refresh.
    
*   **PDF Encoding Errors:** An encoding error would occur when generating the PDF report due to special characters like emojis. This was fixed by removing non-standard characters before adding it to the PDF.