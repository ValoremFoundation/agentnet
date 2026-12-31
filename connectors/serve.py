"""Standalone, read-only MCP catalog projection. Never imports payment or fulfillment code."""
import json
import os
from pathlib import Path
from contextlib import asynccontextmanager
from mcp import types
from mcp.server import Server
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp.server.transport_security import TransportSecuritySettings
from starlette.applications import Starlette
from starlette.routing import Route
from starlette.responses import PlainTextResponse
from review import project

server = Server("AgentNet Service Guide", version="1.0.0")
tools = [types.Tool.model_validate(row) for row in json.loads(
    Path(__file__).with_name("tools.json").read_text(encoding="utf-8"))]

@server.list_tools()
async def list_tools():
    return tools

@server.call_tool(validate_input=False)
async def call_tool(name, arguments):
    try:
        result = project(name, arguments)
    except ValueError:
        raise ValueError("Unsupported service guide request. Use a public operation identifier or short search query.") from None
    return [types.TextContent(type="text", text=json.dumps(result, ensure_ascii=False))]

# Require an exact hostname. Reverse proxy must preserve the externally verified Host.
hosts = ["agentnet.advalorem.io", "127.0.0.1:*", "localhost:*"]
manager = StreamableHTTPSessionManager(
    app=server, json_response=True, stateless=True, max_request_body_size=16384,
    security_settings=TransportSecuritySettings(
        enable_dns_rebinding_protection=True, allowed_hosts=hosts,
        allowed_origins=["https://chatgpt.com","https://platform.openai.com","https://agentnet.advalorem.io"]
    ),
)
@asynccontextmanager
async def lifespan(app):
    async with manager.run():
        yield

class MCP:
    async def __call__(self, scope, receive, send):
        await manager.handle_request(scope, receive, send)

async def health(request):
    return PlainTextResponse("agentnet-service-guide 1.0.0\n")

app = Starlette(routes=[
    Route("/mcp", MCP(), methods=["POST","GET","DELETE"]),
    Route("/health", health, methods=["GET"])
], lifespan=lifespan, debug=False)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("AGENTNET_GUIDE_PORT","8765")),
                access_log=False, log_level="warning")
