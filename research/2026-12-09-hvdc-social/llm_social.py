#!/usr/bin/env python3
"""HVdC step 2: social interactions (aggression, friendliness, sexuality), coded by the same LLM route as step 1.
The characters from step 1 (out/llm_raw.jsonl) are given to the coder, so interactions use the same codes and the
same dream splits. Texts with no dream in step 1 are skipped.
  llm_social.py SET[,SET...] [--workers N] [--limit N]   -> out/social_raw.jsonl (resumable)"""
import argparse, concurrent.futures as cf, json, os, re, sys, threading, time, urllib.request, uuid

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from llm_coder import URL, HEADERS, MODEL  # noqa: E402
from llm_step1 import norm_code  # noqa: E402

OUT = f"{H}/out/social_raw.jsonl"

RULES = r"""You code dream reports with the Hall/Van de Castle (HVdC) system: SOCIAL INTERACTIONS only (aggression, friendliness, sexuality). The characters have already been coded; use their codes. Follow the HVdC rules exactly.

Every interaction has an initiator and a recipient. The dreamer is "D" (the dreamer is coded in interactions even though not as a character). A character is referred to by its character code from the list given (e.g. 1FMA). If the initiator or recipient is not specified, use "Q". Several characters on one side are joined with "+" (e.g. "1FMA+1FTA").
mode: ">" initiated (initiator acts on recipient); "R" reciprocated (the recipient of an earlier interaction responds with the same class; the responder is the initiator of the R line); "=" mutual (both do the same thing at the same time, no clear initiator); "*" self-directed (no recipient).

AGGRESSION (deliberate, intentional act to harm or annoy; harm by chance or circumstances is a misfortune, NOT aggression):
A8 an act that results in the death of a character ("hacked her to pieces", "I squashed the bug").
A7 attempt to physically harm: personal assault, use of a weapon, threatening with a weapon ("I slapped him", "pointed a gun at me").
A6 chasing, capturing, confining, physically coercing ("the gorilla was catching up with me", "kidnapped", "put in jail", "held my wrist and pulled me along").
A5 theft or destruction of a character's possessions ("my TV was missing", "set fire to the farmer's barn").
A4 serious accusation or verbal threat of harm ("shouting that I was the man the police were looking for", "going to punch him").
A3 rejection, exploitation, control, verbal coercion: dismissals, demands, refusals, disobedience, deceit ("wasn't going to write me anymore", "turned her back on her husband and walked out", "insisted the child finish supper", "wouldn't allow her to go", "lied about me").
A2 verbal or expressive aggression: yelling, swearing, criticizing, scowling, arguing ("my father said I was a lousy driver").
A1 covert hostility or anger without overt expression ("kept getting madder at him but never said anything").
FRIENDLINESS (deliberate, purposeful friendliness; a pleasant outcome by chance is good fortune, NOT friendliness):
F7 desire for a long-term close relationship: getting married, engaged, falling in love.
F6 socially acceptable physical contact: shaking hands, cuddling a baby, dancing, nonsexual kiss or embrace, a pat on the shoulder, petting a puppy.
F5 taking the initiative to share a pleasant social activity: inviting, asking for a date, visiting. Simply being together or doing something jointly is NOT coded.
F4 helping, protecting, rescuing, or offering to ("took her home", "prayed for his recovery", a fireman helping me down).
F3 a gift or loan.
F2 verbal or gestural friendliness: welcoming, greeting, waving, introducing, smiling at someone, phoning or writing for a friendly purpose, sympathizing, praising.
F1 friendliness felt but not expressed ("felt so good just to be with Tom", "felt very sorry when I heard").
SEXUALITY: S5 intercourse or attempt; S4 petting, fondling, masturbation; S3 necking, nonplatonic kissing (a greeting kiss is F6); S2 sexual overtures, propositions; S1 sexual thoughts or fantasies about a character.

Rules:
- Sanctioned or professional agents still count (a policeman capturing a suspect is A6; a doctor setting a leg is F4; a prostitute's proposition is S2).
- Treating a character's possessions counts as treating the character ("said my new formal looked unattractive" -> A2 to D; "admired my new car" -> F2 to D).
- A continued sequence of acts of the SAME subclass between the same initiator and recipient is coded once. Different subclasses between the same pair are each coded. Acts separated in time by intervening events are each coded, even if the same subclass.
- Animals and creatures can be initiators or recipients (a dog biting D -> 1ANI A7> D).
- Only code interactions that happen in the dream (including ones the dreamer hears about in the dream). Do not code interactions in waking framing, notes about the dream, or lines addressed to a reader, an assistant or a next speaker ("what do you think it means?").
- If a dream has no social interaction, return an empty list for it. Many dreams have none.

OUTPUT: only JSON, no prose. One entry per dream, in the order given, same number of dreams:
{"dreams": [{"interactions": [{"class": "A", "sub": 3, "from": "1FMA", "mode": ">", "to": "D", "mention": "<shortest exact phrase from the text>"}]}]}
For mode "*" use "to": null."""

