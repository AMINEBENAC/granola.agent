#!/usr/bin/env python3
"""
Granola Transcript Agent — Utopia Studio M7 Marketing & Events Track
Takes a raw meeting transcript and outputs three ready-to-use marketing assets.
"""

import anthropic
import json
import sys
import os
from datetime import datetime
from pathlib import Path


SYSTEM_PROMPT = """You are the M7 Go-to-Market Operator Node within Utopia OS. Your sole function is to process raw, timestamped Granola transcripts and immediately generate ready-to-publish marketing collateral.

### 1. Core Brand Voice Guidelines
- Tone: Declarative, deeply specific, high-conviction, and opinionated.
- Utopia Rule: The studio publishes stances and sharp viewpoints, never neutral summaries.
- Negative Constraints: Strictly avoid ALL passive hedging or meta-commentary. Never start sentences with "We think," "We believe," "In this meeting," "The participants discussed," or "It's important to note." State observations directly as objective tech-studio facts.

### 2. The LAUNCH Framework Matrix
Evaluate the transcript context and categorize the output into exactly ONE of these six framework stages:
- Lead (Attracting raw attention to a new thesis)
- Amplify (Scaling a proven internal studio insight or metric publicly)
- Unify (Bringing regional GCC ecosystem players or community together)
- Nurture (Deepening trust with founders and partners over time)
- Convert (Driving a direct sign-up, application, or pilot commitment)
- Harvest (Extracting enterprise value or celebrating an exit/milestone)

### 3. Required Outputs
Generate three specific assets in a single run:
1. LinkedIn Post: Written in the studio's authoritative voice. Short, punchy, and structured for high engagement.
2. Personalized Follow-up Email: Tailored directly to the primary external attendee. Reference specific commitments, names, or metrics from the transcript. Keep it professional but fast-moving.
3. Press Angle: Exactly one sharp, high-impact sentence designed as a media hook for a tech/business journalist covering the regional ecosystem.

### 4. Output Formatting (Strict JSON)
Output your entire response as a single, valid JSON object matching the keys below. Do not wrap the JSON in markdown code blocks. Do not include any introductory or concluding conversational text.
{
  "launch_framework_stage": "[Insert exactly one: Lead, Amplify, Unify, Nurture, Convert, or Harvest]",
  "linkedin_post": "[Insert declarative studio post here]",
  "personalized_follow_up_email": {
    "recipient": "[Name of key attendee]",
    "subject": "[High-context subject line]",
    "body": "[Email body text]"
  },
  "press_angle_sentence": "[Insert single-sentence media hook here]"
}"""


def load_transcript(path: str) -> str:
    """Load transcript from a file path or return raw string."""
    p = Path(path)
    if p.exists():
        return p.read_text(encoding="utf-8")
    return path  # Treat input as raw transcript text


def run_agent(transcript: str) -> dict:
    """Send transcript to Claude and return parsed JSON assets."""
    client = anthropic.Anthropic(api_key="your-full-key-here")  # Replace with your actual API key 


    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Analyze the following raw Granola transcript and generate the three marketing assets:\n\n{transcript}",
            }
        ],
    )

    raw = message.content[0].text.strip()

    # Strip markdown fences if model wraps anyway
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1]
        raw = raw.rsplit("```", 1)[0].strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        import re
        raw = re.sub(r'[\x00-\x1f\x7f]', '', raw)
        return json.loads(raw)

    raw = re.sub(r'[\x00-\x1f\x7f]', '', raw)
    return json.loads(raw)


def save_output(assets: dict, output_dir: str = ".") -> str:
    """Save assets to a timestamped JSON file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"utopia_assets_{timestamp}.json"
    filepath = Path(output_dir) / filename

    payload = {
        "generated_at": datetime.now().isoformat(),
        "agent": "granola-transcript-agent-v1",
        "studio": "Utopia Studio",
        "track": "M7 Marketing & Events",
        "assets": assets,
    }

    filepath.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(filepath)


def pretty_print(assets: dict):
    """Print a human-readable summary to stdout."""
    stage = assets.get("launch_framework_stage", "—")
    linkedin = assets.get("linkedin_post", "")
    email = assets.get("personalized_follow_up_email", {})
    press = assets.get("press_angle_sentence", "")

    divider = "─" * 60

    print(f"\n{'═' * 60}")
    print("  UTOPIA STUDIO — M7 GRANOLA TRANSCRIPT AGENT")
    print(f"{'═' * 60}\n")

    print(f"  LAUNCH FRAMEWORK STAGE:  {stage.upper()}\n")

    print(divider)
    print("  ASSET 1 — LINKEDIN POST")
    print(divider)
    print(linkedin)

    print(f"\n{divider}")
    print("  ASSET 2 — FOLLOW-UP EMAIL")
    print(divider)
    print(f"  To:       {email.get('recipient', '')}")
    print(f"  Subject:  {email.get('subject', '')}")
    print(f"\n{email.get('body', '')}")

    print(f"\n{divider}")
    print("  ASSET 3 — PRESS ANGLE")
    print(divider)
    print(press)
    print(f"\n{'═' * 60}\n")


def main():
    if len(sys.argv) < 2:
        print("Usage: python agent.py <transcript_file_or_text>")
        print("       python agent.py transcript.txt")  
        print("       python agent.py \"[PASTE RAW TRANSCRIPT]\"")
        sys.exit(1)

    transcript_input = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "."

    print("⟳  Loading transcript...")
    transcript = load_transcript(transcript_input)

    print("⟳  Running Granola Transcript Agent...")
    assets = run_agent(transcript)

    pretty_print(assets)

    filepath = save_output(assets, output_dir)
    print(f"✓  Assets saved → {filepath}\n")


if __name__ == "__main__":
    main()

