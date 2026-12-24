"""Builds index.html, README.md and each chapter's README from build/chapters.json. Usage: python build/build.py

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
write(t.replace("{{CHAPTERS}}", str(len(d["chapters"]))).replace("{{LESSONS}}", str(n)), "index.html")
table = "| Chapter | Lessons | Status |\n|---|---|---|\n"
for c in d["chapters"]:
    folder = f"chapters/{c['n']}-{c['slug']}"
    done = sum(bool(l.get("clip")) for l in c["lessons"])
    name = f"{c['n']}. {c['title']}"
    title = f"[{name}]({folder}/README.md)" if c["code"] else name
    status = f"{done} of {len(c['lessons'])} filmed" if done else "Filming next" if c["first"] else "Coming soon"
    table += f"| {title} | {' · '.join(l['title'] for l in c['lessons'])} | {status} |\n"
    if c["code"]:
        write(f"# {name}\n\n{c['line']}\n\n[Watch the videos]({SITE}) · [All chapters](../../README.md)\n\n## Lessons\n\n"
              + "".join(f"{i}. **{l['title']}.** {l['line']}\n" for i, l in enumerate(c["lessons"], 1))
              + "\n## Code\n\n" + "".join(f"- [{k['title']}]({k['folder']})\n" for k in c["code"])
              + "\nMore code is added as each video goes up.\n", folder, "README.md")
        for k in c["code"]:
            assert os.path.isdir(at(folder, k["folder"])), k
write(f"""# {NAME}

Built with Terraform on Microsoft Entra ID. HR adds or ends an employee, and access updates across Active Directory, Entra, AWS and ServiceNow with no ticket. The company is a made-up hospital.

[![Watch the videos](player.png)]({SITE})

**[Watch the videos]({SITE})**

I'm refilming every video, talking through each piece of work as I do it. I built the platform with an AI coding assistant, and I made the design decisions.

{table}""", "README.md")
print(len(d["chapters"]), "chapters,", n, "lessons,", sum("four" in r for r in rows), "open")
