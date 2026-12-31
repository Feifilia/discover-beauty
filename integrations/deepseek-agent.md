# DeepSeek API Agent Integration

This guide explains how to run Discover Beauty with a custom Agent powered by the DeepSeek API.

## Compatibility model

Discover Beauty is an Agent Skill package, not a model-specific API plugin. A DeepSeek-powered Agent can use it when the host application:

1. Loads the Skill instructions from `SKILL.md`.
2. Makes the referenced product, editorial, science, and wonder-library files available to the model (or selectively retrieves the relevant sections).
3. Supplies the current local date and timezone.
4. Executes model-requested tools in application code and returns their results to the model.
5. Optionally provides web search and image retrieval, with source and rights metadata.

The DeepSeek model does not read a GitHub repository by itself, execute local files, or run function calls. The Agent host is responsible for these operations.

## DeepSeek API settings

The official API supports OpenAI-compatible Chat Completions:

- Base URL: `https://api.deepseek.com`
- API key: set `DEEPSEEK_API_KEY` as an environment variable.
- Model: use a currently supported model from DeepSeek's model documentation (for example, `deepseek-flash` or `deepseek-v4-pro`).
- Endpoint: `/chat/completions`

Official references:
- [Your First API Call](https://api-docs.deepseek.com/)
- [Tool Calls](https://api-docs.deepseek.com/guides/tool_calls/)
- [Chat Completions API](https://api-docs.deepseek.com/api/create-chat-completion/)
- [Web Tools](https://api-docs.deepseek.com/guides/web_tools/)

## Recommended Agent architecture

```text
User
  |
  v
Discover Beauty Agent Host
  |-- Load SKILL.md
  |-- Load PRODUCT.md and editorial/science rules
  |-- Retrieve selected wonder entries from daily/ and references/
  |-- Add local date and timezone
  |-- Register safe tools (date, content lookup, web search)
  |
  v
DeepSeek API
  |-- Respond with Morning Letter
  |-- Or request a tool call
  |
  v
Agent Host executes the requested tool
  |-- Validate tool name and arguments
  |-- Run only allow-listed functions
  |-- Return tool result to DeepSeek
  |
  v
Final Morning Letter + source links
```

## Minimal Python example

Install the OpenAI-compatible SDK:

```bash
pip install openai
export DEEPSEEK_API_KEY="your-api-key"
```

The following is a minimal proof of integration. It assumes the complete Discover Beauty repository is present locally. It loads the core instructions and a small selection of reference material. For production, replace the simple file reads with a content index and retrieve only the relevant entries.

```python
import os
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from openai import OpenAI

ROOT = Path("discover-beauty")

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

def read_text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")

def get_local_date(timezone: str) -> dict:
    now = datetime.now(ZoneInfo(timezone))
    return {
        "date": now.date().isoformat(),
        "weekday": now.strftime("%A"),
        "timezone": timezone,
    }

def get_wonder_entry(entry_id: str) -> str:
    # Allow-list paths rather than accepting arbitrary filesystem paths.
    allowed = {
        "001": "daily/001-nacreous-clouds.md",
    }
    if entry_id not in allowed:
        return "Entry not found. Do not invent an entry."
    return read_text(allowed[entry_id])

system_prompt = "\n\n".join([
    read_text("SKILL.md"),
    read_text("PRODUCT.md"),
    read_text("references/morning-letter.md"),
    read_text("references/science-accuracy.md"),
    read_text("references/writing-principles.md"),
])

timezone = os.getenv("USER_TIMEZONE", "Asia/Shanghai")
today = get_local_date(timezone)

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_local_date",
            "description": "Get the current date and weekday in the user's IANA timezone.",
            "parameters": {
                "type": "object",
                "properties": {
                    "timezone": {"type": "string"}
                },
                "required": ["timezone"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_wonder_entry",
            "description": "Retrieve an existing Discover Beauty wonder entry by ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "entry_id": {"type": "string"}
                },
                "required": ["entry_id"],
                "additionalProperties": False
            }
        }
    }
]

messages = [
    {"role": "system", "content": system_prompt},
    {
        "role": "user",
        "content": (
            f"Today's local date is {today['date']} ({today['weekday']}); "
            f"timezone: {timezone}.\n"
            "Give me today's little wonder. Follow the Discover Beauty "
            "Morning Letter format. Do not claim a schedule was created. "
            "Use only supported facts and clearly label uncertainty."
        )
    }
]

# The host executes only explicitly allow-listed tools.
tool_handlers = {
    "get_local_date": get_local_date,
    "get_wonder_entry": get_wonder_entry,
}

while True:
    response = client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL", "deepseek-flash"),
        messages=messages,
        tools=tools,
        tool_choice="auto",
        # Disable thinking for this minimal example. If using thinking mode,
        # preserve and replay reasoning_content exactly as required by DeepSeek.
    )
    message = response.choices[0].message
    messages.append(message.model_dump(exclude_none=True))

    if not message.tool_calls:
        print(message.content)
        break

    for call in message.tool_calls:
        name = call.function.name
        if name not in tool_handlers:
            result = {"error": "Tool is not allow-listed."}
        else:
            import json
            args = json.loads(call.function.arguments)
            try:
                result = tool_handlers[name](**args)
            except Exception as exc:
                result = {"error": str(exc)}

        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": str(result),
        })
```

## Important implementation notes

- **Content retrieval:** The example loads a small number of files. A production host should retrieve the selected daily wonder and its source metadata, not blindly send the entire repository on every request.
- **Tool execution:** Function calling is not execution. Validate arguments and dispatch only to allow-listed local functions.
- **Web verification:** Before describing a time-sensitive phenomenon, use a real search/retrieval provider and return source URLs, publisher names, and access dates. DeepSeek's server-side web tools are available in supported API modes; alternatively, the host can execute its own search tools.
- **Thinking mode:** DeepSeek documents special handling for `reasoning_content` when tools are used in thinking mode. Preserve the returned reasoning field in subsequent requests as required by the current API documentation. The minimal example intentionally uses the non-thinking path.
- **Images:** Text generation does not automatically provide a licensed documentary photograph. The host must retrieve a permitted image and preserve photographer, source, license, and AI-generation metadata.
- **Timezone:** Ask the user or obtain the timezone from host settings. Do not assume the server's timezone is the user's timezone.
- **Scheduling:** The host application must own scheduling and delivery. The DeepSeek API and this Skill do not create a recurring job by themselves.
- **Secrets:** Never place API keys in prompts, repository files, client-side code, logs, or screenshots.

## Acceptance checklist

- [ ] Host can load `SKILL.md` and required references.
- [ ] Host passes the user's local date and IANA timezone.
- [ ] DeepSeek can produce the Morning Letter without tool calls.
- [ ] DeepSeek can request an allow-listed content lookup and consume the result.
- [ ] Sources and uncertainty labels are preserved.
- [ ] No unsupported schedule, image, or community capability is claimed.
- [ ] API key is stored securely outside the repository.
- [ ] Any scheduled delivery is configured and tested by the host, not inferred from the Skill.

## Compatibility statement

Discover Beauty can be integrated with a DeepSeek API-powered Agent when its host implements the loading, retrieval, and tool-execution responsibilities described above. This guide is an integration recipe, not a claim that the Skill has already been tested in a specific DeepSeek Agent application.
