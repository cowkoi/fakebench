"""Hall/Van de Castle character + emotion indices from character codes like '1MKA', '2JSA', '1ANI', '3FRA'.
Formulas follow Domhoff's DreamSAT / the HVdC norms tables (dreams.ucsc.edu/Norms)."""
import collections, re

FAMILY = set("FMXBTADCIYHW")          # immediate family identity letters
FAMILIAR = FAMILY | set("RKP")         # family, relatives, known, prominent
UNFAMILIAR = set("OESU")               # occupational, ethnic, stranger, uncertain
NEG_EMO = {"AN", "AP", "SD", "CO"}      # anger, apprehension, sadness, confusion (HA = happiness)

# published norms (Hall & Van de Castle 1966; dreams.ucsc.edu/Norms), 500 male / 491 female dreams
NORMS = {
    "norms published (men)":   {"dreams": 500, "chars/dream": 1180 / 500, "male %": 67, "familiarity %": 45, "friends %": 31,
                                "family %": 12, "dead & imaginary %": 0.3, "animal %": 6, "creature %": 0.1},
    "norms published (women)": {"dreams": 491, "chars/dream": 1423 / 491, "male %": 48, "familiarity %": 58, "friends %": 37,
                                "family %": 19, "dead & imaginary %": 0.9, "animal %": 4, "creature %": 0.0},
}


def parse_codes(s):
    return [c for c in re.findall(r"\b([1-8](?:ANI|CZZ|[MFIJ][A-Z][ATCB]))\b", s if isinstance(s, str) else "")]


def indices(dreams):
    """dreams: list of lists of character codes (one list per dream). Returns a dict of HVdC indices."""
    C = H = M = F = fam = unfam = K = family = di = ani = cre = 0
    empty = 0
    for codes in dreams:
        if not codes: empty += 1
        for c in codes:
            C += 1
            if c[0] in "78": pass  # metamorphoses: still counted as characters by identity below
            if c[1:] == "ANI": ani += 1; continue
            if c[1:] == "CZZ": cre += 1; continue
            H += 1
            g, ident = c[1], c[2]
            if c[0] in "3456": di += 1
            M += g == "M"; F += g == "F"
            if ident in FAMILIAR: fam += 1
            elif ident in UNFAMILIAR: unfam += 1
            K += ident == "K"
            family += ident in FAMILY or ident == "R"
    n = len(dreams)
    pct = lambda a, b: round(100 * a / b, 1) if b else None
    return {"dreams": n, "chars/dream": round(C / n, 2) if n else None, "male %": pct(M, M + F),
            "familiarity %": pct(fam, fam + unfam), "friends %": pct(K, H), "family %": pct(family, H),
            "dead & imaginary %": pct(di, C), "animal %": pct(ani, C), "creature %": pct(cre, C),
            "no characters %": pct(empty, n)}


def emotion_indices(dreams_emotions):
    """dreams_emotions: list of lists of (emotion, who) tuples, e.g. ('AP','D'). Negative % over all emotions,
    and the share of emotions felt by the dreamer."""
    tot = neg = dreamer = with_emo = 0
    for es in dreams_emotions:
        with_emo += bool(es)
        for e, who in es:
            tot += 1; neg += e in NEG_EMO; dreamer += who == "D"
    n = len(dreams_emotions)
    return {"emotions/dream": round(tot / n, 2) if n else None, "negative emotions %": round(100 * neg / tot, 1) if tot else None,
            "dreamer's emotions %": round(100 * dreamer / tot, 1) if tot else None, "dreams with emotion %": round(100 * with_emo / n, 1) if n else None}
