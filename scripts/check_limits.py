"""Check a LinkedIn rewrite against LinkedIn's field limits.

profile.json:
{"headline": "...", "about": "...", "experience": ["bullet", ...], "posts": ["...", ...]}
"""
import json
import sys

LIMITS = {"headline": 220, "about": 2600, "post": 3000, "post_hook": 140, "bullet": 200, "hashtags": 3}
BUZZ = ["passionate", "results-driven", "synergy", "guru", "ninja", "rockstar", "hard-working", "go-getter"]


def check(p):
    issues = []
    h = p.get("headline", "")
    if len(h) > LIMITS["headline"]:
        issues.append(f"headline {len(h)}/{LIMITS['headline']} chars")
    a = p.get("about", "")
    if len(a) > LIMITS["about"]:
        issues.append(f"about {len(a)}/{LIMITS['about']} chars")
    if a and len(a.split("\n")[0]) > 300:
        issues.append("about: first paragraph is longer than what shows before 'see more' (~300 chars)")
    for i, b in enumerate(p.get("experience", []), 1):
        if len(b) > LIMITS["bullet"]:
            issues.append(f"experience bullet {i}: {len(b)} chars (aim < {LIMITS['bullet']})")
    for i, post in enumerate(p.get("posts", []), 1):
        if len(post) > LIMITS["post"]:
            issues.append(f"post {i}: {len(post)}/{LIMITS['post']} chars")
        first = post.strip().split("\n")[0]
        if len(first) > LIMITS["post_hook"]:
            issues.append(f"post {i}: hook line {len(first)} chars (aim <= {LIMITS['post_hook']})")
        tags = [w for w in post.split() if w.startswith("#")]
        if len(tags) > LIMITS["hashtags"]:
            issues.append(f"post {i}: {len(tags)} hashtags (max {LIMITS['hashtags']})")
    text = " ".join([h, a] + p.get("experience", []) + p.get("posts", [])).lower()
    for w in BUZZ:
        if w in text:
            issues.append(f"buzzword: '{w}'")
    return issues


if __name__ == "__main__":
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    problems = check(data)
    print("OK - everything fits LinkedIn's limits" if not problems else "\n".join("- " + x for x in problems))
    sys.exit(1 if problems else 0)
