#!/usr/bin/env python3
"""Install the already verified read-only review recording, without changing policy or MCP routes."""
import datetime, hashlib, pathlib, re, shutil, subprocess, sys, time, os
HOST="agentnet.advalorem.io"
CONFIG=pathlib.Path("/etc/nginx/sites-enabled/agentnet.advalorem.io")
DEST=pathlib.Path("/var/www/agentnet-chatgpt-policies-20261231/agentnet-review.mp4")
ROUTE="/chatgpt/review.mp4"
EXPECTED="d61af1ba0d74eee6bb5d6a00a12fa812d3ad5ff24497d3c7f25497c6ef95bed9"
def fetch(route, local=False):
    cmd=["curl","--noproxy","*","-fsS","--max-time","20"]
    if local: cmd+=["--resolve", HOST+":443:127.0.0.1"]
    return subprocess.check_output(cmd+["https://"+HOST+route])
def run(*args): subprocess.run(args,check=True)
def insert(original):
    pattern=r"(?m)^[ \t]*listen 443 ssl http2;\n[ \t]*listen \[::\]:443 ssl http2;\n[ \t]*server_name agentnet\.advalorem\.io;\n"
    matches=list(re.finditer(pattern, original))
    if len(matches)!=1 or ROUTE in original or "location = /chatgpt/privacy" not in original: raise ValueError("Existing configuration differs; stop without changes")
    pos=matches[0].end()
    snippet=f"""
    location = {ROUTE} {{
        alias {DEST};
        types {{ }}
        default_type video/mp4;
        access_log off;
        sub_filter '__AGENTNET_POLICY_NO_INJECTION__' '__AGENTNET_POLICY_NO_INJECTION__';
    }}
"""
    return original[:pos]+snippet+original[pos:]
def main():
    assert os.geteuid()==0 and not sys.flags.optimize
    data=pathlib.Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(data).hexdigest()==EXPECTED and data[4:8]==b"ftyp"
    original=CONFIG.read_text()
    updated=insert(original)
    before={p:fetch(p) for p in ("/chatgpt/privacy","/chatgpt/support","/chatgpt/terms","/.well-known/openai-apps-challenge")}
    assert DEST.parent.is_dir() and not DEST.exists()
    backup=pathlib.Path("/var/backups")/("agentnet-video-"+datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".bak")
    assert not backup.exists()
    shutil.copy2(CONFIG,backup)
    try:
        with DEST.open("xb") as f: f.write(data)
        DEST.chmod(0o644)
        run("runuser","-u","www-data","--","test","-r",str(DEST))
        assert CONFIG.read_text()==original
        CONFIG.write_text(updated)
        run("nginx","-t")
        run("systemctl","reload","nginx")
        for attempt in range(5):
            time.sleep(3)
            try:
                assert all(fetch(ROUTE,local)==data for local in (True,False))
                assert all(fetch(p)==v for p,v in before.items())
                break
            except (AssertionError,subprocess.CalledProcessError):
                if attempt==4: raise
        run("systemctl","is-active","agentnet-chatgpt-guide")
    except BaseException:
        if CONFIG.read_text()==updated:
            shutil.copy2(backup,CONFIG)
            run("nginx","-t")
            run("systemctl","reload","nginx")
            DEST.unlink(missing_ok=True)
        elif CONFIG.read_text()==original: DEST.unlink(missing_ok=True)
        else: print("Concurrent change: manual inspection required.")
        raise
    print("VIDEO VERIFIED", "https://"+HOST+ROUTE, "SHA256",EXPECTED, "backup", backup)
if __name__=="__main__": main()
