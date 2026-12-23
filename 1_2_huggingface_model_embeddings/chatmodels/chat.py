from dotenv import load_dotenv
load_dotenv()

# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
# from langchain_mistralai import ChatMistralAI

# model = ChatGoogleGenerativeAI(model="gemini-4-hydrogen")
# model = init_chat_model("groq:openai/gpt-oss-120b")
model = ChatGroq(model = "openai/gpt-oss-120b", temperature = 0,max_tokens = 150)
# Mistral does not have free model : 
# model = ChatMistralAI(model = "mistral-small-2603")

# response = model.invoke("What is Football ?")
response = model.invoke("Write a poem on AI ?")

print(response.text)


