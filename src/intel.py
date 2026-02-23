import os
import re
import json
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def analyze_competitor(company_name: str, content: str, your_company: str = "") -> dict:
    prompt = f"""You are a competitive intelligence analyst.

Analyzing: {company_name}
Your company: {your_company or 'Not specified'}

Competitor content:
{content[:6000]}

Respond ONLY with valid JSON:
{{
  "positioning": "string — how they position themselves in 1-2 sentences",
  "key_claims": ["string — specific claims they make about their product"],
  "pricing_signals": ["string — any pricing, packaging, or tier signals found"],
  "product_signals": ["string — product features, roadmap hints, capabilities mentioned"],
  "target_personas": ["string — who they're targeting based on the content"],
  "weaknesses": ["string — gaps, limitations, or complaints implied in the content"],
  "threats_to_us": ["string — how this content signals competitive threats"],
  "opportunities": ["string — market gaps or weaknesses we could exploit"],
  "messaging_themes": ["string — repeated themes or words in their messaging"]
}}

Be specific — reference actual language and claims from the content."""

    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = response.content[0].text.strip()
    raw = re.sub(r"^```[a-z]*\n?", "", raw)
    raw = re.sub(r"\n?```$", "", raw)
    return json.loads(raw)
