# WEEK 4 : LLM APPLICATION DEVELOPMENT

# DAY 24 - Structured Output and JSON

# structured output helps in returning the information in a predefined format, making it easier for your application to use.
# If Gemini returns a paragraph, extracting these values is inconvenient.
# If Gemini returns JSON, your Python application can directly access each field.

# JSON --> JavaScript Object Notation
# It is a lightweight format used to store and exchange data between applications.
# DataTypes --> String,Number, Boolean, Array, Object, Null

# Python has builtin module called json
# helps you convert pyhton objects into JSON and JSON into pyhton objects
# methods - dumps(), loads(), dump(), load()

python -m pip install --upgrade google-genai pydantic python-dotenv
GEMINI_API_KEY=your_actual_api_key

import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Define the expected response structure
class StudyNotes(BaseModel):
    topic: str
    definition: str
    key_points: list[str]
    example: str
    difficulty: str

topic = input("Enter a topic: ")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"Generate beginner-friendly study notes about {topic}.",
    config={
        "response_mime_type": "application/json",
        "response_schema": StudyNotes
    }
)

# Validate the generated response
notes = StudyNotes.model_validate_json(response.text)

print("\nTOPIC:", notes.topic)
print("\nDEFINITION:", notes.definition)

print("\nKEY POINTS:")
for point in notes.key_points:
    print("-", point)

print("\nEXAMPLE:", notes.example)
print("\nDIFFICULTY:", notes.difficulty)


# Define the struture --> generate the response --> validate it --> use the data

# Getting JSON from an LLM is not the end of the process. Your application must check whether the response contains the correct data.

# Validate using python's json module
import json
data = '{"topic": "Python", "score": 90}'
try:
    result = json.loads(data)
    print(result["topic"])
    print(result["score"])
except json.JSONDecodeError:
    print("Invalid JSON format")

# validate using pydantic
from pydantic import BaseModel, ValidationError
class Student(BaseModel):
    name: str
    age: int
    marks: float
data = {
    "name": "Student",
    "age": 20,
    "marks": 89.5
}
try:
    student = Student.model_validate(data)
    print(student.name)
    print(student.age)
    print(student.marks)
except ValidationError as e:
    print(e)
# pydantic checks whether the supplied data matches the type and constraints defined inyour model
 
#Term --> Meaning
# JSON parsing --> Checks whether the text is valid JSON
# Schema validation	--> Checks whether the data has the expected fields and types
# Structured output	--> Asks the LLM to produce data matching a defined schema

# Valid JSON does not automatically mean correct information. You should still check the actual content.

python -m pip install --upgrade google-genai pydantic python-dotenv


import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field, ValidationError
load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
class StudyNotes(BaseModel):
    topic: str = Field(description="Name of the topic")
    definition: str
    key_points: list[str]
    example: str
    difficulty: str
topic = input("Enter a topic: ")
try:
    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=f"Create beginner-friendly study notes about {topic}.",
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": StudyNotes.model_json_schema()
        }
    )
    notes = StudyNotes.model_validate_json(
        response.output_text
    )
    print("\nTOPIC:", notes.topic)
    print("\nDEFINITION:", notes.definition)
    print("\nKEY POINTS:")
    for point in notes.key_points:
        print("-", point)
    print("\nEXAMPLE:", notes.example)
    print("\nDIFFICULTY:", notes.difficulty)
except ValidationError as e:
    print("The response did not match the expected structure:")
    print(e)
except Exception as e:
    print("Something went wrong:", e)


# AI Study Notes Generator
# Build a command-line application that generates structured notes for any technical topic.

import os
import json
from dotenv import load_dotenv
from pydantic import BaseModel
from google import genai
# Pydantic model
class StudyNotes(BaseModel):
    topic: str
    definition: str
    key_points: list[str]
    example: str
    difficulty: str
# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Gemini API key not found!")
client = genai.Client(api_key=api_key)
# Get topic
topic = input("Enter topic: ").strip()
if not topic:
    raise ValueError("Topic cannot be empty!")
# Create prompt
prompt = f"""
Generate structured study notes about {topic}.
Return:
- topic
- definition
- key_points
- example
- difficulty
Requirements:
- key_points must be a list of strings.
- difficulty must be Beginner, Intermediate, or Advanced.
- Use simple explanations.
- Include a practical example.
"""
try:
    # Generate JSON response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": StudyNotes
        }
    )
    # Validate response
    notes = StudyNotes.model_validate_json(response.text)
    # Display notes
    print("\n===== AI GENERATED STUDY NOTES =====")
    print("Topic:", notes.topic)
    print("\nDefinition:", notes.definition)
    print("\nKey Points:")
    for point in notes.key_points:
        print("-", point)
    print("\nExample:", notes.example)
    print("\nDifficulty:", notes.difficulty)
    # Save JSON
    with open("study_notes.json", "w", encoding="utf-8") as file:
        json.dump(notes.model_dump(), file, indent=4)
    print("\nNotes saved successfully!")
except Exception as e:
    print("Something went wrong:", e)


# To run : python main.py

