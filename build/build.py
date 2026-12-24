"""Builds index.html and README.md from build/chapters.json. Usage: python build/build.py

To open a lesson, give it: "clip" (file name in videos/, no extension), "length" ("6:10"), and four lines:
"asked", "found", "did", "proof". Optional "code": a folder in this repo. Without a clip a lesson can't be clicked.
"""
import io, json, os
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
at = lambda *a: os.path.join(here, *a)
read = lambda *a: io.open(at(*a), encoding="utf-8").read()
def write(text, *a):
    io.open(at(*a), "w", encoding="utf-8", newline="\n").write(text)
REPO = "https://github.com/ChromeData/Enterprise-IAM-Platform-Hire-To-Offboarding"
SITE = "https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/"
NAME = "Enterprise IAM Platform: Automated Employee Access From Hire To Offboarding"
d = json.loads(read("build", "chapters.json"))
rows = []
for c in d["chapters"]:
    for i, l in enumerate(c["lessons"], 1):
        r = dict(id=f"{c['n']}-{i}", group=f"{c['n']}. {c['title']}", title=l["title"], text=l["line"])
        if l.get("clip"):
            assert os.path.exists(at("videos", l["clip"] + ".mp4")) and all(l.get(k) for k in ("asked", "found", "did", "proof")), l["title"]
            r.update(clip=l["clip"], length=l["length"], four=[l["asked"], l["found"], l["did"], l["proof"]])
            if l.get("code"):
                assert os.path.isdir(at(l["code"])), l["code"]
                r["code"] = f"{REPO}/tree/main/{l['code']}"
        else:
            r["length"] = "Filming next" if c["first"] and not l.get("later") else "Coming soon"
        rows.append(r)
for v in d["first_run"]:
    assert os.path.exists(at("videos", v["clip"] + ".mp4")), v["clip"]
    rows.append(dict(v, group="First Run, No Voice (Being Refilmed)"))
n = sum(len(c["lessons"]) for c in d["chapters"])
t = read("build", "template.html").replace("/*DATA*/[]", json.dumps(rows, ensure_ascii=False).replace("</", "<\\/"))
write(t, "index.html")
for c in d["chapters"]:
    for k in c["code"]:
        assert os.path.isdir(at("chapters", f"{c['n']}-{c['slug']}", k["folder"])), k
write(f"""# {NAME}

[![What happens to your access when you're hired, change jobs or leave? Watch the videos.](player.png)]({SITE})

## [▶ Watch the videos]({SITE})

This is a working identity lab for a made-up hospital. Each video is one job from start to finish, like giving a new hire access or lending someone admin rights for a limited time.

**What's covered:** {", ".join(c["title"].replace(": ", " (", 1) + ")" if ": " in c["title"] else c["title"].replace("Joiner, Mover, Leaver", "Joiner-Mover-Leaver") for c in d["chapters"])}.

**What it runs on:** Microsoft Entra ID, Active Directory, AWS, Okta, ServiceNow and Terraform.

The videos up now have no voice. I'm refilming them and talking through the work as I do it. I built the lab with an AI coding assistant, and I made the design decisions. The code is in [chapters](chapters).
""", "README.md")
print(len(d["chapters"]), "chapters,", n, "lessons,", sum("four" in r for r in rows), "open")
