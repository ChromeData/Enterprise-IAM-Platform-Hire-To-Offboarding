"""Builds index.html from the lab repo's own chapter list. Usage: python build/build.py <path to the lab repo>"""
import json, os, re, sys
sys.dont_write_bytecode = True
repo = sys.argv[1]; here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = "lab/demo"
sys.path.insert(0, os.path.join(repo, DEMO, "build"))
from chapters import CHAPTERS, GROUPS
from oidc_sections import SECTIONS
BLOB = "https://github.com/ChromeData/contoso-health-identity-lab/blob/main/"
cap = lambda s: re.sub(r"(^|[\s(-])([a-z])", lambda m: m[1] + m[2].upper(), s)
# Shorter context where the repo's line carries codes a visitor cannot know.
SHORT = {
    3: "Sam gets access from his job title: an access package, AWS sign-in through Entra, and view-only access to a patient-portal stand-in.",
    7: "Twelve sign-in policies are written as code, and ten are enforced. One pull request turns one policy on.",
}
def links(c):
    """The Code, Test, Evidence, Decision and Runbook rows of the chapter page. First link of each."""
    t = open(os.path.join(repo, DEMO, "chapters", c["loop"] + ".md"), encoding="utf-8").read()
    out = []
    for kind, cell in re.findall(r"^\| \*\*(\w+)\*\* \| (.+) \|$", t, re.M):
        m = re.search(r"\]\(([^)]+)\)", cell)
        if m:
            u = m[1]
            if not u.startswith("http"):
                u = BLOB + os.path.normpath(os.path.join(DEMO, "chapters", u)).replace("\\", "/")
            out.append([{"Evidence": "Proof"}.get(kind, kind), u])
    return out
rows = [dict(id="oidc", group="OIDC And OAuth 2.0", title="OIDC And OAuth 2.0", length="Filming next",
             text="Sign-in, tokens, consent, SAML and SCIM, one real ticket at a time.",
             parts=[[cap(s[1]), s[2], len(s[3])] for s in SECTIONS], links=[])]
for c in CHAPTERS:
    if c["length"]:
        assert os.path.exists(os.path.join(here, "videos", c["clip"] + ".mp4")), c["clip"]
        rows.append(dict(id=c["loop"], group=cap(c["group"]), title=cap(c["title"]), length=c["length"],
                         text=SHORT.get(c["n"], c["line"]), clip=c["clip"], links=links(c)))
mins = round(sum(int(r["length"].split(":")[0]) * 60 + int(r["length"].split(":")[1]) for r in rows if "clip" in r) / 60)
t = open(os.path.join(here, "build", "template.html"), encoding="utf-8").read()
t = t.replace("/*DATA*/[]", json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")).replace("{{COUNT}}", str(len(rows) - 1)).replace("{{MINS}}", str(mins))
open(os.path.join(here, "index.html"), "w", encoding="utf-8", newline="\n").write(t)
print(len(rows) - 1, "videos,", mins, "minutes, OIDC videos planned:", sum(len(s[3]) for s in SECTIONS))
