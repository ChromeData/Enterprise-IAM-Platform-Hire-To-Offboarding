"""Builds index.html and README.md from build/chapters.json. Usage: python build/build.py
The green squares come from build/activity.json, which is made from the closed dates in my ticket system.

To open a lesson, give it: "clip" (file name in videos/, no extension), "length" ("6:10"), and four lines:
"asked", "found", "did", "proof". Optional "code": a folder in this repo. Without a clip a lesson can't be clicked.
A lesson with a "story" opens without a video too: it shows a thumbnail ("thumb", a .jpg in thumbs/, and "hook", its two lines), the story and the tickets I closed on that topic.
Each chapter also has "why" and "tools" (shown under the video) and "first_run_ids", the old no-voice videos that belong to it.
"""
import datetime as dt, html, io, json, os
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
at = lambda *a: os.path.join(here, *a)
read = lambda *a: io.open(at(*a), encoding="utf-8").read()
def squares(days, page):
    """A year of GitHub-style squares, starting the week of the first closed ticket. Real dates from activity.json."""
    start = dt.date.fromisoformat(min(days))
    start -= dt.timedelta((start.weekday() + 1) % 7)
    cells, months, last = [], [], None
    for w in range(53):
        first = start + dt.timedelta(w * 7)
        if first.month != last and w < 51:
            if not (last and w == 1): months.append(f'<text x="{32 + w * 14}" y="10">{first:%b}</text>')
            last = first.month
        for d in range(7):
            day = first + dt.timedelta(d)
            n = len(days.get(day.isoformat(), []))
            level = 0 if not n else 1 if n == 1 else 2 if n < 4 else 3 if n < 6 else 4
            more = ""
            if n and page:
                more = f' tabindex="0" role="button" data-d="{day}" aria-label="{n} ticket{"s" * (n > 1)} closed on {day:%B} {day.day}"'
            cells.append(f'<rect class="l{level}" x="{32 + w * 14}" y="{18 + d * 14}" width="10" height="10" rx="2"{more}/>')
    label = "".join(f'<text x="0" y="{y}">{t}</text>' for t, y in (("Mon", 41), ("Wed", 69), ("Fri", 97)))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 774 116" width="774" height="116" font-family="system-ui,sans-serif" font-size="11" fill="currentColor">' + ("" if page else SVG_CSS) + label + "".join(months + cells) + "</svg>"
SVG_CSS = "<style>text{fill:#59636e}.l0{fill:#ebedf0}.l1{fill:#9be9a8}.l2{fill:#40c463}.l3{fill:#30a14e}.l4{fill:#216e39}@media(prefers-color-scheme:dark){text{fill:#9198a1}.l0{fill:#212830}.l1{fill:#0e4429}.l2{fill:#006d32}.l3{fill:#26a641}.l4{fill:#39d353}}</style>"
def write(text, *a):
    io.open(at(*a), "w", encoding="utf-8", newline="\n").write(text)
REPO = "https://github.com/ChromeData/Enterprise-IAM-Platform-Hire-To-Offboarding"
SITE = "https://chromedata.github.io/Enterprise-IAM-Platform-Hire-To-Offboarding/"
NAME = "Enterprise IAM Platform: Automated Employee Access From Hire To Offboarding"
d = json.loads(read("build", "chapters.json"))
days = json.loads(read("build", "activity.json"))
rows, chapters = [], []
first = {v["id"][:2]: v for v in d["first_run"]}
for c in d["chapters"]:
    for i, l in enumerate(c["lessons"], 1):
        r = dict(id=f"{c['n']}-{i}", ch=c["n"], title=l["title"], text=l["line"])
        if l.get("story"):
            assert os.path.exists(at("thumbs", l["thumb"] + ".jpg")), l["thumb"]
            r.update(story=l["story"], hook=l["hook"], thumb=l["thumb"], tickets=[[x[1], f"{dt.date.fromisoformat(k):%b} {int(k[8:])}"] for k in sorted(days) for x in days[k] if x[0] == c["n"] and x[2] == i])
        if l.get("clip"):
            assert os.path.exists(at("videos", l["clip"] + ".mp4")) and all(l.get(k) for k in ("asked", "found", "did", "proof")), l["title"]
            r.update(clip=l["clip"], length=l["length"], four=[l["asked"], l["found"], l["did"], l["proof"]])
            if l.get("code"):
                assert os.path.isdir(at(l["code"])), l["code"]
                r["code"] = f"{REPO}/tree/main/{l['code']}"
        else:
            r["length"] = "Filming next" if c["first"] and not l.get("later") else "Coming soon"
        rows.append(r)
    for i in c["first_run_ids"]:
        v = first.pop(i)
        assert os.path.exists(at("videos", v["clip"] + ".mp4")), v["clip"]
        rows.append(dict(v, ch=c["n"], old=1))
    chapters.append(dict(n=c["n"], title=c["title"], line=c["line"], why=c["why"], tools=c["tools"]))
assert not first, first
n = sum(len(c["lessons"]) for c in d["chapters"])
js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
t = read("build", "template.html").replace("/*DATA*/[]", js(rows)).replace("/*CHAPTERS*/[]", js(chapters))
total = sum(map(len, days.values()))
count = f"{total} tickets closed on {len(days)} days"
t = t.replace("/*DAYS*/{}", js(days)).replace("<!--SQUARES-->", squares(days, True)).replace("<!--COUNT-->", count)
write(squares(days, False) + "\n", "activity.svg")
write(t, "index.html")
for c in d["chapters"]:
    for k in c["code"]:
        assert os.path.isdir(at("chapters", f"{c['n']}-{c['slug']}", k["folder"])), k
seen = "\n".join(f"- **{c['title']}.** {c['line']}" for c in d["chapters"])
code = "\n".join(f"- [{k['title']}](chapters/{c['n']}-{c['slug']}/{k['folder']})" for c in d["chapters"] for k in c["code"])
write(f"""# {NAME}

[![She quit. Still has access? Watch the videos.](player.jpg)]({SITE})

A working identity lab for a made-up hospital, built on **Microsoft Entra ID**, Active Directory, AWS, Okta, ServiceNow and **Terraform**. Each video follows one job from start to finish.

**[Watch the videos]({SITE})**

## What You'll See

{seen}

## Ticket Activity

{count}. [See which ones]({SITE}#activity)

[![{count}](activity.svg)]({SITE}#activity)

## The Code

{code}

## Where It Stands

The first videos have no voice. I'm refilming them and talking through the work, so some chapters are still coming. I built the lab with an AI coding assistant, and I made the design decisions.
""", "README.md")
print(len(d["chapters"]), "chapters,", n, "lessons,", sum("four" in r for r in rows), "open")
