#!/usr/bin/env python3
"""Read an X (Twitter) post via the FxTwitter public API. Usage: xread.py <x-url>"""
import json, re, subprocess, sys

def main():
    if len(sys.argv) < 2:
        print("usage: xread.py <x-url>"); return 1
    url = sys.argv[1]
    m = re.search(r"(?:x\.com|twitter\.com)/([^/]+)/status/(\d+)", url)
    if not m:
        print("not an X status url"); return 1
    user, sid = m.group(1), m.group(2)
    api = f"https://api.fxtwitter.com/{user}/status/{sid}"
    out = subprocess.run(["curl", "-s", "-m", "20", api], capture_output=True, text=True)
    try:
        d = json.loads(out.stdout)
    except Exception:
        print("fetch failed"); return 1
    t = d.get("tweet") or {}
    if not t:
        print("no tweet data:", d.get("message")); return 1
    a = t.get("author") or {}
    print(f"作者: {a.get('name')} (@{a.get('screen_name')})")
    print(f"时间: {t.get('created_at')}")
    print(f"正文: {t.get('text')}")
    media = t.get("media") or {}
    for kind in ("photos", "videos"):
        for item in media.get(kind) or []:
            print(f"{kind[:-1]}: {item.get('url')}")
    q = t.get("quote")
    if q:
        qa = q.get("author") or {}
        print(f"引用: @{qa.get('screen_name')}: {q.get('text')}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
