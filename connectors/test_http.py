"""Independent SDK streamable HTTP client, loopback only."""
import asyncio
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def run(url):
    async with streamablehttp_client(url) as (rd, wr, _):
        async with ClientSession(rd, wr) as client:
            init = await client.initialize()
            assert init.serverInfo.name == "AgentNet Service Guide"
            result = await client.list_tools()
            assert {x.name for x in result.tools} == {"agentnet.discover","agentnet.describe"}
            for tool in result.tools:
                assert tool.annotations.readOnlyHint and not tool.annotations.destructiveHint
            async def call(name, args, error=False):
                res = await client.call_tool(name, args)
                assert bool(res.isError) == error, res
                return None if error else json.loads(res.content[0].text)
            a = await call("agentnet.discover", {"query":"invoice"})
            assert any(x["id"] == "document_extract" for x in a)
            b = await call("agentnet.describe", {"offer":"document_extract"})
            assert "fields" in b and b["id"] == "document_extract"
            c = await call("agentnet.discover", {"query":"supplier"})
            assert len(c) == 5
            d = await call("agentnet.describe", {"offer":"supplier_availability"})
            assert d["status"] == "Planned"
            e = await call("agentnet.discover", {"query":"zz-nonexistent-4471"})
            assert e == []
            await call("agentnet.describe", {"offer":"unknown"}, True)
            await call("agentnet.describe", {"offer":"document_extract","file":"SENSITIVE_FAKE"}, True)
            await call("agentnet.checkout", {"offer":"document_extract"}, True)
            await call("agentnet.discover", {"query":"x"*101}, True)
            await call("agentnet.discover", {"query":""}, True)
    print("PASS initialize, list_tools, 5 positive cases, 5 safe refusals")

if __name__ == "__main__":
    os.environ["NO_PROXY"] = "127.0.0.1,localhost"
    for key in ("HTTP_PROXY","HTTPS_PROXY","ALL_PROXY","http_proxy","https_proxy","all_proxy"):
        os.environ.pop(key,None)
    with socket.socket() as s:
        s.bind(("127.0.0.1",0))
        port = s.getsockname()[1]
    url = f"http://127.0.0.1:{port}"
    proc = subprocess.Popen([sys.executable, str(Path(__file__).with_name("serve.py"))],
                            env={**os.environ,"AGENTNET_GUIDE_PORT":str(port)})
    try:
        for i in range(100):
            try:
                if httpx.get(url+"/health",timeout=.5).status_code == 200: break
            except httpx.HTTPError:
                pass
            time.sleep(.1)
        else:
            raise RuntimeError("Loopback test server unavailable")
        asyncio.run(run(url+"/mcp"))
        with httpx.Client() as c:
            h = {"Accept":"application/json, text/event-stream","Content-Type":"application/json"}
            payload = {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"probe","version":"1"}}}
            assert c.post(url+"/mcp",headers={**h,"Origin":"https://untrusted.invalid"},json=payload).status_code == 403
            assert c.post(url+"/mcp",headers={**h,"Host":"untrusted.invalid"},json=payload).status_code == 421
            assert c.post(url+"/mcp",headers=h,content=b"x"*17000).status_code == 413
        print("PASS rejected hostile Origin, Host and oversized request")
    finally:
        proc.terminate()
        proc.wait(timeout=10)
