#!/usr/bin/env python3
"""Publish the reviewed guide policies and actual protocol video, not the MCP runtime.
Run as root on the AgentNet EC2 host after confirming retention/contact.
No changes to payment, commercial routes, verification tokens or other virtual hosts.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import time
import zipfile

HOST = "agentnet.advalorem.io"
CFG = pathlib.Path("/etc/nginx/sites-enabled/agentnet.advalorem.io")
APP = pathlib.Path("/opt/agentnet-chatgpt-guide")
BASE = APP / "public" / "review-20261231"
ARCHIVE_HASH = "d9ce343f0e33b1c94a71fac634b9769c72fa7f712ddb3dd0348c53bcb559df47"
NAMES = {"privacy": "privacy.html", "support": "support.html", "terms": "terms.html",
         "review.mp4": "review.mp4"}
PATTERN = (r"(?m)^[ \t]*listen 443 ssl http2;\n"
           r"[ \t]*listen \[::\]:443 ssl http2;\n"
           r"[ \t]*server_name agentnet\.advalorem\.io;\n")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def prepare(pages, archive=None, retention_days=None):
    output = {}
    for key in ("privacy","support","terms"):
        body = (pages / (key+".html")).read_text(encoding="utf-8")
        assert "__VERIFIED_" not in body
        output[NAMES[key]] = body.encode()
    if archive is None:
        return output
    assert sha(archive.read_bytes()) == ARCHIVE_HASH, "recording archive hash differs"
    with zipfile.ZipFile(archive) as z:
        mp4 = [n for n in z.namelist() if pathlib.PurePosixPath(n).name=="agentnet-review.mp4"]
        traces = [n for n in z.namelist() if pathlib.PurePosixPath(n).name=="agentnet-review.json"]
        assert len(mp4)==len(traces)==1
        assert z.getinfo(mp4[0]).file_size < 10000000
        assert z.getinfo(traces[0]).file_size < 100000
        trace = json.loads(z.read(traces[0]))
        assert trace["classification"]=="LIVE_MCP_PROTOCOL_READ_ONLY"
        assert trace["url"]==f"https://{HOST}/chatgpt/mcp"
        assert trace["payment_tested"] is False and trace["chatgpt_ui_tested"] is False
        assert len(trace["cases"]) == 9
        assert [r["result"].get("isError",False) for r in trace["cases"][-3:]] == [True]*3
        data = z.read(mp4[0])
        assert data[4:8] == b"ftyp"
        output["review.mp4"] = data
    return output

def nginx_text(original, names=NAMES, base=BASE):
    matches = list(re.finditer(PATTERN, original))
    assert len(matches)==1, "unexpected AgentNet TLS configuration"
    assert "/chatgpt/mcp" in original and "/.well-known/openai-apps-challenge" in original
    snippet = ""
    for route, filename in names.items():
        path = "/chatgpt/" + route
        assert path not in original, f"existing route: {path}"
        content = "video/mp4" if route.endswith(".mp4") else "text/html"
        snippet += f"\n    location = {path} {{\n        alias {base / filename};\n        types {{ }}\n        default_type {content};\n        access_log off;\n        expires -1;\n        sub_filter '__AGENTNET_POLICY_NO_INJECTION__' '__AGENTNET_POLICY_NO_INJECTION__';\n    }}\n"
    pos = matches[0].end()
    return original[:pos]+snippet+original[pos:]

def run(*args):
    subprocess.run(args, check=True)

def fetch(path, local=False):
    cmd = ["curl","--noproxy","*","-fsS","--max-time","20"]
    if local:
        cmd += ["--resolve",f"{HOST}:443:127.0.0.1"]
    return subprocess.check_output(cmd+[f"https://{HOST}{path}"])

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pages",type=pathlib.Path,required=True)
    p.add_argument("--archive",type=pathlib.Path)
    p.add_argument("--policies-only",action="store_true")
    p.add_argument("--confirm-log-configuration",action="store_true")
    p.add_argument("--confirm-publisher-and-support",action="store_true")
    p.add_argument("--check-only",action="store_true")
    a = p.parse_args()
    assert a.confirm_log_configuration, "owner confirms the published routine log configuration"
    assert a.policies_only == (a.archive is None), "choose --policies-only or provide a recording archive"
    assert a.confirm_publisher_and_support, "owner must verify publisher and monitored support address"
    output = prepare(a.pages, a.archive)
    names = {k:v for k,v in NAMES.items() if v in output}
    base = pathlib.Path("/var/www/agentnet-chatgpt-policies-20261231") if a.policies_only else BASE
    print("Prepared files:", {k:sha(v) for k,v in output.items()},flush=True)
    if a.check_only:
        print("CHECK ONLY: selected page and recording files validated; no deployment.")
        return
    assert os.geteuid()==0
    assert not os.environ.get("PYTHONOPTIMIZE"), "do not disable assertions"
    assert APP.is_dir() and CFG.is_file() and not base.exists()
    assert (APP / ".venv/bin/python").is_file() and (APP / "connectors/test_http.py").is_file()
    run("systemctl","is-active","agentnet-chatgpt-guide")
    original = CFG.read_text()
    updated = nginx_text(original, names, base)
    challenge = fetch("/.well-known/openai-apps-challenge")
    assert challenge and len(challenge)<512 and b"<" not in challenge
    backup = pathlib.Path("/var/backups") / ("agentnet-review-"+dt.datetime.now().strftime("%Y%m%d-%H%M%S")+".bak")
    assert not backup.exists()
    shutil.copy2(CFG,backup)
    assert CFG.read_text()==original, "concurrent configuration change"
    base.mkdir(mode=0o755,parents=True)
    for name,data in output.items():
        f=base/name
        f.write_bytes(data)
        f.chmod(0o644)
    try:
        for name in output:
            run("runuser","-u","www-data","--","test","-r",str(base/name))
        assert CFG.read_text()==original
        CFG.write_text(updated)
        run("nginx","-t")
        run("systemctl","reload","nginx")
        for attempt in range(1,6):
            time.sleep(3)
            try:
                for route, filename in names.items():
                    for local in (True, False):
                        actual = fetch("/chatgpt/"+route,local)
                        if actual != output[filename]:
                            title = re.search(rb"<title[^>]*>(.*?)</title>", actual, re.I|re.S)
                            print(f"Readback mismatch route={route} local={local} expected_bytes={len(output[filename])} actual_bytes={len(actual)} sha256={sha(actual)} title={title.group(1)[:120] if title else None}",flush=True)
                            raise AssertionError(route)
                assert fetch("/.well-known/openai-apps-challenge")==challenge
                break
            except (AssertionError, subprocess.CalledProcessError):
                if attempt==5:
                    raise
        run("systemctl","is-active","agentnet-chatgpt-guide")
        run(str(APP / ".venv/bin/python"), "-c",
            "import asyncio,sys;sys.path.insert(0," + repr(str(APP / "connectors")) + ");from test_http import run;asyncio.run(run(" + repr("https://agentnet.advalorem.io/chatgpt/mcp") + "))")
    except BaseException:
        if CFG.read_text()==updated:
            shutil.copy2(backup,CFG)
            run("nginx","-t")
            run("systemctl","reload","nginx")
            shutil.rmtree(base)
            print("Rolled back AgentNet review routes")
        else:
            print("Concurrent change; preserve files and inspect manually")
        raise
    print("PUBLIC REVIEW MATERIALS VERIFIED")
    for route in names:
        print(f"https://{HOST}/chatgpt/{route}")
    print("Backup:",backup)

if __name__=="__main__":
    main()
