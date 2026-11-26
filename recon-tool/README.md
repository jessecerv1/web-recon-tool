# Web Recon Tool

A lightweight reconnaissance tool with a Flask web interface and an AI-generated summary of findings. Built for the Reconnaissance Phase AI Web Interface Hacking Tool assignment.

## What it does

Given a target URL, it automatically:
- Grabs HTTP response headers (server type, tech hints)
- Fetches `robots.txt` and `sitemap.xml`
- Checks for common exposed files/paths (`.git/config`, `.env`, admin panels, etc.)
- Pulls page title and meta tags
- Sends the findings to an LLM (OpenAI API) to summarize results and suggest next steps for a pentester

## Setup

```bash
pip install -r requirements.txt
```

Optional — enable the AI summary feature by setting your OpenAI API key:

```bash
export OPENAI_API_KEY="your-key-here"      # macOS/Linux
set OPENAI_API_KEY=your-key-here           # Windows cmd
$env:OPENAI_API_KEY="your-key-here"        # Windows PowerShell
```

Without a key set, the tool still runs — it just skips the AI summary section.

## Run

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Usage

Enter a target URL you own or have explicit permission to test (e.g., a local Metasploitable VM) and click Scan.

**Only use this against systems you own or are authorized to test.**

## Project structure

```
recon-tool/
├── app.py              # Flask web app / routes
├── recon.py            # Core recon logic (headers, robots.txt, file checks, page meta)
├── ai_summary.py       # Sends findings to OpenAI for a summary + next-step suggestions
├── requirements.txt
└── templates/
    ├── index.html      # Scan input form
    └── results.html    # Results display page
```
