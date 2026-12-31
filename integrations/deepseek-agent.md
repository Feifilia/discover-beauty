# DeepSeek API Agent Integration

Discover Beauty can run with a DeepSeek-powered Agent when the Agent host loads the Skill folder, supplies its reference files, and executes any requested tools.

## Recommended: OpenClaw

For users building a DeepSeek API Agent with OpenClaw, use the dedicated deployment guide:

**[OpenClaw + DeepSeek Deployment](openclaw-deepseek.md)**

OpenClaw has a documented DeepSeek provider, native Agent Skills loading, and a built-in scheduler. This is preferable to building a custom Python bridge or custom model-provider plugin.

## Generic Agent architecture

If you are building a different Agent host, it must implement these responsibilities:

1. Load `SKILL.md` and the relevant product, editorial, science, and wonder-library files.
2. Supply the user's current local date and IANA timezone.
3. Provide tools for approved content retrieval, web research, and image retrieval where required.
4. Execute model-requested tools in host code, with an allow-list and argument validation.
5. Preserve source URLs, publication/event dates, image provenance, license, and truth labels.
6. Own scheduling and message delivery. The model API and Skill do not create recurring jobs.

DeepSeek's API supports OpenAI-compatible chat completions and tool calls. A function call is a request from the model; the Agent host must execute the function and return its result.

Official references:
- [DeepSeek API quick start](https://api-docs.deepseek.com/)
- [DeepSeek tool calls](https://api-docs.deepseek.com/guides/tool_calls/)

## Compatibility statement

This guide does not claim that every DeepSeek-based Agent host has been tested. Compatibility depends on the host's implementation of Agent Skills loading, file access, tool execution, and scheduling. For OpenClaw, follow the dedicated deployment guide and complete its acceptance checklist.
