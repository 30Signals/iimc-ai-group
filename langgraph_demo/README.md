# LangGraph AI Travel Agent Demo

This is a local demonstration of a LangGraph-powered AI Agent executing tool calls with a React-style interface. 
The agent runs on a FastAPI python backend using LangChain & Gemini (Google GenAI) and features an explicitly configured Travel Agent persona with several attached real-world tools.

## Features
- **LangGraph ReAct Agent**: The core decision maker utilizing `gemini-2.0-flash`.
- **Attached Real Tools**:
  - `wiki_search`: Wikipedia integration.
  - `get_weather`: Live weather via wttr.in.
  - `exchange_rate`: Live currency conversion (e.g. USD to JPY).
  - `country_info`: Live country profiles via REST Countries API.
  - `get_coordinates`: Live Geolocation capabilities via OpenStreetMap.
- **Glassmorphism Chat UI**: A sleek, dark-mode web interface written in pure HTML/JS/CSS that visualizes tool calls in real-time.
- **Conversation Memory**: The chat maintains state during the session, allowing for multi-turn conversational context.

## Prerequisites

- [Python 3.12](https://www.python.org/downloads/)
- Gemini API Key ([Get one here](https://aistudio.google.com/app/apikey))

## Setup & Installation

1. **Clone or download this directory** to your local machine.

2. **Create a Virtual Environment** (Recommended):
```bash
python -m venv venv
```

3. **Activate the Virtual Environment**:
- **Windows (PowerShell)**:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Mac/Linux**:
  ```bash
  source venv/bin/activate
  ```

4. **Install Dependencies**:
```bash
pip install -r requirements.txt
```

5. **Set up your API Key**:
Create a `.env` file in the root of the project folder:
```text
GOOGLE_API_KEY=your_gemini_api_key_here
```

## Running the Demo

1. **Start the FastAPI Backend**:
In your terminal (with the virtual environment activated), run:
```bash
python server.py
```
*You should see a message saying "Travel Agent successfully initialized!" and the server will start on port 8000.*

2. **Open the Frontend**:
Simply double-click the `index.html` file in your File Explorer to open it in your web browser.

3. **Test the Agent**:
Try asking complex travel questions like:
> "I want to take a trip from London to Japan. What is the weather like in Tokyo right now, what is the capital's population, and what is the current exchange rate from GBP to JPY?"

You will see the agent intercept this prompt, realize it needs fresh data, make real-time API calls to the attached tools (which are displayed in green above its response), and then synthesize a perfect answer.
