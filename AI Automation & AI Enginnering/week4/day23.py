# WEEK 4 : LLM APPLICATION DEVELOPMENT

# DAY 23 - Prompt Engineering & Prompt Templates

# PROMPT ENGINEERING
# prompt is the intruction or question that you give to an AI model
# process of designing and improving those instructions so that the model produces useful, accurate and relevant responses
# A good prompt reduces ambiguity. It doesn't guarantee that every response will be correct.

# 5 elements of a good prompt
# role
# context
# task
# constraints
# output format


# same theory as previous week 

#  using prompt templates with gemini in python

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

system_prompt = """
You are a friendly programming tutor.
Explain concepts in beginner-friendly language.
Use simple examples.
Avoid unnecessary technical terminology.
"""

user_prompt = """
Explain object-oriented programming in Java.
Give three real-world examples.
"""

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=user_prompt,
    config=types.GenerateContentConfig(
        system_instruction=system_prompt
    )
)
print(response.text)


# Prompt refinement
# it is an iterative process
# write a prompt --> generate an AI response --> Evaluate the response --> improve the prompt --> Repeat until the response meets your requirements


import os
from dotenv import load_dotenv
from google import genai
from prompts import create_study_prompt
# Load environment variables
load_dotenv()
# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")
# Check API key
if not api_key:
    print("API key not found. Check your .env file.")
    exit()
# Create Gemini client
client = genai.Client(api_key=api_key)
# Collect user inputs
topic = input("Enter topic: ").strip()
level = input("Enter level (Beginner/Intermediate/Advanced): ").strip()
language = input("Enter language: ").strip()
try:
    examples = int(input("Number of examples: "))
    if examples < 0:
        print("Number of examples cannot be negative.")
        exit()
except ValueError:
    print("Please enter a valid number.")
    exit()
# Generate customized prompt
prompt = create_study_prompt(
    topic, level, language, examples
)
print("\nGenerating your explanation...\n")
# Send prompt to Gemini
try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )
    print("AI Response:\n")
    print(response.text)
except Exception as e:
    print("Something went wrong:", e)
