# Week3 - Generative AI and LLM Fundamentals

# Day 18 - Prompt engineering, zero-shot and few-shot prompting

# Prompt Engineering
# process of designing and improving instructions given to an AI model
# process of writing clear and effective instructions to get the desired output from an AI model

# anatomy of a good prompt
# 5 important elements : Role --> Task --> Context --> Constraints --> Output Format
# You don't have to include all five elements in every prompt. Use the ones that are useful for the task.

# Types of Prompting  ---> 4 types

# Zero-shot Prompting
# asking an AI to perform a task without giving it any examples
# AI has to understand the task from your instruction alone.

# One-shot prompting
# giving AI one example before asking it to perform the task
# AI uses the example to understand the expected pattern

# Few-shot prompting
# giving AI a small number of examples before asking it to perform a similar task
# AI learns the expected response pattern from the examples in given prompt

# Role-Based prompting
# assigning a specific role to AI before giving it a task
# giving a role helps guide style and focus of the response
# it doesn't automatically make the AI an actual expert or guarantee accuracy


# How to improve a bad prompt :-
 
# Weak prompt :
# Give me project ideas.

# Improved Prompt :
# Act as a software project mentor.
# Suggest 5 innovative AI-based mini-project
# ideas for a third-year CSE student.
# Requirements:
# - Intermediate to advanced difficulty.
# - Software-only projects.
# - Should be achievable in 3 months.
# - Should solve real-world problems.
# For each idea, provide:
# 1. Problem statement
# 2. Proposed solution
# 3. Technology stack
# 4. Expected output


# Advanced Prompting Techniques
# Role prompting --> assign a role to the AI
# Contextual prompting --> provide background information
# Constraint prompting --> set rules and limitations
# Structured prompting --> specify the output format
# iterative prompting --> improve the prompt based on the response
# chain-of-thought prompting --> ask for a clear explanation or solution steps -- encourages step by step problem solving
# Least-to-Most prompting --> brake a large problem into smaller problems and solve them in order 
# Self-Refine Prompting --> ask the AI to review its own output and improve it
# Generated Knowledge Prompting --> Provide additional information or domain-specific knowledge before asking the AI to perform a task.
# Maieutic Prompting --> Ask follow-up questions to examine different parts of an answer and identify inconsistencies.
# Prompt Chaining --> Divide a complex task into multiple prompts. The output of one prompt becomes the input of the next.
# Prompt Aggregation --> Run multiple prompts on different parts of a task, then combine their results.

# You can control the format of an AI response by clearly specifying the output format in your prompt.
# like length, format, structure , language, style

# Advanced Prompt engineering best practices
# separate instructions and context
# provide an escape condition
# use consistent formatting
# control output length
# validate responses
# experiment with prompt order
# use external tools
# use domain specific context