lock = threading.Lock()


def build_user(text, dreams):
    lines = ["CHARACTERS ALREADY CODED (per dream, in order):"]
    for k, d in enumerate(dreams, 1):
        chars = [f'{norm_code(c.get("code")) or c.get("code")} = "{c.get("mention", "")[:60]}"' for c in d.get("characters", [])]
        lines.append(f"dream {k}: " + ("; ".join(chars) if chars else "(no characters)"))
    return "\n".join(lines) + "\n\nDREAM TEXT:\n<<<\n" + text + "\n>>>"


def call(text, dreams, tries=4):
    body = {"model": MODEL, "temperature": 0, "response_format": {"type": "json_object"}, "reasoning_effort": "low",
            "messages": [{"role": "system", "content": RULES}, {"role": "user", "content": build_user(text, dreams)}]}
    err = None
    for k in range(tries):
        try:
            req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                         headers=dict(HEADERS, **{"x-opencode-session": "hvdc-" + uuid.uuid4().hex[:16]}))
            with urllib.request.urlopen(req, timeout=300) as r: j = json.load(r)
            d = json.loads(re.sub(r"^```(?:json)?|```$", "", j["choices"][0]["message"]["content"].strip()).strip())
            assert isinstance(d.get("dreams"), list)
            return d, j.get("usage", {})
        except Exception as e:
            err = repr(e)[:200]; time.sleep(3 * (k + 1))
    return {"error": err}, {}


def main():
    from run_coder import sets
    ap = argparse.ArgumentParser(); ap.add_argument("sets"); ap.add_argument("--workers", type=int, default=12); ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    want = set(a.sets.split(","))
    step1 = {}
    for l in open(f"{H}/out/llm_raw.jsonl"):
        x = json.loads(l)
        if "error" not in x["coded"] and x["coded"].get("dreams"): step1[x["id"]] = x["coded"]["dreams"]
    texts = {i: (s, t) for s, i, t in sets() if s in want}
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            r = json.loads(l)
            if "error" not in r["coded"]: done.add(r["id"])
    todo = [(s, i, t, step1[i]) for i, (s, t) in texts.items() if i in step1 and i not in done]
    if a.limit: todo = todo[:a.limit]
    print(len(todo), "to code", flush=True)
    n = 0; t0 = time.time()
    with cf.ThreadPoolExecutor(a.workers) as ex, open(OUT, "a") as f:
        futs = {ex.submit(call, t, dr): (s, i, len(dr)) for s, i, t, dr in todo}
        for fu in cf.as_completed(futs):
            s, i, nd = futs[fu]; d, u = fu.result()
            with lock:
                f.write(json.dumps({"set": s, "id": i, "n_dreams": nd, "coded": d, "usage": u}, ensure_ascii=False) + "\n"); f.flush()
            n += 1
            if n % 25 == 0: print(n, "/", len(todo), f"{time.time() - t0:.0f}s", flush=True)
    print("DONE", n, flush=True)


if __name__ == "__main__":
    main()
