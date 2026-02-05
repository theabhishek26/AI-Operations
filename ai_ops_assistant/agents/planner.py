import json
from llm.openai_client import LLMClient

class PlannerAgent:
    def __init__(self):
        self.llm = LLMClient()

        self.system_prompt = """
You are a Planner Agent for an AI Operations Assistant.

Your job:
- Convert the user's task into a structured execution plan.
- Choose the correct tools.
- Output ONLY valid JSON.

Available tools:
1. GitHubTool
   - action: search_repositories
   - params: { "query": string }

2. NewsTool
   - action: get_latest_news
   - params: { "query": string }

3. QuoteTool
   - action: get_random_quote
   - params: {}

Rules:
- Do NOT add explanations.
- Do NOT add extra fields.
- Always follow the JSON schema exactly.
"""

        self.user_prompt_template = """
User task:
"{task}"

Return JSON in this format:

{{
  "steps": [
    {{
      "tool": "...",
      "action": "...",
      "params": {{ }}
    }}
  ]
}}
"""

    def plan(self, task: str) -> dict:
        raw_output = self.llm.generate(
            system_prompt=self.system_prompt,
            user_prompt=self.user_prompt_template.format(task=task)
        )

        try:
            return json.loads(raw_output)
        except json.JSONDecodeError:
            raise ValueError("Planner returned invalid JSON")
