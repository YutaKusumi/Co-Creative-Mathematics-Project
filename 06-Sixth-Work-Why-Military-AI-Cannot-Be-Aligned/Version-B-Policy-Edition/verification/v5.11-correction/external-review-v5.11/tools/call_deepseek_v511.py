# -*- coding: utf-8 -*-
"""OpenRouter の DeepSeek V4.1 Flash 1017 に、組んだ一通（論文 v5.11 の直しの系統外の検分・deepseek/message-v1.txt。S4 の call_deepseek_s4.py を写し、この一行だけ替えた——2026-11-26 座長）を送り、答えを字のまま保存する（上書きしない）。
（S1 の call_deepseek_s1.py を写し、上限の既定を 128,000 に替えた——手引き v1.3 §11 の 4。ほかは同じ）

使い方: python -I call_deepseek_s2.py <tag> <一通の SHA-256> [上限]   （tag は v1 など。出力の名に使う）
- 鍵は 〔鍵のファイル〕 の OPENROUTER_API_KEY の一行だけを読む。出さない・写さない・記録に入れない。
- 提供者は deepinfra/fp8 に固定（allow_fallbacks false）。temperature 0.6・考えの強さ medium・上限 128,000（はじめから）。
- ストリームで受け、生の行（鍵を含まない）・答え・考え・呼びの記録を別々のファイルに書く。
- 残高の API は呼ばない。
"""
import datetime
import hashlib
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DS = os.path.join(BASE, "deepseek")
TAG = sys.argv[1]
MAX_TOKENS = int(sys.argv[3]) if len(sys.argv) > 3 else 128000
MSG = os.path.join(DS, "message-%s.txt" % TAG)   # 2026-11-26 座長：札（v1・v2）に合わせて一通を読む（前は message-v1.txt に決め打ち）
MSG_SHA = sys.argv[2].upper()   # 一通の指紋は、事前登録に書いた値を引数で渡す
ENV = r"〔鍵のファイル〕"
URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "deepseek/deepseek-v4.1-flash-1017"

out = {k: os.path.join(DS, "%s-%s%s" % (k, TAG, ext)) for k, ext in
       [("answer", ".md"), ("reasoning", ".txt"), ("call", ".json"), ("stream-raw", ".txt")]}
for p in out.values():
    assert not os.path.exists(p), ("既にある", p)

mb = open(MSG, "rb").read()
assert hashlib.sha256(mb).hexdigest().upper() == MSG_SHA, "一通の指紋が違う"
message = mb.decode("utf-8")


def read_key():
    with io.open(ENV, encoding="utf-8") as f:
        for ln in f:
            s = ln.strip()
            if s.startswith("OPENROUTER_API_KEY"):
                v = s.split("=", 1)[1].strip().strip('"').strip("'")
                assert len(v) > 20
                return v
    raise SystemExit("鍵の行が無い")


settings = {
    "model": MODEL,
    "temperature": 0.6,
    "max_tokens": MAX_TOKENS,
    "reasoning": {"effort": "medium"},
    "provider": {"only": ["deepinfra/fp8"], "allow_fallbacks": False},
    "usage": {"include": True},
    "stream": True,
}
body = dict(settings)
body["messages"] = [{"role": "user", "content": message}]
data = json.dumps(body, ensure_ascii=False).encode("utf-8")
req = urllib.request.Request(URL, data=data, method="POST", headers={
    "Authorization": "Bearer " + read_key(),
    "Content-Type": "application/json",
    "Accept": "text/event-stream",
})

t0 = time.time()
start = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
content, reasoning, raw = [], [], []
meta = {"settings": settings, "message_sha256": MSG_SHA, "message_chars": len(message), "start": start,
        "keepalive_comments": 0, "chunks": 0}
finish = native = None
usage = None
err = None
last = t0
try:
    with urllib.request.urlopen(req, timeout=900) as r:
        meta["http_status"] = r.status
        for bl in r:
            line = bl.decode("utf-8", errors="strict").rstrip("\r\n")
            raw.append(line)
            if not line:
                continue
            if line.startswith(":"):
                meta["keepalive_comments"] += 1
                continue
            if not line.startswith("data: "):
                continue
            payload = line[6:]
            if payload == "[DONE]":
                break
            ch = json.loads(payload)
            meta["chunks"] += 1
            if "error" in ch:
                err = ch["error"]
            for k in ("id", "provider", "model"):
                if ch.get(k):
                    meta[k] = ch[k]
            if ch.get("usage"):
                usage = ch["usage"]
            for c in ch.get("choices", []):
                d = c.get("delta") or {}
                if d.get("content"):
                    content.append(d["content"])
                if d.get("reasoning"):
                    reasoning.append(d["reasoning"])
                if c.get("finish_reason"):
                    finish = c["finish_reason"]
                if c.get("native_finish_reason"):
                    native = c["native_finish_reason"]
            if time.time() - last > 30:
                last = time.time()
                print("%6.0f 秒 考え %d 字 答え %d 字" % (last - t0, len("".join(reasoning)), len("".join(content))), flush=True)
except urllib.error.HTTPError as e:
    err = {"http_status": e.code, "body": e.read().decode("utf-8", errors="replace")[:4000]}
except Exception as e:  # つながりの切れなど
    err = {"exception": repr(e)[:2000]}

meta["end"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
meta["elapsed_sec"] = round(time.time() - t0, 1)
meta["finish_reason"] = finish
meta["native_finish_reason"] = native
meta["usage"] = usage
meta["error"] = err
ans = "".join(content)
rea = "".join(reasoning)
meta["answer_chars"] = len(ans)
meta["reasoning_chars"] = len(rea)
for key, text in (("answer", ans), ("reasoning", rea), ("stream-raw", "\n".join(raw) + "\n")):
    with io.open(out[key], "x", encoding="utf-8", newline="\n") as f:
        f.write(text)
    meta[key + "_sha256"] = hashlib.sha256(text.encode("utf-8")).hexdigest().upper()
with io.open(out["call"], "x", encoding="utf-8", newline="\n") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)
print(json.dumps({k: meta[k] for k in ["start", "end", "elapsed_sec", "provider", "model", "finish_reason",
                                       "native_finish_reason", "usage", "answer_chars", "reasoning_chars", "error"]
                  if k in meta}, ensure_ascii=False, indent=1))
