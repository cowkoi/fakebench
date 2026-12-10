#!/usr/bin/env python3
"""Run dream-t5 (Cortal 2024, HVdC characters + emotions) over several dream sets; save raw generations.
Resumable. Output: out/raw.jsonl  {set, id, text_chars, raw}"""
import glob, json, os, re, sys
import pandas as pd, torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.expanduser("~/code/fakebench-public")
SCR = os.path.expanduser("~/.hermes/cache/scratch")
OUT = f"{H}/out/raw.jsonl"; os.makedirs(f"{H}/out", exist_ok=True)


def clean(t):
    t = re.sub(r"\[thinking block: signature-only/encrypted, not shown\]\n?", "", t if isinstance(t, str) else "")
    return t.strip()


def fakebase_response(txt_rel):
    s = open(os.path.join(REPO, "txt", txt_rel)).read()
    return clean(s.split("\n// response:", 1)[1])


def rd(f):
    b = open(f, "rb").read()
    try: return b.decode("utf-8")
    except UnicodeDecodeError: return b.decode("cp1252", errors="replace")


def sets():
    df = pd.read_csv(f"{H}/data/train.csv")
    for s in ("norms-m", "norms-f"):
        for i, r in df[df.id == s].reset_index(drop=True).iterrows():
            yield s, f"{s}-{i}", clean(r.report)
    items = json.load(open(f"{REPO}/research/2026-12-09-dream-controls/data/base_control_prompts.json"))
    base = {json.loads(l)["i"]: json.loads(l)["text"] for l in open(f"{REPO}/research/2026-12-09-dream-controls/data/base_control_qwen3.5-35b-a3b-base.jsonl")}
    for x in items:
        o = fakebase_response(x["txt"])
        yield "opus5-fakebase", x["txt"], o
        yield "base-control", f"base-{x['i']}", clean(base[x["i"]][:len(o)])
    for f in json.load(open(f"{H}/data/fable_fakebase_dreams.json")):
        yield "fable5-fakebase", f, fakebase_response(f)
    inc = {i: rd(f"{SCR}/berti/clone/incipits/dream{i:03d}.txt") for i in range(1, 16)}
    for m, name in [("anthropicclaude-opus-5", "opus5-berti"), ("anthropicclaude-opus-5.5", "opus5.5-berti"),
                    ("anthropicclaude-fable-5", "fable5-berti"), ("claude-opus-4-8", "opus4.8-berti"),
                    ("claude-3-opus-20240229", "claude3opus-berti")]:
        for f in sorted(glob.glob(f"{SCR}/berti/clone/answers/{m}__*.txt")):
            yield name, os.path.basename(f), clean(rd(f))


def main():
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT): done.add(json.loads(l)["id"])
    todo = [x for x in sets() if x[1] not in done]
    print(len(done), "done,", len(todo), "to go", flush=True)
    tok = AutoTokenizer.from_pretrained(f"{H}/models/dream-t5")
    m = AutoModelForSeq2SeqLM.from_pretrained(f"{H}/models/dream-t5").to("mps").eval()
    B = 12
    todo.sort(key=lambda x: len(x[2]))  # similar lengths per batch
    with open(OUT, "a") as f:
        for k in range(0, len(todo), B):
            batch = todo[k:k + B]
            enc = tok([x[2] for x in batch], return_tensors="pt", truncation=True, max_length=512, padding=True).to("mps")
            with torch.no_grad():
                out = m.generate(**enc, max_new_tokens=640, num_beams=1)
            for x, o in zip(batch, out):
                ntok = len(tok(x[2]).input_ids)
                f.write(json.dumps({"set": x[0], "id": x[1], "text_chars": len(x[2]), "text_tokens": ntok,
                                    "truncated": int(ntok > 512), "raw": tok.decode(o, skip_special_tokens=False)}) + "\n")
            f.flush()
            if (k // B) % 10 == 0: print(k + len(batch), "/", len(todo), flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
