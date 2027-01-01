# WEEK 4 : LLM APPLICATION DEVELOPMENT

# DAY 25 - Function Calling / Tool Calling

# LLM could answer in 2 ways: 
# 1. Without function calling (calculates and returns the answer directly)
# 2. With function calling (calls a fucntion to calculate the answer and returns the answer)

# how function calling works:
# user --> LLM --> function calling --> python executes the function --> LLM responds 
# LLM doesn't directly execute the function, it requests the tool call and the application executes the functiona nd  sends its result back to the LLM

# TOOL --> external capability that an AI model can repeat
# Function declaration --> tells LLM what tools are available
# Function arguments --> values that re passed to the function
# Tool execution --> python application recieves the function name and arguments , identifies the correct function , executes it and sends the result back to the model
# Tool response --> result of the executed function is returned to the LLM, which can then generate a natural language response


# Function calling:
# LLM can generate an answer based on its learned patterns, but it is not a reliable calculator.
# LLM can request python program to execute a calculator function
# User --> Gemini LLM --> Function call --> Python executes --> Gemini Responds

# Function calling:
# model generated text
# uses its learned knowledge
# cannot execute your python functions by itself
# useful for explnations and summaries

# Function calling :
# model can request external tools
# can use external data and computation
# your application executes the requested function
# useful for calculations, APIs and actions


# PROJECT

# Step 1 : install required packages
# Step 2 : Configure your API key
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
# Tool 1
def add(a: float, b: float) -> float:
    """Adds two numbers."""
    return a + b
# Tool 2
def subtract(a: float, b: float) -> float:
    """Subtracts the second number from the first."""
    return a - b
# Tool 3
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers."""
    return a * b
# Tool 4
def divide(a: float, b: float) -> str:
    """Divides the first number by the second."""
    if b == 0:
        return "Cannot divide by zero"
    return str(a / b)
print("AI Calculator Assistant")
question = input("Enter your calculation: ")
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=question,
    config=types.GenerateContentConfig(
        tools=[add, subtract, multiply, divide]
    )
)
print("\nAI Assistant:")
print(response.text)

# SDK sends the function result back to Gemini , which produces the final response
# 2 ways:
# Automatic function calling : SDK handles function execution and follow up respons
# Manual function calling : you inspect the requested function , execute it yourself and send the result back

# when automatic execution is disables, you can inspect the function calls yourself
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Multiply 25 by 40",
    config=types.GenerateContentConfig(
        tools=[multiply],
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True
        )
    )
)
print(response.function_calls)

# model returns a structured function-call request.code can inspect its name and arguments, execute the correct function, and send a function response back to the model.
