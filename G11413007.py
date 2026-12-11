	
from google import genai

client = genai.Client(api_key= open("api_key.txt" , "r").read())

chat = client.chats.create(model="gemini-3.5-flash-lite")       
G = chat.send_message("今年是民國幾年?  10字以內簡答")

print("G:", G.text)