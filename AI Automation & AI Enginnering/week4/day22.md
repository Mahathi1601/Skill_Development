WEEK 4 : LLM APPLICATION DEVELOPMENT

DAY 22 - LLM API Integration with Python

# LLM - Large Language Model
- AI model trained n large amounts of text so that it can understand and generate humanlike language
- LLM process your input and generates a relevant response
- API used to use an LLM inside your own python application

# API - Application Programming Interface
allows two different software applications to communicate with each other

# LLM API 
- allows developers to access an AI model through their own applications
- Without an API, you might open Gemini's website and type a question manually.
- With an API, your Python code can send the question automatically.

# How an LLP API works?
Pyhton application --> Gemini API --> Python application

Term	       Meaning
Client	       Your application that communicates with an API
Server	       The system that receives and processes requests
Endpoint	   The API address where a request is sent
Request	       Data sent to the server
Response	   Data received from the server
API key	       Credential used to authenticate your request
SDK	           Software Development Kit that simplifies API usage
JSON	       Common format for exchanging structured data
HTTP	       Protocol used for communication over the web

API --> defines how your application communicates with another service
SDK --> provides ready made code and functions to make using API easier

# Enviraonmental Variables
- values that are stored outside your source code that your application can read when it runs
- Your secret key stays separate from your application code.
- You can change keys without editing your Python program.
- You reduce the risk of accidentally uploading secrets to GitHub.

Google provides a Python library called google-genai which helps you call Gemini from Python without manually constructing HTTP requests.
- To install it --> python -m pip install -U google-genai
- To check whether it is installed --> python -m pip show google-genai
- To import it --> from google import genai

- Create a client --> client represents your connection to gemini
client = genai.Client(api_key=api_key)
- Send a request --> you provide model you want to use and the prompt you want the model to process
- API returns a response containing the generated answer

# Python Program
import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API key not found")
client = genai.Client(api_key=api_key)
question = input("Enter your question: ")
response = client.interactions.create(
    model="gemini-3.8-flash",
    input=question
)
print("\nAI Response:")
print(response.output_text)

To run this --> python main.py

response is not just a string. It is a string objext containing info about the interaction . So output_text is a convenient way to access its generated text

# AI applications: 
- AI chatbots
- Text summarizers
- Resume analyzers
- AI interview assistants
- Document question answering applications

# generate_content() vs interactions.create()
- client.interactions.create() --> Uses Google's Interactions API
- client.models.generate_content() --> Uses the Generate Content API

# python program for generate content version
from google import genai
client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain machine learning in simple words."
)
print(response.text)

# API request fails
- 400 --> invalid request --> check your request parameters
- 401 --> authentication issue --> check your API key
- 403 --> permission or access issue --> check API access and restrictions
- 404 --> resource/model not found --> check the model name or endpoint
- 429 --> quota or rate limit exceeded --> check usage and rate limits
- 500/503 --> server side issue --> retry later if appropriate

# Error Handling
import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError
load_dotenv()
try:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("API key not found in .env")
    client = genai.Client(api_key=api_key)
    question = input("Enter your question: ")
    if not question.strip():
        raise ValueError("Question cannot be empty")
    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=question
    )
    print("\nAI Response:")
    print(response.output_text)
except APIError as e:
    print("Gemini API error:", e)
except ValueError as e:
    print("Input error:", e)
except Exception as e:
    print("Unexpected error:", e)


