# AI Operations Assistant

## Overview
This project is an AI Operations Assistant that utilizes FastAPI to handle tasks through a structured execution plan. It consists of three main components: the Planner, Executor, and Verifier agents. The system intelligently breaks down tasks into executable steps and uses external APIs to gather data.

## Architecture

### Components
1. **PlannerAgent**: Converts user tasks into structured execution plans using an LLM (Language Model).
2. **ExecutorAgent**: Executes the plans by interacting with various tools (GitHub, News, Quotes).
3. **VerifierAgent**: Validates the execution results and ensures clarity and completeness.

## Available Tools

### 1. GitHubTool
**Purpose**: Search for GitHub repositories based on a query.

**Action**: `search_repositories`

**Parameters**:
- `query` (string, required): The search query (e.g., "AI", "machine learning", "python")

**Returns**: Top 3 repositories sorted by stars, including:
- Repository name
- Star count
- Description

**Example Output**:
```json
[
  {
    "name": "tensorflow/tensorflow",
    "stars": 180000,
    "description": "An Open Source Machine Learning Framework for Everyone"
  }
]
```

**Requirements**: 
- Optional: `GITHUB_TOKEN` environment variable for higher API rate limits

---

### 2. NewsTool
**Purpose**: Fetch the latest news articles based on a topic.

**Action**: `get_latest_news`

**Parameters**:
- `query` (string, optional, default: "technology"): The news topic to search for

**Returns**: Top 5 news articles with:
- Article title
- News source name

**Example Output**:
```json
[
  {
    "title": "AI Breakthroughs in 2025",
    "source": "Tech News Daily"
  }
]
```

**Requirements**: 
- Required: `NEWS_API_KEY` environment variable (get from https://newsapi.org)

---

### 3. QuoteTool
**Purpose**: Retrieve a random motivational or inspirational quote.

**Action**: `get_random_quote`

**Parameters**: None

**Returns**: A random quote with:
- Quote content
- Author name

**Example Output**:
```json
{
  "quote": "The only way to do great work is to love what you do.",
  "author": "Steve Jobs"
}
```

**Requirements**: None (uses public API)

## Installation
To set up the project, follow these steps:

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ai_ops_assistant
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install the required packages**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory with the following keys:
   ```
   OPENAI_API_KEY=your_openai_api_key
   NEWS_API_KEY=your_news_api_key
   GITHUB_TOKEN=your_github_token  
   ```
   
   Get your API keys from:
   - OpenAI: https://platform.openai.com/api-keys
   - News API: https://newsapi.org/register
   - GitHub Token: https://github.com/settings/tokens

## Running the Application

### Step 1: Start the Server
Execute the following command in your terminal:
```bash
uvicorn main:app --reload
```

Expected output:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

The server will now be running at `http://127.0.0.1:8000`.

### Step 2: API Endpoints
- **Main endpoint**: `POST /run`
  - Accepts a JSON payload with a task
  - Returns the planned, executed, and verified results

---

## Testing the API

### Using curl
Send a POST request to the `/run` endpoint with a JSON task:

```bash
curl -X POST http://127.0.0.1:8000/run \
  -H "Content-Type: application/json" \
  -d '{"task": "Get top AI GitHub repos, latest AI news, and a motivational quote"}'
```

### Complete Test Case Example

**Request**:
```bash
curl -X POST http://127.0.0.1:8000/run \
  -H "Content-Type: application/json" \
  -d '{
    "task": "Get top AI GitHub repos, latest AI news, and a motivational quote"
  }'
```

**What this test does**:
1. The Planner Agent analyzes the task and creates a plan with 3 steps:
   - Search GitHub for AI repositories
   - Get latest AI news
   - Fetch a motivational quote

2. The Executor Agent runs each step:
   - GitHubTool searches for "AI" repos and returns top 3
   - NewsTool fetches top 5 AI news articles
   - QuoteTool retrieves a random quote

3. The Verifier Agent validates and formats the results

**Expected Response Structure**:
```json
{
  "task": "Get top AI GitHub repos, latest AI news, and a motivational quote",
  "plan": {
    "steps": [
      {
        "tool": "GitHubTool",
        "action": "search_repositories",
        "params": {"query": "AI"}
      },
      {
        "tool": "NewsTool",
        "action": "get_latest_news",
        "params": {"query": "AI"}
      },
      {
        "tool": "QuoteTool",
        "action": "get_random_quote",
        "params": {}
      }
    ]
  },
  "result": {
    "verified_result": {
      "results": [
        {
          "tool": "GitHubTool",
          "action": "search_repositories",
          "output": [
            {
              "name": "openai/gpt-4",
              "stars": 150000,
              "description": "GPT-4 repository"
            }
          ]
        },
        {
          "tool": "NewsTool",
          "action": "get_latest_news",
          "output": [
            {
              "title": "Latest AI Advancements",
              "source": "TechCrunch"
            }
          ]
        },
        {
          "tool": "QuoteTool",
          "action": "get_random_quote",
          "output": {
            "quote": "The future is already here, it's just not evenly distributed.",
            "author": "William Gibson"
          }
        }
      ]
    }
  }
}
```

### Using Postman
1. Open Postman
2. Create a new POST request
3. URL: `http://127.0.0.1:8000/run`
4. Go to Body tab → Select "raw" → Select "JSON"
5. Paste the test JSON:
   ```json
   {
     "task": "Get top AI GitHub repos, latest AI news, and a motivational quote"
   }
   ```
6. Click Send

### Additional Test Cases

**Test Case 1: Find specific technology repositories**
```json
{
  "task": "Find the most popular Python machine learning repositories and get recent ML news"
}
```

**Test Case 2: Get inspired**
```json
{
  "task": "Give me a motivational quote for programming"
}
```

**Test Case 3: Comprehensive search**
```json
{
  "task": "Search for DevOps tools on GitHub, find latest DevOps news, and give me an inspiring quote"
}
```

---

## Connection Function

The connection to the OpenAI API is handled in the [llm/openai_client.py](llm/openai_client.py) file. 

### LLMClient Class
The `LLMClient` class:
1. **Initializes** the OpenAI client using the `OPENAI_API_KEY` environment variable
2. **Generates responses** using the `generate()` method
3. **Uses GPT-4o-mini model** for cost-effective processing with good quality
4. **Temperature**: Set to 0.2 for consistent, focused outputs

**How it works**:
```python
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ],
    temperature=0.2
)
```

The system ensures:
- Secure API key management through environment variables
- Structured prompts for consistent JSON output from the Planner
- Fallback error handling for invalid responses

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'openai'` | Run `pip install -r requirements.txt` |
| `OPENAI_API_KEY is missing` | Add your OpenAI API key to the `.env` file |
| `NEWS_API_KEY is missing` | Sign up at https://newsapi.org and add your key to `.env` |
| `Connection refused` | Ensure the server is running with `uvicorn main:app --reload` |
| `429 Rate limit error` | Wait a moment and retry, or add a GitHub token for better limits |

---

## Conclusion
This AI Operations Assistant is designed to streamline task execution by leveraging AI capabilities and external APIs. The modular design allows easy addition of new tools and agents. Ensure you have the necessary API keys and dependencies installed to run the application successfully.
