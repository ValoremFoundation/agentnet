"""Run the AgentNet sourcing example over local MCP stdio."""
import json
from pathlib import Path
import subprocess
import sys

example = {
    "offer": "rfq-brief",
    "need": "50-ton mobile crane with operator for one day on Thursday. Itemize transport and insurance. Include quote expiry.",
    "location": "Laredo, Texas",
    "deadline": "Tuesday at noon Central time",
}
requests = [
    {"id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18",
     "capabilities": {}, "clientInfo": {"name": "agentnet-demo", "version": "1.0"}}},
    {"method": "notifications/initialized"},
    {"id": 2, "method": "tools/call", "params": {"name": "prepare_request", "arguments": example}},
]
with subprocess.Popen([sys.executable, str(Path(__file__).parent / "pilots/server.py")],
                      stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as server:
    for msg in requests:
        print(json.dumps({"jsonrpc": "2.0", **msg}), file=server.stdin, flush=True)
        if "id" in msg:
            response = json.loads(server.stdout.readline())
            if response.get("id") != msg["id"] or "error" in response:
                raise RuntimeError("Unexpected pilot response")
    draft = json.loads(response["result"]["content"][0]["text"])
    if draft["paid"] or draft["submitted"]:
        raise RuntimeError("Expected a local draft")
    print(draft["draft"])
    print(f"Proposed fee: ${draft['proposed_usd_cents']/100:.2f} | Draft only | No payment")
