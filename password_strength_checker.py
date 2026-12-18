import argparse, getpass, math, re
COMMON = {"password","123456","qwerty","letmein","admin","iloveyou"}
def score_password(pw):
    feedback = []
    pool = 0
    if re.search(r"[a-z]", pw): pool += 26
    if re.search(r"[A-Z]", pw): pool += 26
    if re.search(r"\d", pw): pool += 10
    if re.search(r"[^A-Za-z0-9]", pw): pool += 32
    entropy = round(len(pw) * math.log2(pool), 1) if pool else 0.0
    if len(pw) < 12: feedback.append("Use at least 12 characters")
    if not re.search(r"[A-Z]", pw): feedback.append("Add uppercase letters")
    if not re.search(r"\d", pw): feedback.append("Add digits")
    if not re.search(r"[^A-Za-z0-9]", pw): feedback.append("Add symbols")
    if pw.lower() in COMMON: feedback.append("This is a very common password"); entropy = min(entropy, 10.0)
    if re.search(r"(.)\1\1", pw): feedback.append("Avoid repeated characters")
    label = "very weak" if entropy < 35 else "weak" if entropy < 55 else "fair" if entropy < 75 else "strong" if entropy < 100 else "very strong"
    return {"length": len(pw), "entropy_bits": entropy, "label": label, "feedback": feedback}
def main(argv=None):
    p = argparse.ArgumentParser(description="Check password strength locally (prompted, never stored)")
    p.parse_args(argv)
    r = score_password(getpass.getpass("Password (hidden): "))
    print(f"Length: {r['length']}  Entropy: ~{r['entropy_bits']} bits  Strength: {r['label']}")
    for f in r["feedback"]: print("-", f)
    return 0
if __name__ == "__main__": raise SystemExit(main())
