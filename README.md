# 🤖 Agentic AI Assistant

A simple AI Assistant built using **Streamlit**, **LangChain**, **Groq LLM**, **Tavily Search**, and **WeatherStack API**.

The assistant can answer general questions, search the web for the latest information, and provide real-time weather updates for any city.

## Features

- 🔍 Web search using Tavily
- 🌦 Real-time weather information
- 🤖 AI-powered responses using Groq (Llama 3.3 70B)
- 💬 Simple and interactive Streamlit interface

## Tech Stack

- Python
- Streamlit
- LangChain
- Groq API
- Tavily Search API
- WeatherStack API

## Installation

Clone the repository:

```bash
git clone <your-repository-link>
cd <repository-folder>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API keys:

```text
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
WEATHER_API_KEY=your_weatherstack_api_key
```

Run the application:

```bash
streamlit run app.py
```

## Example Queries

- What is the capital of Argentina?
- Latest Wimbledon news
- Weather in Vizianagaram
- Explain LangChain
- Latest AI news

## Project Structure

```
project/
│── app.py
│── .env
│── requirements.txt
└── README.md
```

## Author

**Megavardhan Sarvasiddi**
