# Social-to-Lead Agentic Workflow

## Overview

This project implements a conversational AI agent for a SaaS product called AutoStream.

The agent:

* Handles product queries
* Detects high-intent users
* Captures leads
* Executes a mock API call

## Features

* Real AI using LLaMA 3 (via Ollama)
* Knowledge-based responses (RAG-style)
* Intent detection (hybrid approach)
* Stateful lead capture flow

## Tech Stack

* Python
* Ollama (Local LLM)

## How to Run

1. Install Ollama
2. Run:

   ```
   ollama run llama3
   ```
3. Run the app:

   ```
   python main.py
   ```

## Architecture

The system uses:

* LLM for natural conversation
* Rule-based triggers for intent detection
* State management for lead capture
* Tool simulation via mock API call

## Demo

https://drive.google.com/file/d/1Ab6sK0DUnnW7bj34ZZzF-Laetv-Ch9jq/view?usp=sharing

## WhatsApp Integration (Concept)

* User message → webhook server
* Server → sends to agent
* Agent response → sent back via API
* Store conversation state in database (Redis)
