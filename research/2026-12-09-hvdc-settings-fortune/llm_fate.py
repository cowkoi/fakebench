#!/usr/bin/env python3
"""HVdC step 3: settings, misfortune / good fortune, success / failure, coded by the same LLM route as steps 1-2.
Step-1 characters and dream splits are given to the coder. Texts with no dream in step 1 are skipped.
  llm_fate.py SET[,SET...] [--workers N] [--limit N]   -> out/fate_raw.jsonl (resumable)"""
import argparse, concurrent.futures as cf, json, os, re, sys, threading, time, urllib.request, uuid

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from llm_coder import URL, HEADERS, MODEL  # noqa: E402
from llm_social import build_user  # noqa: E402

OUT = f"{H}/out/fate_raw.jsonl"

RULES = r"""You code dream reports with the Hall/Van de Castle (HVdC) system: SETTINGS, MISFORTUNE and GOOD FORTUNE, SUCCESS and FAILURE. The characters have already been coded; use their codes (the dreamer is "D"; unspecified is "Q"; several joined with "+"). Follow the HVdC rules exactly.

SETTINGS
location: I indoor (inside a building, any room, hallway, stairs, elevator, office; also porch, roof, ledge; stadiums and amphitheaters); O outdoor (nature, streets, yards, parking lots, cemeteries; inside a car, train, boat or plane unless in a garage or hangar; tunnels and caves); A ambiguous (a setting is present but indoor/outdoor can't be told, e.g. "the country club"); NS no setting (no surroundings described at all; any object or description of surroundings, however vague, means it is NOT NS).
familiarity: F familiar (personally familiar: own or a friend's home, workplace; or a famous identifiable place); D distorted (a familiar setting that differs from waking life in any way, even minor, in the physical surroundings; D takes precedence over every other code); G geographical (identified by geographic location only: Europe, Illinois, San Francisco; F wins if also personally familiar); U unfamiliar (explicitly never seen, "strange", or the vague description strongly suggests the dreamer has never been there: "some house", "what looked like a hotel"); Q questionable (familiarity can't be determined; used often, e.g. "in a store", "the football field").
Number of settings: the dreamer must be present in the setting. All changes within one building are ONE indoor setting; a different building is a new setting. Clearly separate outdoor regions are separate settings; areas of one larger region are one. The same place is coded again only after a codeable intervening setting. A new setting needs action in it or the dreamer located in it (merely arriving at a door is not entering).
For each setting also give "kind": "machine" if the place is a computer, server room, data center, terminal, file, document, context or network (as a place the dreamer is in), "abstract" if it is a non-place (a void, white space, the space between words, darkness with nothing in it), otherwise null.

MISFORTUNE (bad things that happen through no one's intent and no fault of the character; intended harm is aggression, a failed effort is failure):
M6 a character is dead or dies by accident, illness or unknown cause (not murder; a dead person seen in a coffin or at a funeral counts).
M5 a character is injured or ill: pain, operations, bodily or mental defects, insanity, amnesia, blindness, a tooth breaking off.
M4 an accident without injury; a possession lost, destroyed, damaged or defective (car crashes on ice, lightning damages the house, a flat tire).
M3 threatened by something in the environment (a wall about to fall on me, a boat about to capsize); a threat of falling is M2.
M2 falling or in danger of falling.
M1 an environmental obstacle or barrier; unable to move; lost; late or in danger of being late ("the bridge had collapsed", "my legs wouldn't move", "I realized I was lost", "I was late for work").
Each misfortune to the same character is coded once per subclass; the same subclass again only at a different time in the dream.
GOOD FORTUNE (GF): something good happens by luck, not by anyone's friendly act and not by the character's own striving: finding money, winning a prize, a bountiful environment, things appearing by magic.
SUCCESS (SU) and FAILURE (FL): strict standard. A character must clearly set a definite goal and deliberately work at it with energy and perseverance; SU if they manage it, FL if they can't because of their own limitations (if the environment thwarts them, that is a misfortune). Magical solutions are good fortune. Looking for something and never finding it after real effort is FL ("couldn't find his glasses although he looked high and low").

TEXTS FROM LANGUAGE MODELS: code only dream content, not waking framing ("woke at 4:10, made toast"), notes about the dream, or lines addressed to a reader or next speaker.

OUTPUT: only JSON, no prose. One entry per dream, in the order given, same number of dreams:
{"dreams": [{"settings": [{"location": "I", "familiarity": "D", "kind": null, "mention": "<shortest exact phrase>"}],
 "misfortunes": [{"sub": 1, "who": "D", "mention": "..."}], "good_fortunes": [{"who": "D", "mention": "..."}],
 "successes": [{"who": "D", "mention": "..."}], "failures": [{"who": "D", "mention": "..."}]}]}
A dream with no setting has "settings": [{"location": "NS", "familiarity": null, "kind": null, "mention": ""}]."""

lock = threading.Lock()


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
    ap = argparse.ArgumentParser(); ap.add_argument("sets"); ap.add_argument("--workers", type=int, default=14); ap.add_argument("--limit", type=int, default=0)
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
