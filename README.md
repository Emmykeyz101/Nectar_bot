# Nectar_bot 🤖

**Nectar_bot** is a conversational AI chatbot built with Python and powered by the Groq API. It uses a large language model to understand user questions and generate helpful responses.

This project is part of my learning journey in Python, Object-Oriented Programming (OOP), and AI Engineering.

## Features

- Interactive chatbot through the terminal.
- AI-generated responses using Groq.
- Conversation history to maintain context.
- Custom system prompt defining the chatbot's identity and behaviour.
- Token usage tracking.
- Basic error handling for API requests.
- Exit functionality using `q`.

## Technologies Used

- Python
- Groq API
- OpenAI Python SDK
- python-dotenv
- Object-Oriented Programming (OOP)

## Project Structure

```text
AI-ENG/
├── chat_bot.py
├── .env
├── .gitignore
└── README.md
```

**Note:** The `.env` file contains private API credentials and must never be uploaded to GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Enter the project directory

```bash
cd AI-ENG
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install openai python-dotenv
```

### 6. Configure your API key

Create a `.env` file in the project directory and add:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 7. Run the chatbot

```bash
python chat_bot.py
```

## How It Works

Nectar_bot connects to Groq using the OpenAI-compatible Python SDK. User messages are stored in a conversation history and sent to the selected language model. The model generates a response, which is displayed and stored to maintain conversational context.

The application also tracks token usage and generates a usage report when the user exits.

## What I Learned

- Python classes and objects.
- Constructors and instance attributes.
- Functions and methods.
- Lists and dictionaries.
- API integration.
- Environment variables and API key protection.
- Exception handling.
- Conversation history management.
- Token usage tracking.
- Working with Large Language Models.

## Future Improvements

- Persistent conversation storage.
- Graphical user interface.
- Multiple AI model support.
- Improved token and cost monitoring.
- User authentication.
- Web application deployment.

---

**Project:** Nectar_bot  
**Category:** AI Engineering / Python Development  
**Status:** Ongoing development
