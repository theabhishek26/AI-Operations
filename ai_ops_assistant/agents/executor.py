from tools.github_tool import GitHubTool
from tools.news_tool import NewsTool
from tools.quote_tool import QuoteTool


class ExecutorAgent:
    def __init__(self):
        self.github = GitHubTool()
        self.news = NewsTool()
        self.quote = QuoteTool()

    def execute(self, plan: dict) -> dict:
        results = []

        for step in plan.get("steps", []):
            tool = step.get("tool")
            action = step.get("action")
            params = step.get("params", {})

            try:
                if tool == "GitHubTool":
                    if not hasattr(self.github, action):
                        raise ValueError(f"Invalid GitHubTool action: {action}")
                    output = getattr(self.github, action)(**params)

                elif tool == "NewsTool":
                    if not hasattr(self.news, action):
                        raise ValueError(f"Invalid NewsTool action: {action}")
                    output = getattr(self.news, action)(**params)

                elif tool == "QuoteTool":
                    if not hasattr(self.quote, action):
                        raise ValueError(f"Invalid QuoteTool action: {action}")
                    output = getattr(self.quote, action)(**params)

                else:
                    output = {"error": f"Unknown tool: {tool}"}

            except Exception as e:
                output = {"error": str(e)}

            results.append({
                "tool": tool,
                "action": action,
                "output": output
            })

        return {"results": results}
