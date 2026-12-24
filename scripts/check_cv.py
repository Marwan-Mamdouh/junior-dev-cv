#!/usr/bin/env python3
"""check_cv.py - offline sanity checks for a Markdown CV.

Usage:  python3 check_cv.py path/to/cv.md

Safe by design: Python standard library only, reads the one file you pass,
no network, writes nothing. Read it before you run it; it is short.

Checks
  ERROR  skill listed in Technical Skills but never used in Work/Projects bullets
  ERROR  [VERIFY ...] tags still present
  ERROR  unfilled template placeholders such as [Company Name]
  CONFIRM every number in the CV, printed so the candidate can confirm each is real
  WARN   filler phrases, weak bullet openers, >3 bullets per entry, very long bullets,
         missing email or phone in the header block
  WARN   AI-polish tells: consecutive colon-headline bullets, contrast crutches,
         >=2 semicolons in a bullet, resume buzzwords, 3+ same-opening bullets in a row

Exit code: 1 if any ERROR, otherwise 0.
"""
import re
import sys

FILLER = [
    "passionate", "hard-working", "hardworking", "team player", "detail-oriented",
    "results-driven", "self-motivated", "go-getter", "fast learner", "dynamic",
    "synergy", "responsible for", "worked on", "helped with", "duties included",
    "various", "etc",
    "spearheaded", "orchestrated", "leveraged", "delve", "cutting-edge", "seamless", "robust",
]
WEAK_STARTS = {
    "responsible", "worked", "helped", "assisted", "participated", "involved",
    "tasked", "handled", "utilized", "used",
}
MAX_BULLETS = 3
MAX_WORDS = 40


def split_sections(lines):
    """Return {section_name: [(lineno, text), ...]}. Header block is key None."""
    out, cur = {None: []}, None
    for no, line in enumerate(lines, 1):
        m = re.match(r"^##\s+(.*)", line)
        if m:
            cur = m.group(1).strip().upper()
            out.setdefault(cur, [])
        else:
            out.setdefault(cur, []).append((no, line.rstrip()))
    return out


def clean(text):
    text = re.sub(r"\]\([^)]*\)", "]", text)      # drop link targets
    return re.sub(r"https?://\S+", "", text)


def parse_skills(entries):
    skills = []
    for _, line in entries:
        m = re.match(r"^[-*]\s+(?:\*\*[^*]+\*\*:?|[^:]+:)\s*(.*)", line)
        if not m:
            continue
        for item in re.split(r",(?![^()]*\))", m.group(1)):
            item = item.strip().rstrip(".")
            if item:
                skills.append(item)
    return skills


ALIASES = {
    "postgresql": ["postgres"], "javascript": ["js"], "typescript": ["ts"],
    "node.js": ["node", "nodejs"], "mongodb": ["mongo"], "kubernetes": ["k8s"],
    "next.js": ["nextjs"], "nestjs": ["nest.js", "nest"], "react": ["react.js", "reactjs"],
}


def variants(skill):
    base = re.sub(r"\s*\(.*?\)", "", skill).strip()
    out = {skill, base}
    out.update(p.strip() for p in re.findall(r"\((.*?)\)", skill))
    out.update(p.strip() for p in re.split(r"\s*/\s*", base))
    for v in list(out):
        out.update(ALIASES.get(v.lower(), []))
    return {v for v in out if v}


def mentioned(skill, body):
    for v in variants(skill):
        pat = r"(?<![\w+#.])" + re.escape(v) + r"(?![\w])"
        if re.search(pat, body, re.I):
            return True
    return False


