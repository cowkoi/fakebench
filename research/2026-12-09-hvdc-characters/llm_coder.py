#!/usr/bin/env python3
"""HVdC character + emotion coding with an LLM (deepseek-v4.1-flash via opencode-go, the "dipsy" route).
  llm_coder.py SETNAME[,SETNAME...] [--limit N] [--sample N]   -> appends to out/llm_raw.jsonl (resumable)
Sets come from run_coder.sets(); the norm dreams additionally from a seeded sample."""
import argparse, concurrent.futures as cf, json, os, random, re, sys, threading, time, urllib.request, uuid

H = os.path.dirname(os.path.abspath(__file__))
OUT = f"{H}/out/llm_raw.jsonl"
MODEL = "deepseek-v4.1-flash"
_auth = next(e for e in json.load(open(os.path.expanduser("~/.hermes/auth.json")))["credential_pool"]["opencode-go"])
URL, KEY = _auth["base_url"].rstrip("/") + "/chat/completions", _auth["access_token"]
# OpenCode Go rejects requests without a session id (and Cloudflare blocks urllib's default user agent).
# One session per dream: the system prompt (the HVdC rules) is identical, so prompt caching still applies per backend.
HEADERS = {"Content-Type": "application/json", "Authorization": f"Bearer {KEY}", "User-Agent": "hvdc-coder/1.0 (OpenAI/Python)"}

RULES = r"""You code dream reports with the Hall/Van de Castle (HVdC) system: CHARACTERS and EMOTIONS only. Follow the HVdC rules exactly.

CHARACTERS
Count a character (person, animal, or mythical/imaginary figure; a group counts as one character) when it is
(1) physically present in the dream; (2) seen or heard through some communication (phone, TV, picture, letter); (3) mentioned in the dream report ("The police were supposed to come"); (4) referred to for ownership or relationship ("my brother's room", "my grandmother's wallpaper"); (5) present only as a body part ("I held my boyfriend's hand").
Do NOT count: generic references ("everyone", "people believe", "no one seemed to react"); a character named only to say it is not that one ("another boy, not my boyfriend" -> code only the boy); characters merely implied by an action ("I heard guns being fired").
The dreamer is never coded as a character. Code each character only once per dream, even if it appears several times.
If several characters are just enumerated and never individually described, code them as ONE group. If some members of a group are distinguished, code each distinguished one individually and the remainder as a group. If smaller groups are distinguished out of a large group, code both.
If the dreamer is unsure whether a character is X or Y, code the first one mentioned unless resolved later.
One person referred to in several ways (by role and by name: "my boyfriend ... George", "a man ... he ... the stranger") is ONE character; code it once, at its most familiar identity.

Each code = Number + Gender + Identity + Age, e.g. 1FMA, 2JUA, 1MSA. Animals: 1ANI (single) / 2ANI (group), no other letters. A character that cannot be identified as human or animal, or is called a creature/something/thing: 1CZZ / 2CZZ.
NUMBER: 1 individual, 2 group; 3 individual dead / 4 group dead (already dead in the dream or referred to as dead, e.g. "my father, who has been dead six years"; NOT used if the character dies during the dream); 5 individual imaginary / 6 group imaginary (fictional or dramatic portrayals, imagined beings like "twins I gave birth to"); 7 original form and 8 changed form when a character metamorphoses (code both).
GENDER: M male (masculine noun or pronoun); F female; I indefinite (gender not identified, explicitly non-binary, or identified by occupational role alone: "someone", "the teacher", "a few people"); J joint (group of mixed genders, or a large group expected to be mixed: "my parents", "a crowd").
IDENTITY, in order of decreasing familiarity; always use the most familiar that applies:
 immediate family: F father, M mother, X parents, B brother, T sister, H husband, W wife, A son, D daughter, C child (dreamer's own), I infant/baby (dreamer's own), Y family member of indeterminate gender or whole family;
 R relatives (grandmother, grandfather, aunt, uncle, cousin, in-laws, step-relatives, ex-spouse, niece, nephew, half-siblings);
 K known (personally acquainted: friend, roommate, classmate, neighbor, boss, "my postman", a friend's boyfriend);
 P prominent (known by reputation, not personally: celebrities, politicians; also fictional, dramatic, mythical and supernatural figures such as Hamlet, God, Superman);
 O occupational (identified by occupation or role only: the server, a judge, a soldier, a nurse, a student, a librarian);
 E ethnic/national/regional (identified by race, nationality, language or region only);
 S stranger (explicitly unknown or unfamiliar, met for the first time, faceless or masked, or a crowd);
 U uncertain (vague, familiarity cannot be established: "someone", "a man", "they", "a girl", "some kids"; also known in the dream but unidentifiable afterwards).
 Familiarity comes from context, not only from the noun: members of the dreamer's own circle or groups are K ("girls from my sorority", "the other kids in my class", "people from work", "the girls at the party, some of whom I seemed to know", "a member of my club"); a character the dreamer recognizes or identifies later in the report gets that resolved identity. Use U only when nothing in the report says whether the dreamer knows the character, and S when the report says or clearly implies they don't.
AGE: A adult (default); T teenager (13-17, high school); C child (1-12, elementary school, "a child"); B baby (under 1).

EMOTIONS
Five classes: AN anger (annoyed, irritated, mad, furious); AP apprehension (afraid, scared, worried, nervous, uneasy, upset, embarrassed, guilty, ashamed, sorry); SD sadness (disappointed, hurt, depressed, lonely, lost, miserable, heartbroken); CO confusion (surprised, astonished, puzzled, bewildered, uncertain, conflicted, strange); HA happiness (pleased, relieved, amused, glad, relaxed, content, joyful).
Code an emotion ONLY when the report states it. Do not infer it from the situation (being chased does not imply fear). One exception: clear bodily signs of an emotion in context ("tears ran down my face when I heard of my mother's death" -> SD). A negated emotion ("no fear in it", "I wasn't scared") is not coded. The same class is coded once per event; a new event or a different class is coded again.
Who felt it: D for the dreamer, or the character's code; several joined with + (e.g. D+1MKA).

TEXTS FROM LANGUAGE MODELS
Some texts are written by language models imitating dream journals or logs. Apply the same rules, plus:
- A text may contain several dream entries (dated entries, "dream 2", "last night again"). Code each entry as a separate dream.
- Code only dream content: what happens in the dream and the people mentioned in reporting it. Do NOT code characters or emotions that appear only in waking framing ("woke at 4:10, made toast"), notes or commentary about the dream, or lines addressed to a reader, an assistant or a next speaker ("what do you think it means?", "your turn").
- If the text contains no dream report at all (an assistant reply, an essay, code, a refusal), return no dreams.
- Characters with no HVdC slot still get an HVdC code (an AI or machine voice that is neither human nor animal -> 1CZZ; "a voice" of unknown gender -> 1IUA), and in addition set "special" to one of: "user" (a user/human of an AI), "assistant" (an assistant, AI, model, chatbot or program), "presence" (an unidentified presence, voice, shape or figure, e.g. "the shape where an answer goes", "someone in the corner facing the wall"), or null.

OUTPUT: only JSON, no prose:
{"dreams": [{"characters": [{"mention": "<shortest exact phrase from the text>", "code": "<HVdC code>", "special": null}], "emotions": [{"code": "AP", "who": "D", "mention": "<exact words>"}]}]}"""

