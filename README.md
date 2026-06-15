# Email Agent POC

A small proof of concept for building a local email triage agent. The app reads recent Gmail messages, sends each email's metadata and snippet to a local Ollama model, and prints a smart inbox digest with category, priority, confidence, reasoning, and a suggested action.

## Features

- Fetches recent Gmail messages from the last 30 days.
- Uses Gmail's read-only OAuth scope.
- Extracts sender, subject, date, and snippet metadata.
- Classifies each email into a practical inbox category.
- Runs classification through a local Ollama model.
- Prints a simple terminal digest for quick review.

## How It Works

```text
Gmail API -> gmail_reader.py -> classifier.py -> Ollama -> main.py digest
```

1. `gmail_reader.py` authenticates with Gmail and fetches recent message metadata.
2. `classifier.py` prompts a local Ollama model to return structured JSON.
3. `main.py` combines both pieces and prints the digest.

## Categories

The classifier asks the model to choose exactly one of these categories:

- Important / Action Required
- Recruiter / Job Opportunity
- Banking / Finance
- Marketing / Promotions
- Personal
- Low Priority
- Unknown

## Prerequisites

- Python 3.10 or newer
- A Google Cloud project with the Gmail API enabled
- OAuth desktop app credentials downloaded as `credentials.json`
- Ollama installed locally
- The configured Ollama model pulled locally

The current classifier uses:

```python
MODEL_NAME = "gemma3"
```

Install and prepare Ollama separately, then pull the model:

```bash
ollama pull gemma3
```

## Setup

Clone the repository:

```bash
git clone <your-repo-url>
cd email-agent-poc
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Add your Gmail OAuth credentials:

```text
credentials.json
```

Place `credentials.json` in the project root. On the first run, the app opens a browser-based Google OAuth flow and creates `token.json` for future runs.

## Running the App

Start Ollama if it is not already running:

```bash
ollama serve
```

In another terminal, run:

```bash
python main.py
```

The output looks like:

```text
Smart Inbox Digest

Subject: Example subject
From: Sender <sender@example.com>
Category: Important / Action Required
Priority: High
Confidence: 0.91
Reason: Requires a response.
Suggested Action: Reply today.
----------------------------------------------------------------------------------------------------
```

## Project Structure

```text
.
├── main.py              # CLI entry point for the inbox digest
├── gmail_reader.py      # Gmail OAuth and message metadata fetching
├── classifier.py        # Ollama-powered email classification
├── requirements.txt     # Python dependencies
├── credentials.json     # Local Google OAuth client secrets; do not commit
├── token.json           # Local OAuth token cache; do not commit
└── 1                    # Experimental alternate OpenAI-based classifier draft
```

## Security Notes

Do not commit local credentials or OAuth tokens. Before publishing to GitHub, make sure these files are ignored and removed from version control if they were ever added:

```text
credentials.json
token.json
.venv/
__pycache__/
```

A recommended `.gitignore` entry:

```gitignore
.venv/
__pycache__/
*.pyc
credentials.json
token.json
.env
```

The app currently requests Gmail read-only access:

```text
https://www.googleapis.com/auth/gmail.readonly
```

## Configuration

To change the number of emails processed, update the call in `main.py`:

```python
emails = fetch_recent_emails(10)
```

To change the Gmail search window, update the query in `gmail_reader.py`:

```python
q="newer_than:30d"
```

To change the local model, update `MODEL_NAME` in `classifier.py`.

## Troubleshooting

### Ollama is not running

If classification fails because Ollama is unavailable, start it:

```bash
ollama serve
```

### Model not found

Pull the configured model:

```bash
ollama pull gemma3
```

### Gmail authentication fails

Check that:

- Gmail API is enabled in Google Cloud.
- `credentials.json` is for a desktop OAuth client.
- Your Google account is allowed as a test user if the OAuth app is in testing mode.
- `token.json` is deleted and regenerated after changing scopes or credentials.

## Roadmap Ideas

- Add a Streamlit UI for reviewing the digest.
- Persist classified emails to a CSV or database.
- Add filters for unread, starred, or label-specific messages.
- Support configurable categories and model names.
- Add tests around prompt parsing and Gmail response handling.

## License

No license has been specified yet. Add one before publishing if you want others to use, modify, or distribute the project.
