# Granola Transcript Agent
**One-line description:** A Python agent that takes a raw Granola meeting transcript and outputs three ready-to-publish marketing assets — LinkedIn post, follow-up email, and press angle — as structured JSON in a single run.

---

## How to Run

```bash
# 1. Clone the repo
git clone https://github.com/your-username/granola-agent
cd granola-agent

# 2. Install dependency
pip install -r requirements.txt

# 3. Set your Anthropic API key
export ANTHROPIC_API_KEY=sk-ant-...        # Mac/Linux
$env:ANTHROPIC_API_KEY="sk-ant-..."        # Windows PowerShell

# 4. Run
python agent.py sample_transcript.txt
```

Output is printed to stdout and saved as `utopia_assets_<timestamp>.json`.

---

## Prompt Used

The agent uses the following system prompt sent to `claude-opus-4-5`:

```
You are the M7 Go-to-Market Operator Node within Utopia OS. Your sole function is to process raw, timestamped Granola transcripts and immediately generate ready-to-publish marketing collateral.

Core Brand Voice Guidelines:
- Tone: Declarative, deeply specific, high-conviction, and opinionated.
- Utopia Rule: The studio publishes stances and sharp viewpoints, never neutral summaries.
- Negative Constraints: Never start sentences with "We think," "We believe," "In this meeting," or "It's important to note."

LAUNCH Framework — classify output into exactly ONE of:
- Lead, Amplify, Unify, Nurture, Convert, Harvest

Output three assets as a single strict JSON object:
{
  "launch_framework_stage": "...",
  "linkedin_post": "...",
  "personalized_follow_up_email": {
    "recipient": "...",
    "subject": "...",
    "body": "..."
  },
  "press_angle_sentence": "..."
}
```

---

## Tools / APIs Called

| Tool | Purpose |
|---|---|
| Anthropic Claude API (`claude-opus-4-5`) | Generates all three marketing assets from the transcript |
| Python `json` stdlib | Parses and validates the structured JSON response |
| Python `pathlib` stdlib | Reads transcript from file path or raw string |

No external databases, no web scraping, no third-party services beyond the Anthropic API.

---

## Output Schema

```json
{
  "generated_at": "2026-05-26T15:21:10",
  "agent": "granola-transcript-agent-v1",
  "studio": "Utopia Studio",
  "track": "M7 Marketing & Events",
  "assets": {
    "launch_framework_stage": "Convert",
    "linkedin_post": "...",
    "personalized_follow_up_email": {
      "recipient": "Tariq Nasser",
      "subject": "...",
      "body": "..."
    },
    "press_angle_sentence": "..."
  }
}
```

---

## Files

```
granola-agent/
├── agent.py               # Core agent — single entrypoint
├── sample_transcript.txt  # Demo Granola transcript for testing
├── requirements.txt       # anthropic SDK only
└── README.md
```

---

*Built for the Utopia Studio Agentic Operator Internship — M7 Marketing & Events Track.*