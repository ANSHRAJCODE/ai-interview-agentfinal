# # list_models.py
# import os
# import google.generativeai as genai
# from dotenv import load_dotenv

# # Load and configure API key
# load_dotenv()
# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# print("--- Available Gemini Models for Your API Key ---")

# # List all models and filter for the ones that can generate content
# for model in genai.list_models():
#     if 'generateContent' in model.supported_generation_methods:
#         print(model.name)

# print("\n-------------------------------------------------")

# list_models.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load and configure API key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("--- Available Embedding Models for Your API Key ---")

# List all models and filter for the ones that can create embeddings
for model in genai.list_models():
    if 'embedContent' in model.supported_generation_methods:
        print(model.name)

print("\n-------------------------------------------------")