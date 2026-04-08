from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv('GROQ_API_KEY')

class LLM:
    def __init__(self,llm:ChatGroq):
        self.llm = llm

    def initialiseLLM(self):
        self.llm = ChatGroq(groq_api_key=groq_api_key,model="llama-3.1-8b-instant",temperature=0.1,max_tokens=1024)
    
    def getLLM(self):
        return self.llm

llm_instance = LLM(llm=None)
llm_instance.initialiseLLM()



