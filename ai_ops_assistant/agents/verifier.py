import json
from llm.openai_client import LLMClient

class VerifierAgent:
    def __init__(self):
        self.llm = LLMClient()

        self.system_prompt = """
You are a Verifier Agent.
Validate execution results.
Fix missing or unclear information.
Return clean, user-readable JSON.
"""

    def verify(self, execution_result: dict) -> dict:
        response_text = self.llm.generate(
            system_prompt=self.system_prompt,
            user_prompt=json.dumps(execution_result)
        )

        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            # fallback if LLM returns text
            return {
                "verified_result": execution_result,
                "note": "Verifier returned non-JSON output"
            }
