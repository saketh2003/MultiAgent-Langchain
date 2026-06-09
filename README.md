# MultiAgent-Langchain

MultiAgent-Langchain is a Python research assistant built with LangChain and Streamlit. It combines multiple AI agents to search the web, scrape content, draft a research report, and critique the finished result.

## Features

- Multi-agent research workflow
- Search agent powered by Tavily web search
- Reader agent for scraping and extracting readable page content
- Writer chain that generates structured research reports
- Critic chain that provides review feedback on the report
- Streamlit UI for an interactive demo

## Technologies Used

- Python
- Streamlit
- LangChain
- Groq Chat (`langchain-groq`)
- Tavily search API
- BeautifulSoup
- Readability-lxml
- Trafilatura
- Requests
- Python Dotenv

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-org>/MultiAgent-Langchain.git
   cd MultiAgent-Langchain
   ```

2. Create a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Tavily API key:

   ```env
   TAVILY_API_KEY=your_api_key_here
   ```

## Running the Project

- Run the Streamlit app:

  ```bash
  streamlit run app.py
  ```

- Run the pipeline example directly:

  ```bash
  python main.py
  ```

## Architecture

The project is organized into a lightweight modular structure:

- `app.py` — Streamlit front-end and UI definitions
- `main.py` — simple script to trigger the research pipeline with a sample topic
- `src/Agents/agents.py` — builds the LangChain agents, prompt templates, and writer/critic chains
- `src/pipelines/pipelines.py` — orchestrates the research flow across agents and document generation
- `src/tools/tools.py` — implements the external tools for web search and URL scraping

### Pipeline flow

1. `build_search_agent()` searches the web for topic-related sources.
2. `build_reader_agent()` scrapes the most relevant URL and extracts text.
3. `writer_chain` generates a research report from collected content.
4. `critic_chain` evaluates the report and returns improvement feedback.

## Usage

- Open the Streamlit app in your browser.
- Enter a research topic.
- The app runs search and scraping agents, drafts a report, and displays critique.

## Notes

- Ensure your `.env` file includes a valid `TAVILY_API_KEY`.
- The code is designed for educational and prototyping use.
- See `LICENSE` for license details.
