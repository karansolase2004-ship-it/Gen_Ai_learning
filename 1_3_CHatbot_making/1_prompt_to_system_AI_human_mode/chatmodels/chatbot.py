""" from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq

model = ChatGroq(model = "openai/gpt-oss-120b", temperature=0.9)

messages = []

print("----------- Welcome Type 0 to exit applicaton---------------- ")

while True : 
  prompt = input("You : ")
  messages.append(prompt)
  if prompt == "0" : 
    break
  response = model.invoke(messages)
  messages.append(response.content)
  print("Bot : ", response.text)

for item in messages:
    print(item, "\n") """

from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

model = ChatGroq(model = "openai/gpt-oss-120b", temperature=0.9)

print("Choose your Ai Mode : ")
print("Press 1 for Angry Mode")
print("Press 2 for Funny Mode")
print("Press 3 for Sad Mode")

choice = int(input("Tell u r Response ? "))

if choice == 1: 
  mode = "You are an Angry Ai Agent. You responsd aggresively and impatiently."
elif choice == 2 : 
  mode = "You are very Funny Ai Agent. You respond with humor and jokes"
elif choice == 3 : 
  mode = "You are an Sad Agent.You respond a heavy, melancholic tone, frequent sighs (sigh), and reluctant resignation"

messages = [
  #  SystemMessage(content = "You are a Funny AI Agent")
  SystemMessage(content = mode)
]

print("----------- Welcome Type 0 to exit applicaton---------------- ")

while True : 
  prompt = input("You : ")
  messages.append(HumanMessage(content=prompt))
  if prompt == "0" : 
    break
  response = model.invoke(messages)
  messages.append(AIMessage(response.content))
  print("Bot : ", response.text)

for item in messages:
    item.pretty_print()

# print(messages)