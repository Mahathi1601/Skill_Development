# Week3 - Generative AI and LLM Fundamentals

# Day 19 - System prompts, user prompts, temperature, hallucinations

# 2 types of instructions:
# System prompt - tells AI how it should behave
# User Prompt - tells AI what you want it to do

# A system instruction doesn't guarantee perfect compliance, but it guides the model's behaviour.

# Temperature in AI
# setting that influences how an AI model chooses its next words or tokens
# Low Temperature : responses tend to be more predictable and consistent
# High Temperature : responses tend to be more varied and creative

# Temperature controls the randomness of generated responses. 
# Higher temperature generally produces more varied outputs
# while lower temperature produces more predictable outputs.

# temperature doesn't increase the intelligence of a model
# high temp does not automatically mean a better answer
# low temp does not guarantee factual accuracy
# the effect depends on the model and its generation settings

# AI Hallucinations
# occurs when a AI model produces information that sounds convincing but is incorrect , fabricated or unsupported

# why do hallucinations happen?
# Prediction-based generation --> LLMs generate responses by predicting likely next tokens. They do not automatically verify every statement against a trusted source.
# Incomplete information --> If the model doesn't have enough information, it may still generate an answer rather than clearly admitting uncertainty.
# Ambiguous prompts --> If your question is unclear, the model may misunderstand what you're asking.
# Outdated or missing knowledge --> The model may not know about recent developments or information that wasn't available to it.
# incorrect context -->  If you provide false information in your prompt, the model may build its response around that information.

# How can we reduce hallucinations?
# Clear prompting --> Gives specific instructions
# Provide context --> Gives the model relevant information
# Grounding	--> Uses trusted documents or sources
# Fact verification --> Checks important claims independently
# Ask for uncertainty --> Encourages the model to say when it doesn't know

# How to write a Good system prompt
# good system prompt shoudl clearly define the AI's role, behaviour, rules, response format, limitations

# System prompt template
# You are a [ROLE].
# Your task is to [RESPONSIBILITY].
# Follow these instructions:
# 1. [RULE 1]
# 2. [RULE 2]
# 3. [RULE 3]
# Your response should be in [FORMAT].
# If you do not know the answer, say so.
# Do not invent information.