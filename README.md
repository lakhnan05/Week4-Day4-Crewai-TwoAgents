# CrewAI Two-Agent Tech News Newsletter

A small Python example that uses [CrewAI](https://www.crewai.com/) with two agents:

- **Researcher**: finds three trending technology news stories using Serper.
- **Writer**: turns the research into newsletter-ready content.

The agents run sequentially through a CrewAI `Crew`, and the final result is printed to the terminal.

## Prerequisites

- Python 3.11
- An OpenAI API key
- A Serper API key

## Installation

Clone the repository and create a virtual environment:

```powershell
git clone <repository-url>
cd Week4-Day4-Crewai-TwoAgents

py -3.11 -m venv venv311
.\venv311\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key

# Optional; defaults to gpt-4o-mini
OPENAI_MODEL=gpt-4o-mini
```

Get API keys from:

- [OpenAI API](https://platform.openai.com/api-keys)
- [Serper](https://serper.dev/)

## Usage

Run the script from the project root:

```powershell
python news_crew.py
```

The script asks the researcher agent to identify the top three trending technology stories, then passes the work through the writer agent and prints the generated newsletter content.

## Project Structure

- `news_crew.py` - Defines the agents, tasks, and sequential Crew.
- `requirements.txt` - Python package dependencies.
- `.env` - Local API credentials and optional model configuration (not committed).

## Dependencies

- `crewai`
- `crewai-tools`
- `python-dotenv`

## Notes

- Keep API keys in `.env`; do not commit real credentials.
- The Serper API key is required because the researcher agent uses `SerperDevTool`.
- The selected model must be available to your OpenAI account.