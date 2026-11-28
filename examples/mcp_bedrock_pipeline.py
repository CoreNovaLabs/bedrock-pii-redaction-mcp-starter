"""Reference VPC pipeline: sanitize document/prompt via CoreNova MCP before calling Amazon Bedrock."""
import json
import os
import urllib.request

MCP_URL = os.getenv("CORENOVA_MCP_URL", "http://corenova-ai-guard-mcp:8080/mcp")


def call_mcp(tool_name: str, arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    out = call_mcp(
        "guard_llm_payload",
        {"text": "Summarize Q4 contract for alice@acme.com with AWS key AKIAIOSFODNN7EXAMPLE"},
    )
    print(json.dumps(out, indent=2))
