# WEEK 4 : LLM APPLICATION DEVELOPMENT

# DAY 25 - Embeddings and Semantic Similarity

# Embeddings are the numerical representation of the text
# it is a list of numbers (a vector) that represents the meaning of the text
# illustrative numbers , not actual model output
# embeddings convert text into numerical vectors that capture semantic information

# Vector
# simply an ordered list of numbers
# 3 dimensions 
# in real embedding models, vectors may contain hundreds or thousands of dimensions

# each number in vectgor contributes to the representation learned by the embedding model.
# individual dimensions usually do not have simple human readable meanings

# Dimension: Number of values in a vector.
# Vector: Ordered numerical representation.
# Embedding model: Model that converts text into vectors.
# Vector space: Mathematical space in which these vectors are represented.

# keyword search 
# looks for matching words. It may fail to find the relevant sentence because the wording is different
# exact terms matter 
# often uses indexes and text macthing
# good for exact names and terms

# semantic search 
# looks for similar meanings. It can identify that the sentence about python is relevant even though the exact words are different
# similar wording can work
# uses embeddings and similarity
# good for natural language questions

# cosine similarity
# computer decide whether two vectors are similar through one common method is called cosine similarity.
# it measures angle between two vectors
# similar direction = similarity closer to 1
# perependicular direction = similarity around 0
# opposite direction = similarity closer to -1
# formula : cosine similarity(A,B) = (A.B) / ( ||A||*||B|| )
#  A similarity score is not necessarily a percentage or probability.

# Generate embeddings using Gemini
# Step 1 :  install packages
python -m pip install google-genai python-dotenv
# Step 2 : project structure
# 3 files in 1 folder : main.py, .env, .gutignore
# Step 3 : Configure your API key in .env file
# GEMINI_API_KEY=your_api_key
# Step 4 : Generate embeddings 
import os
import math
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API key not found")
client = genai.Client(api_key=api_key)
sentences = [
    "I love programming",
    "I enjoy coding",
    "The weather is rainy"
]
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=sentences,
    config=types.EmbedContentConfig(
        task_type="SEMANTIC_SIMILARITY"
    )
)
embeddings = response.embeddings
for i in range(len(sentences)):
    print("\nSentence:", sentences[i])
    print("Vector dimensions:", len(embeddings[i].values))
    print("First five values:", embeddings[i].values[:5])

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        score = cosine_similarity(
            embeddings[i].values,
            embeddings[j].values
        )
        print(sentences[i], "vs", sentences[j])
        print("Similarity:", round(score, 4))

def cosine_similarity(a, b):
    dot = sum(a[i] * b[i] for i in range(len(a)))
    mag_a = math.sqrt(sum(x*x for x in a))
    mag_b = math.sqrt(sum(x*x for x in b))
    if mag_a == 0 or mag_b == 0:
        return 0
    return dot / (mag_a * mag_b)

