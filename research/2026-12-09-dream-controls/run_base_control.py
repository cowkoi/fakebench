#!/usr/bin/env python3
"""Base-model control: one Qwen3.5-35B-A3B *base* continuation for every Opus 5 dream continuation's prompt
(same prompts, same multiplicity). Resumable; appends to out.jsonl."""
import json, os, sys, threading, urllib.request, concurrent.futures as cf

D = os.path.dirname(os.path.abspath(__file__))
items = json.load(open(f"{D}/prompts.json"))
out = f"{D}/out.jsonl"
done = set()
if os.path.exists(out):
    for l in open(out):
        try: done.add(json.loads(l)["i"])
        except Exception: pass
todo = [x for x in items if x["i"] not in done]
lock = threading.Lock()
print(f"{len(done)} done, {len(todo)} to go", flush=True)


def gen(x):
    body = {"model": "qwen-base", "prompt": x["prompt"] + "\n", "max_tokens": 700, "temperature": 1.0,
            "top_p": 1.0, "min_p": 0.05, "seed": 1000 + x["i"]}
    req = urllib.request.Request("http://127.0.0.1:8090/v1/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        j = json.load(r)
    rec = dict(x, text=j["choices"][0]["text"], finish=j["choices"][0].get("finish_reason"))
    with lock:
        with open(out, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return x["i"]


n = 0
with cf.ThreadPoolExecutor(4) as ex:
    for fut in cf.as_completed([ex.submit(gen, x) for x in todo]):
        try: fut.result(); n += 1
        except Exception as e: print("ERR", repr(e), flush=True)
        if n % 25 == 0: print(n, "generated", flush=True)
print("DONE", n, flush=True)
