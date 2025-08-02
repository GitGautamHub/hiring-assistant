# chatbot_engine.py
import json
from langchain_openai import OpenAI
from langchain.memory import ConversationBufferMemory
from langchain.vectorstores import FAISS
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.schema import Document
from chatbot_state import ChatbotState
import time

class ChatbotEngine:
    def __init__(self, openai_api_key, parser, question_generation_prompt):
        """Initializes the LLM, RAG, and other core components."""
        self.llm = OpenAI(api_key=openai_api_key, temperature=0.6)
        self.memory = ConversationBufferMemory()
        self.parser = parser
        self.vector_db = self._load_and_create_vector_db(openai_api_key)
        self.state_manager = ChatbotState()
        self.question_generation_prompt = question_generation_prompt

    def _load_and_create_vector_db(self, openai_api_key):
        """Loads tech questions and creates a FAISS vector database."""
        with open('data/tech_questions.json', 'r') as f:
            data = json.load(f)
        
        docs = []
        for item in data:
            for q in item["questions"]:
                docs.append(Document(page_content=q, metadata={"tech": item["tech"]}))
                
        embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
        return FAISS.from_documents(docs, embeddings)

    def process_input(self, user_input):
        """Processes user input and generates a response based on the current state."""
        current_state = self.state_manager.get_state("chat_state")
        response = ""
        
        if current_state == "greeting":
            self.state_manager.update_gathered_info("full_name", user_input)
            self.state_manager.transition_state("info_gathering_email")
            response = f"Hello, {user_input}! Great to meet you. What is your email address?"

        elif current_state == "info_gathering_email":
            if "@" in user_input and "." in user_input:
                self.state_manager.update_gathered_info("email_address", user_input)
                self.state_manager.transition_state("info_gathering_phone")
                response = "Thank you. What is your phone number?"
            else:
                response = "That doesn't look like a valid email. Could you please try again?"
        
        elif current_state == "info_gathering_phone":
            if user_input.replace(' ', '').replace('-', '').isdigit():
                self.state_manager.update_gathered_info("phone_number", user_input)
                self.state_manager.transition_state("info_gathering_experience")
                return "Thanks. How many years of experience do you have?"
            else:
                return "Please provide a valid phone number."

        elif current_state == "info_gathering_experience":
            self.state_manager.update_gathered_info("years_of_experience", user_input)
            self.state_manager.transition_state("info_gathering_position")
            return "Got it. What are your desired positions? (e.g., 'Software Engineer, Data Scientist')"

        elif current_state == "info_gathering_position":
            positions = [p.strip() for p in user_input.split(',')]
            self.state_manager.update_gathered_info("desired_positions", positions)
            self.state_manager.transition_state("info_gathering_location")
            return "Thank you. Where is your current location?"

        elif current_state == "info_gathering_location":
            self.state_manager.update_gathered_info("current_location", user_input)
            self.state_manager.transition_state("tech_stack_declaration")
            return "Thanks for all the info! Now, please tell me about your technical skills. What's your primary tech stack?"
        

        elif current_state == "tech_stack_declaration":
            self.state_manager.update_gathered_info("tech_stack", [tech.strip() for tech in user_input.split(',')])
            self.state_manager.transition_state("question_generation")
            response = "Thanks! Please give me a moment while I prepare your technical questions."
            
        elif current_state == "question_generation":
            if self.state_manager.get_state("questions_generated"):
                self.state_manager.transition_state("end_conversation")
                response = "Thank you for answering the questions. That's all for now!"
            else:
                response = "Thanks! Please give me a moment while I prepare your technical questions."

        elif current_state == "end_conversation":
            self.state_manager.end_conversation()
            response = "Thank you for your time. Your details have been submitted to the recruitment team. We will get back to you shortly."
            time.sleep(1) 
        
        return response
    
    def generate_questions(self):
        """A new method to handle the LLM call for question generation."""
        tech_stack_str = ", ".join(self.state_manager.get_gathered_info().get('tech_stack', []))
        
        relevant_docs = self.vector_db.similarity_search(tech_stack_str, k=5)
        context = "\n".join([doc.page_content for doc in relevant_docs])
        prompt = self.question_generation_prompt.format(tech_stack=tech_stack_str, context=context)
        
        questions = self.llm.invoke(prompt)
        self.state_manager.set_state("questions_generated", True)
        return questions