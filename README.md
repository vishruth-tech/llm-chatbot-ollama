# LLM Chatbot using Ollama

## Overview
This project is a simple conversational AI chatbot built using Llama models via the Ollama API. It demonstrates how modern Large Language Models (LLMs) can be used to create chat-based applications.

## Features
- Multi-turn conversation support
- Memory simulation using message history
- Clear conversation command (`clear`)
- Conversation inspection (`history`)
- Runs fully locally using Ollama

## Tech Stack
- Python
- Ollama (Llama 3.2)
- OpenAI-compatible API

## How it Works
The chatbot sends the entire conversation history to the model for each request. Since LLMs are stateless, this approach simulates memory and allows the bot to maintain context.

## Setup Instructions

1. Install Ollama  
2. Pull the model: ollama pull llama3.2
3. Install dependencies: pip install -r requirements.txt
4. Run the chatbot: python app.py

## Example
You: My name is Vishruth  
Bot: Nice to meet you Vishruth  

You: What is my name?  
Bot: Your name is Vishruth  

## Concepts Learned
- LLM inference
- Context window
- Token-based APIs
- Chat-based interaction design

## Demo
![Chatbot Demo](demo.png)