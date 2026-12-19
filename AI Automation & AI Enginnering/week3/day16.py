# Week3 - Generative AI and LLM Fundamentals

# Day 16 - What are LLMs? How ChatGPT and Gemini work at a high level

# LLM --> Large Language Model
# AI model trained on large maounts of text and other data to understand and generate human like language
# ex : chatGPT  Google Gemini, Claude, Llama
# generates text based on learned patterns and the context it receives.
# tasks --> text generation, summarization, translation, question answering, code generation, classification
# receives question --> process words and their context --> used patterns learned during training --> generates relevant answer

# Large -> has large trining datasets , many parameters, significant computational requirements
# Language -> works with languages
# model --> system learns patterns from data

# LLM generate an answer through the concept called NExt Token Prediction

# token --> can be a word, part of word or punctuation

# model predicts a likely next token , the predicts another toke using the updated context, continuing until it generates the response
# process is repeated until the model reaches an appropriate stopping point or output limit
# LLMs generate responses one token at a time, using the preceding context

# What happens inside an LLM?
# 1. Training data --> info used to train an AI model
# 2. Parameters --> numerical values inside model that are adjusted using training
# 3. Weights -->learned numerical values that influence how info flows through the neural network
# 4. training --> process through which a model adjusts its parameters to improve its predictions

# neural network
# ML model inspired loosely by the way biological neurons are connected
# consists of interconnected computational units called neurons
# consists of 3 layers --> input layer, hidden layers , output layer

# Tranformer
# An architecture that uses attention mechanisms to process relationships between tokens.
# neural network architecture that become a mojor foundation for modern LLMs

# components:-
# tokenization --> converts text into tokens
# embeddings --> converts tokens into numerical representations
# positional information --> respresents token order
# attention --> helps model identify which parts of the input are important in relation to other parts
# neural network layers --> process the info and learn complex patterns
# output generation --> produces next token

# Attention --> a mechanism that helps a model focus on relevant parts of the input when processing information.
# helps the model identify relevant relationships between words or tokens
# Self-Attention --> model needs to understand which earlier word "it" refers to.
# allows each token in a sequence to consider other tokens in that same sequence when building its representation.
# The model can use relationships between different words to understand the context of "it".

# encounter three terms :- 
# Query(Q) --> what a token is looking for
# Key(K) --> info used to determine relevance
# Value(V) --> info that contributes to resulting representation 

# How are LLMs trained?
# 1. collect training data --> Text, code and other data
# 2. tokenization --> Convert input into tokens
# 3. pretraining --> Learn patterns and predict tokens
# 4. fine tuning and alignment --> Improve usefulness, instruction following and behavior
# 5. AI Assistant --> Responds to user instruction

# Pretraining 
# initial large scale training stage of an LLM
# intial board training, uses large scale training data, learns general patterns , creates a pretrained model

# Fine-tuning --> further tarining an already pretrained model using a more specific dataset or objective
# additional targeted training, uses more specific data, adapts behavior or capabilities

# LLM vs Traditional Chatbot
# Traditional rule-based chatbot	               LLM-based chatbot
# Follows predefined rules                         Uses learned patterns
# Limited predefined responses	                   Generates flexible responses
# Often uses keywords and decision trees	       Understands context more flexibly
# Difficult to handle unexpected questions	       Can handle a wider range of questions
# Requires manually defined conversation paths	   Can respond to many different instructions

# traditional chatbots can also use NLP and other AI techniques; not every non-LLM chatbot is purely rule-based

# Gemini
# google's family of generative AI models and its AI assistant experience
# Gemini models can work with different kinds of information, depending on the model and its capabilities

# Google Gemini	
# Google's AI model family and assistant	
# Available through Google products and APIs	
# Supports text and other modalities depending on model	 

# ChatGPT
# OpenAI's AI models and assistant
# Available through ChatGPT and OpenAI APIs
# Supports text and other modalities depending on

# Multimodal model
# AI model that can process more than one type of info
