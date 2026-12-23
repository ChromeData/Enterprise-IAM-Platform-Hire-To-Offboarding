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
# The six OIDC topics: the name on the page, and planned videos the lab repo's list does not have yet (title, skills).
OIDC = {
    "1-signing-in": ("Sign-In With OIDC And PKCE", [
        ("A new app needs sign-in: OIDC or SAML?", "Choosing a protocol, app onboarding"),
        ("An app still uses an old way to sign in", "Moving from the implicit flow to code and PKCE")]),
    "2-who-gets-in": ("App Access: Assignment, Guests And App Roles", [
        ("A manager's groups are missing from the token", "Group claims and their limits")]),
    "3-apps-calling-apis": ("API Access With OAuth 2.0: 401 And 403 Errors", [
        ("An AI agent asks for access", "Least privilege, sponsors, non-human identity")]),
    "4-secrets-and-certificates": ("Secrets, Certificates And Sign-In With No Secret", [
        ("A GitHub job can't sign in to Entra", "Workload identity federation")]),
    "5-consent-and-stolen-tokens": ("Phishing, Consent And Stolen Tokens", [
        ("A caller asks a nurse to type in a code", "Device code phishing, Conditional Access"),
        ("Signed out, but still signed in", "Sessions, refresh tokens, sign-out")]),
    "6-saml-okta-and-scim": ("SAML, Okta Federation And SCIM", []),
}
assert [s[0] for s in SECTIONS] == list(OIDC)
rows, planned = [], 0
for slug, _, line, videos, where in SECTIONS:
    name, extra = OIDC[slug]
    parts = [[v[1], v[2]] for v in videos] + [list(x) for x in extra]
    planned += len(parts)
    rows.append(dict(id="oidc-" + slug, group="OIDC And OAuth 2.0", title=name, length="Filming next",
                     text=line, parts=parts, links=[[label, BLOB + path] for label, path in where]))
for c in CHAPTERS:
    if c["length"]:
        assert os.path.exists(os.path.join(here, "videos", c["clip"] + ".mp4")), c["clip"]
        rows.append(dict(id=c["loop"], group=cap(c["group"]), title=cap(c["title"]), length=c["length"],
                         text=SHORT.get(c["n"], c["line"]), clip=c["clip"], links=links(c)))
mins = round(sum(int(r["length"].split(":")[0]) * 60 + int(r["length"].split(":")[1]) for r in rows if "clip" in r) / 60)
t = open(os.path.join(here, "build", "template.html"), encoding="utf-8").read()
t = t.replace("/*DATA*/[]", json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")).replace("{{COUNT}}", str(sum("clip" in r for r in rows))).replace("{{MINS}}", str(mins))
open(os.path.join(here, "index.html"), "w", encoding="utf-8", newline="\n").write(t)
print(sum("clip" in r for r in rows), "videos,", mins, "minutes, OIDC videos planned:", planned)