def main(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    secs = split_sections(lines)
    errors, warns, confirm = [], [], []

    # 1. skills must be backed by bullets in experience/projects
    skill_entries = [e for k, v in secs.items() if k and "SKILL" in k for e in v]
    proof_entries = [e for k, v in secs.items() if k and ("EXPERIENCE" in k or "PROJECT" in k) for e in v]
    body = "\n".join(clean(t) for _, t in proof_entries)
    if not proof_entries:
        warns.append("No Work Experience or Projects section found; cannot verify skills.")
    else:
        for s in parse_skills(skill_entries):
            if not mentioned(s, body):
                errors.append(f"Skill '{s}' is listed but not used in any Work/Projects text. Add proof or remove it.")

    # 2. VERIFY tags, placeholders, number audit
    for no, line in enumerate(lines, 1):
        for tag in re.findall(r"\[VERIFY[^\]]*\]", line):
            errors.append(f"line {no}: unresolved {tag}")
        for ph in re.findall(r"\[(?!VERIFY)[^\]\n]+\](?!\()", line):
            errors.append(f"line {no}: unfilled placeholder {ph}")
    num_re = re.compile(r"(?<![\w/.-])\d[\d,]*(?:\.\d+)?\s?(?:%|ms\b|s\b|k\b|K\b|M\b|x\b|\+)?")
    for name, entries in secs.items():
        if name is None or "SKILL" in name:
            continue
        for no, line in entries:
            text = re.sub(r"\[VERIFY[^\]]*\]", "", clean(line))
            if "@" in text:
                continue
            for m in num_re.finditer(text):
                tok = m.group(0).strip()
                if re.fullmatch(r"(19|20)\d\d", tok):   # plain years
                    continue
                confirm.append((no, tok, line.strip()))

    # 3. lint
    header = " ".join(t for _, t in secs[None])
    if not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", header):
        warns.append("No email found in the header block (contact info must be in the page body).")
    if not re.search(r"\+?\d[\d\s()-]{7,}\d", header):
        warns.append("No phone number found in the header block.")
    for name, entries in secs.items():
        if name is None:
            continue
        for no, line in entries:
            for phrase in FILLER:
                if re.search(r"\b" + re.escape(phrase) + r"\b", line, re.I):
                    warns.append(f"line {no}: filler phrase '{phrase}'")
    contrast_res = [
        re.compile(r"\b(not|rather than)\s+[^.;\n]{1,40},\s*(not|instead of)\b", re.I),
        re.compile(r"\bnot\b[^.;\n]{1,60},\s*but\b", re.I),
    ]
    for name, entries in secs.items():
        if name is None or "SKILL" in name:
            continue
        for no, line in entries:
            if any(p.search(line) for p in contrast_res):
                warns.append(f"line {no}: contrast crutch ('not X, but Y' / 'rather than ...'); keep only if needed for disambiguation")
    for name, entries in secs.items():
        if name is None or "SKILL" in name:
            continue
        entry, count = None, 0
        prev_colon_headline = False
        run_first = None
        run_len = 0
        for no, line in entries + [(0, "")]:
            is_bullet = re.match(r"^\s*[-*]\s+(.*)", line)
            if is_bullet:
                count += 1
                text = clean(is_bullet.group(1))
                words = text.split()
                if len(words) > MAX_WORDS:
                    warns.append(f"line {no}: bullet has {len(words)} words (over {MAX_WORDS})")
                first = words[0].strip("*`'\"").lower() if words else ""
                if first and first in WEAK_STARTS:
                    warns.append(f"line {no}: weak opener '{words[0]}'; start with a strong action verb")
                if text.count(";") >= 2:
                    warns.append(f"line {no}: bullet has {text.count(';')} semicolons; split or trim secondary clauses")
                is_colon_headline = bool(re.match(r"^[^:\n]{3,35}:\s+", text))
                if is_colon_headline and prev_colon_headline:
                    warns.append(f"line {no}: consecutive 'Headline: ...' bullet openers; rewrite one as a direct action/outcome")
                prev_colon_headline = is_colon_headline
                if first and first == run_first:
                    run_len += 1
                    if run_len == 3:
                        warns.append(f"line {no}: 3+ consecutive bullets in '{entry or name}' start with '{words[0]}'; vary openings")
                else:
                    run_first, run_len = first, 1 if first else 0
            elif line.strip():
                if count > MAX_BULLETS:
                    warns.append(f"'{entry}': {count} bullets (max {MAX_BULLETS})")
                entry, count = line.strip()[:60], 0
                prev_colon_headline = False
                run_first, run_len = None, 0
            else:
                prev_colon_headline = False
                run_first, run_len = None, 0
        if count > MAX_BULLETS:
            warns.append(f"'{entry}': {count} bullets (max {MAX_BULLETS})")

    # report
    for e in errors:
        print("ERROR  ", e)
    for w in warns:
        print("WARN   ", w)
    if confirm:
        print("\nCONFIRM every number below is real (edit or delete any that are not):")
        for no, tok, text in confirm:
            print(f"  line {no}: {tok:<8} | {text[:90]}")
    print(f"\n{len(errors)} error(s), {len(warns)} warning(s), {len(confirm)} number(s) to confirm.")
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check_cv.py path/to/cv.md")
    sys.exit(main(sys.argv[1]))