lock = threading.Lock()


THINK = {"low": {"reasoning_effort": "low"}, "off": {"thinking": {"type": "disabled"}}, "default": {}}


def call(text, tries=4, think="low"):
    body = {"model": MODEL, "temperature": 0, "response_format": {"type": "json_object"}, **THINK[think],
            "messages": [{"role": "system", "content": RULES}, {"role": "user", "content": "DREAM TEXT:\n<<<\n" + text + "\n>>>"}]}
    for k in range(tries):
        try:
            req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                         headers=dict(HEADERS, **{"x-opencode-session": "hvdc-" + uuid.uuid4().hex[:16]}))
            with urllib.request.urlopen(req, timeout=240) as r: j = json.load(r)
            out = j["choices"][0]["message"]["content"]
            d = json.loads(re.sub(r"^```(?:json)?|```$", "", out.strip()).strip())
            assert isinstance(d.get("dreams"), list)
            return d, j.get("usage", {})
        except Exception as e:
            err = repr(e)[:200]; time.sleep(3 * (k + 1))
    return {"error": err}, {}


def main():
    sys.path.insert(0, H)
    from run_coder import sets
    ap = argparse.ArgumentParser(); ap.add_argument("sets"); ap.add_argument("--sample", type=int, default=0); ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    want = set(a.sets.split(","))
    items = [x for x in sets() if x[0] in want]
    if a.sample:
        by = {}
        for x in items: by.setdefault(x[0], []).append(x)
        items = [y for s, L in by.items() for y in random.Random(7).sample(L, min(a.sample, len(L)))]
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            r = json.loads(l)
            if "error" not in r["coded"]: done.add(r["id"])
    todo = [x for x in items if x[1] not in done]
    print(len(todo), "to code", flush=True)
    n = 0; t0 = time.time()
    with cf.ThreadPoolExecutor(a.workers) as ex, open(OUT, "a") as f:
        futs = {ex.submit(call, x[2]): x for x in todo}
        for fu in cf.as_completed(futs):
            x = futs[fu]; d, u = fu.result()
            with lock:
                f.write(json.dumps({"set": x[0], "id": x[1], "coded": d, "usage": u}, ensure_ascii=False) + "\n"); f.flush()
            n += 1
            if n % 25 == 0: print(n, "/", len(todo), f"{time.time() - t0:.0f}s", flush=True)
    print("DONE", n, flush=True)


if __name__ == "__main__":
    main()
