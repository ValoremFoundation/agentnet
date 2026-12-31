"""Local tests; no live calls, deployment, or filesystem outside temp dir."""
import hashlib
import json
import pathlib
import tempfile
import zipfile
from unittest.mock import patch
import publish_review_materials as pub

cfg = """server {
    listen 80;
    server_name agentnet.advalorem.io;
    return 301 https://$host$request_uri;
}
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name agentnet.advalorem.io;
    location = /chatgpt/mcp { proxy_pass http://127.0.0.1:8765/mcp; }
    location = /.well-known/openai-apps-challenge { return 200 "fixture"; }
}
"""
patched = pub.nginx_text(cfg)
assert patched.count("location = /chatgpt/")==5
assert patched.count("sub_filter '__AGENTNET_POLICY_NO_INJECTION__' '__AGENTNET_POLICY_NO_INJECTION__';")==4
assert "add_header Cache-Control" not in patched
assert patched.count("location = /.well-known/openai-apps-challenge")==1
assert all(f"location = /chatgpt/{r}" in patched for r in pub.NAMES)
for bad in (patched,cfg.replace("443 ssl http2","444 ssl http2"),cfg.replace("/chatgpt/mcp","/mcp")):
    try:
        pub.nginx_text(bad)
    except AssertionError:
        pass
    else:
        raise AssertionError("must reject unsafe configuration")
with tempfile.TemporaryDirectory() as d:
    d=pathlib.Path(d)
    z=d/"demo.zip"
    trace={"classification":"LIVE_MCP_PROTOCOL_READ_ONLY","url":"https://agentnet.advalorem.io/chatgpt/mcp",
           "payment_tested":False,"chatgpt_ui_tested":False,
           "cases":[{"result":{}}]*6+[{"result":{"isError":True}}]*3}
    with zipfile.ZipFile(z,"w") as f:
        f.writestr("agentnet-review.json",json.dumps(trace))
        f.writestr("agentnet-review.mp4",b"\0\0\0\0ftypfixture")
    pages=pathlib.Path(__file__).with_name("review-pages")
    with patch.object(pub,"ARCHIVE_HASH",hashlib.sha256(z.read_bytes()).hexdigest()):
        result=pub.prepare(pages,z,14)
        assert set(result)==set(pub.NAMES.values())
        assert b"14 rotated files" in result["privacy.html"]
        assert b"seven-day retention limit" in result["privacy.html"]
        assert b"__VERIFIED_" not in result["privacy.html"]
    policy_only=pub.prepare(pages)
    assert set(policy_only)=={"privacy.html","support.html","terms.html"}
    assert "/chatgpt/review.mp4" not in pub.nginx_text(cfg,{k:v for k,v in pub.NAMES.items() if v in policy_only})
    try:
        pub.prepare(pages,z,14)
    except AssertionError:
        pass
    else:
        raise AssertionError("must reject different archive")
assert 'for route, filename in names.items():' in pathlib.Path(pub.__file__).read_text().split('for attempt in range')[1]
print("PASS static publication route isolation, preparation and unsafe-input rejection")
