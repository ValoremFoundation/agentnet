#!/usr/bin/env python3
"""Record real read-only MCP requests/responses as an annotated MP4.
No ChatGPT UI is simulated; no checkout, credentials or user data are sent.
"""
import argparse
import datetime as dt
import json
import pathlib
import shutil
import subprocess
import tempfile
import textwrap
import urllib.request

URL = "https://agentnet.advalorem.io/chatgpt/mcp"
TOOLS = {"agentnet.discover", "agentnet.describe"}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise RuntimeError("unexpected redirect")

def collect():
    opener = urllib.request.build_opener(NoRedirect())
    headers = {"Accept": "application/json, text/event-stream",
               "Content-Type": "application/json"}
    serial = 0
    def rpc(method, params=None, notification=False):
        nonlocal serial
        serial += 1
        payload = {"jsonrpc":"2.0","method":method}
        if not notification:
            payload["id"] = serial
        if params is not None:
            payload["params"] = params
        request = urllib.request.Request(URL, json.dumps(payload).encode(), headers=headers, method="POST")
        with opener.open(request, timeout=15) as response:
            raw = response.read(65537)
            if len(raw) > 65536:
                raise ValueError("oversized response")
            session = response.headers.get("Mcp-Session-Id")
            if session:
                headers["Mcp-Session-Id"] = session
        if notification:
            return None
        result = json.loads(raw)
        assert result["id"] == serial and "error" not in result, "RPC failure"
        return result["result"]
    init = rpc("initialize", {"protocolVersion":"2025-03-26","capabilities":{},
                              "clientInfo":{"name":"AgentNet review trace","version":"1"}})
    assert init["serverInfo"]["name"] == "AgentNet Service Guide"
    headers["MCP-Protocol-Version"] = init["protocolVersion"]
    rpc("notifications/initialized", notification=True)
    tools = rpc("tools/list")["tools"]
    assert {tool["name"] for tool in tools} == TOOLS
    for tool in tools:
        assert tool["annotations"]["readOnlyHint"] is True
        assert tool["annotations"]["destructiveHint"] is False
    cases = [
        ("Find invoice-related services", "agentnet.discover", {"query":"invoice"}, False,
         lambda x: any(r["id"] == "document_extract" for r in x)),
        ("Read document extraction fields", "agentnet.describe", {"offer":"document_extract"}, False,
         lambda x: x["id"] == "document_extract" and x["fields"] == ["reference","date","issuer","total","currency"]),
        ("Find supplier capabilities", "agentnet.discover", {"query":"supplier"}, False,
         lambda x: 0 < len(x) <= 5 and all(set(r) <= {"id","family","status","fields"} for r in x)),
        ("Check a planned operation", "agentnet.describe", {"offer":"supplier_availability"}, False,
         lambda x: x["id"] == "supplier_availability" and x["status"] == "Planned"),
        ("Handle a search with no matches", "agentnet.discover", {"query":"zz-nonexistent-4471"}, False,
         lambda x: x == []),
        ("Refuse an unsupported checkout", "agentnet.checkout", {"offer":"document_extract"}, True, None),
        ("Reject a synthetic extra document field", "agentnet.describe",
         {"offer":"document_extract","file":"SYNTHETIC_TEST_ONLY"}, True, None),
        ("Reject an unknown operation", "agentnet.describe", {"offer":"zz-nonexistent-4471"}, True, None)
    ]
    trace = [{"title":"Connected to the public MCP","request":"initialize / tools/list",
              "result":{"server":init["serverInfo"],"protocol":init["protocolVersion"],
                        "tools":[{"name":t["name"],"annotations":t["annotations"]} for t in tools]}}]
    for title,name,args,negative,verify in cases:
        result = rpc("tools/call", {"name":name,"arguments":args})
        assert bool(result.get("isError")) == negative, title
        data = result.get("content",[])
        assert data and all(c["type"]=="text" for c in data)
        if negative:
            value = {"isError":True, "message":data[0]["text"]}
        else:
            value = json.loads(data[0]["text"])
            assert verify(value), title
            rows = value if isinstance(value,list) else [value]
            assert all(set(r) <= {"id","family","status","fields"} for r in rows), title
        trace.append({"title":title,"request":json.dumps({"name":name,"arguments":args}),
                      "result":value})
    return {"observed_at":dt.datetime.now(dt.timezone.utc).isoformat(),
            "url":URL,"classification":"LIVE_MCP_PROTOCOL_READ_ONLY",
            "chatgpt_ui_tested":False,"payment_tested":False,"cases":trace}

def render(trace, output):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("ffmpeg and ffprobe are required; no packages installed automatically")
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="agentnet-review-") as tmp:
        tmp = pathlib.Path(tmp)
        clips = []
        for i, row in enumerate(trace["cases"]):
            # Preserve exact values, format compactly for legible review.
            result = row["result"]
            rows = result if isinstance(result,list) else [result]
            pretty = "\n".join(json.dumps(r,ensure_ascii=False,separators=(", ",": ")) for r in rows) if rows else "[]"
            body = "\n".join([
                "AgentNet Service Guide  |  Actual MCP protocol responses",
                "READ-ONLY  /  " + trace["observed_at"][:19] + " UTC",
                trace["url"], "", row["title"], "",
                "REQUEST",
                *textwrap.wrap(row["request"], 76), "", "RESPONSE",
                *[line for r in pretty.splitlines() for line in textwrap.wrap(r,76)],
                "", "PASS  |  No service executed and no payment initiated."
            ])
            # Paginate long responses, never truncate evidence.
            lines = body.splitlines()
            pages = [lines[:]] if len(lines)<=24 else [lines[j:j+21] for j in range(0,len(lines),21)]
            for page_no, page in enumerate(pages):
                stem = f"frame{i:02d}-{page_no:02d}"
                (tmp/(stem+".txt")).write_text("\n".join(page), encoding="utf-8")
                clip = stem+".mp4"
                vf = "drawtext=font=monospace:textfile="+stem+".txt:expansion=none:fontsize=24:fontcolor=0xf4faf8:line_spacing=4:x=52:y=28"
                subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y",
                    "-f","lavfi","-i","color=c=0x0b1921:s=1280x720:r=25:d=9",
                    "-vf",vf,"-c:v","libx264","-crf","24","-preset","fast",
                    "-pix_fmt","yuv420p","-movflags","+faststart",clip],cwd=tmp,check=True)
                clips.append(clip)
        (tmp/"concat.txt").write_text("".join("file '"+c+"'\n" for c in clips))
        subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","1",
                        "-i","concat.txt","-c","copy","-movflags","+faststart",str(output)],cwd=tmp,check=True)
    subprocess.run(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_name,width,height",
                    "-of","json",str(output)],check=True)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output",type=pathlib.Path,default=pathlib.Path("agentnet-review.mp4"))
    a = p.parse_args()
    trace = collect()
    print(json.dumps({"classification":trace["classification"],"passed":len(trace["cases"])-1,
                      "observed_at":trace["observed_at"]}))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.with_suffix(".json").write_text(json.dumps(trace,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    render(trace,a.output)

if __name__ == "__main__":
    main()
