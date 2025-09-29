# test_gemini.py
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

try:
    print("--- Sending a test message to Gemini... ---")
    model = ChatGoogleGenerativeAI(model="models/gemini-2.5-pro")
    response = model.invoke("Hello, how are you?")
    print("\n--- TEST SUCCESSFUL! ---")
    print("Response from Gemini:")
    print(response.content)

except Exception as e:
    print("\n--- TEST FAILED! ---")
    print("An error occurred:")
    print(e)