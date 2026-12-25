"""Builds docs/ (the site) and README.md from build/chapters.json. Usage: python build/build.py
The green squares come from build/activity.json, which is made from the closed dates in my ticket system.

To open a lesson, give it: "clip" (file name in docs/videos/, no extension), "length" ("6:10"), and four lines:
"asked", "found", "did", "proof". Optional "code": a folder in this repo. Without a clip a lesson can't be clicked.
A lesson with a "story" and "show" (what the video shows) opens without a video too. It has a thumbnail ("thumb", a .jpg
in docs/thumbs/, and "hook", its two lines), and the story. The list counts the tickets still to do, from build/todo.json.
Each topic and chapter has a "link": docs/watch/<link>/ opens the site on it, with its own title and picture.
Each chapter also has "why" and "tools" (shown on its first topic only).

The All Tickets page (docs/tickets/) lists the completed tickets, the ones with "done": true in build/tickets.json.
activity.py writes that file, so don't edit it by hand. With no completed ticket, the page and every link to it are left out.
To add a video to a completed ticket:
1. Put the video in docs/videos/.
2. Find the ticket's "id" in build/tickets.json.
3. Add it to build/ticket-videos.json: {"the id": {"clip": "file name, no extension", "length": "6:10"}}
4. Run this file. It stops if the video file is missing, or if the ticket isn't completed or doesn't exist.
"""
import datetime as dt, html, io, json, os, re, shutil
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
todo = json.loads(read("build", "todo.json"))
tickets = json.loads(read("build", "tickets.json"))  # from the same Jira run as todo.json
by_topic = {}
for x in tickets: by_topic.setdefault(x["topic"], []).append(x)
assert {k: sum(not x["done"] for x in v) for k, v in by_topic.items()} == todo, "the ticket list and the counts disagree, run activity.py again"
assert set(todo) == {f"{c['n']}-{i}" for c in d["chapters"] for i in range(1, len(c["lessons"]) + 1)}, "a topic has no tickets, or a ticket has no topic"
done = {k: [x for x in v if x["done"]] for k, v in by_topic.items()}
completed = {x["id"] for v in done.values() for x in v}
assert len({x["id"] for x in tickets}) == len(tickets), "two tickets share an id"
videos = json.loads(read("build", "ticket-videos.json"))
for k, v in videos.items():
    assert k in completed, f"ticket-videos.json: {k} is not a completed ticket"
    assert re.fullmatch(r"[\w-]+", v["clip"]) and os.path.exists(at("docs", "videos", v["clip"] + ".mp4")), f"ticket-videos.json: no docs/videos/{v['clip']}.mp4 for {k}"
    assert re.fullmatch(r"\d+:\d\d(:\d\d)?", v["length"]), f"ticket-videos.json: write the length of {k} like 6:10"
chapters = []
rows = [dict(d["start"], id="start", ch=0, text="")]  # the opening video. Add "clip" and "length" when it's filmed.
if d["start"].get("clip"):
    assert os.path.exists(at("docs", "videos", d["start"]["clip"] + ".mp4")) and d["start"]["length"]
for c in d["chapters"]:
    for i, l in enumerate(c["lessons"], 1):
        r = dict(id=f"{c['n']}-{i}", ch=c["n"], title=l["title"], text=l["line"], link=l["link"], todo=todo[f"{c['n']}-{i}"], done=len(done[f"{c['n']}-{i}"]))
        if l.get("story"):
            assert os.path.exists(at("docs", "thumbs", l["thumb"] + ".jpg")), l["thumb"]
            r.update(story=l["story"], show=l["show"], hook=l["hook"], thumb=l["thumb"])
        if l.get("clip"):
            assert os.path.exists(at("docs", "videos", l["clip"] + ".mp4")) and all(l.get(k) for k in ("asked", "found", "did", "proof")), l["title"]
            r.update(clip=l["clip"], length=l["length"], four=[l["asked"], l["found"], l["did"], l["proof"]])
            if l.get("code"):
                assert os.path.isdir(at(l["code"])), l["code"]
                r["code"] = f"{REPO}/tree/main/{l['code']}"
        rows.append(r)
    chapters.append(dict(n=c["n"], title=c["title"], line=c["line"], why=c["why"], tools=c["tools"]))
n = sum(len(c["lessons"]) for c in d["chapters"])
js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
t = read("build", "template.html").replace("/*DATA*/[]", js(rows)).replace("/*CHAPTERS*/[]", js(chapters))
if not completed:  # nothing on the All Tickets page yet, so no link to it
    t, cuts = re.subn(r'<a href="tickets/">.*?</a>', "", t, flags=re.S)
    assert cuts == 1, "the All Tickets link moved"
total = sum(map(len, days.values()))
count = f"{total} tickets closed on {len(days)} days"
t = t.replace("/*DAYS*/{}", js(days)).replace("<!--SQUARES-->", squares(days, True)).replace("<!--COUNT-->", count)
write(squares(days, False) + "\n", "docs", "activity.svg")
write(t, "docs", "index.html")
# One address per topic and per chapter, to send with a resume. Same page, opened on that spot.
def page(link, spot, title, text, thumb):
    name = html.escape(f"{title} | Michael Williams, IAM And PAM Lab")
    p = t
    for a, b in (
        ('<meta charset="utf-8">', '<meta charset="utf-8"><base href="../../">'),
        (f"<title>{NAME}</title>", f"<title>{name}</title>"),
        (f'og:title" content="{NAME}"', f'og:title" content="{name}"'),
        (f'og:url" content="{SITE}"', f'og:url" content="{SITE}watch/{link}/"'),
        (f"{SITE}player.jpg", f"{SITE}thumbs/{thumb}.jpg"),
        ('const START="start"', f'const START="{spot}"')):
        assert p.count(a) == 1, a
        p = p.replace(a, b)
    p = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*', lambda m: m[1] + html.escape(text), p)
    os.makedirs(at("docs", "watch", link), exist_ok=True)
    write(p, "docs", "watch", link, "index.html")
shutil.rmtree(at("docs", "watch"), ignore_errors=True)
links = [(l["link"], f"{c['n']}-{i}", l["title"], l["show"], l["thumb"]) for c in d["chapters"] for i, l in enumerate(c["lessons"], 1)]
links += [(c["link"], f"{c['n']}-1", c["title"], c["line"], c["lessons"][0]["thumb"]) for c in d["chapters"]]
assert len({x[0] for x in links}) == len(links), "two topics share a link"
for x in links: page(*x)
# The All Tickets page: the completed tickets under their topics, starred ones first.
def tickets_page():
    def row(x, thumb):
        star = '<span class="star" role="img" aria-label="Main ticket">\u2605</span>' if x["star"] else "<span></span>"
        title, v = html.escape(x["title"]), videos.get(x["id"])
        if not v: return f'<li><div class="row">{star}<span>{title}</span></div></li>'
        return f'<li><button class="row" aria-expanded="false" data-clip="{v["clip"]}" data-thumb="{thumb}" data-title="{title}">{star}<span>{title}</span><small>{v["length"]}</small></button></li>'
    body = ""
    for c in d["chapters"]:
        topics = ""
        for i, l in enumerate(c["lessons"], 1):
            mine = sorted(done[f"{c['n']}-{i}"], key=lambda x: not x["star"])
            if mine:
                topics += f'<div class="topic" id="{l["link"]}"><h3><a href="watch/{l["link"]}/">{html.escape(l["title"])}</a></h3><ul>{"".join(row(x, l["thumb"]) for x in mine)}</ul></div>'
        if topics:
            body += f'<section><h2>{html.escape(c["title"])}</h2><p>{html.escape(c["line"])}</p><div class="topics">{topics}</div></section>'
    head, rest = t.split("<main>", 1)
    foot = re.search(r"<footer>.*?</footer>", rest, re.S)[0]
    code = re.search(r'<nav>.*?(<a href="https://github.com/.*?</a>)</nav>', head, re.S)[1]
    text = f"{len(completed)} completed ticket{'s' * (len(completed) > 1)}, sorted by chapter and topic." + (" A star marks the main ones." if any(x["star"] for v in done.values() for x in v) else "")
    head = re.sub(r"<header>.*?</header>", lambda m: f'<header><div><h1>All Tickets</h1><p>{text}</p></div><nav><a href="./">Back To The Lab</a>{code}</nav></header>', head, flags=re.S)
    head = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*', lambda m: m[1] + text, head)
    for a, b in (
        ('<meta charset="utf-8">', '<meta charset="utf-8"><base href="../">'),
        (f"<title>{NAME}</title>", "<title>All Tickets | Michael Williams, IAM And PAM Lab</title>"),
        (f'og:title" content="{NAME}"', 'og:title" content="All Tickets"'),
        (f'og:url" content="{SITE}"', f'og:url" content="{SITE}tickets/"'),
        ("</style>", TICKETS_CSS + "</style>")):
        assert head.count(a) == 1, a
        head = head.replace(a, b)
    os.makedirs(at("docs", "tickets"), exist_ok=True)
    write(head + f"<main>{body}</main>" + foot + f"</div>{TICKETS_JS if videos else ''}</body></html>\n", "docs", "tickets", "index.html")
TICKETS_CSS = """main{display:block}header nav{align-self:end}section{border-top:1px solid var(--line);padding:18px 0 10px}section h2{margin:0 0 4px}section>p{margin:0 0 14px;color:var(--soft)}
.topics{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 44px;align-items:start}.topic{padding:6px 10px 12px;margin-inline:-10px;border-radius:8px;scroll-margin-top:16px}.topic:target{background:color-mix(in srgb,var(--ink) 8%,transparent)}
.topic h3{margin:0;font-size:16px;font-weight:700;color:var(--ink)}.topic h3 a{display:inline-block;padding:8px 0}.topic ul{list-style:none;margin:0;padding:0}.star{color:light-dark(#11713f,#8ff0bd)}
.row{display:grid;grid-template-columns:20px minmax(0,1fr) auto;gap:4px;width:100%;padding:4px 0;line-height:1.35}
button.row{font:inherit;line-height:1.35;color:inherit;background:none;border:0;border-radius:8px;text-align:start;cursor:pointer;min-height:44px;align-items:center}button.row:hover{background:color-mix(in srgb,var(--ink) 8%,transparent)}
.row small{display:flex;align-items:center;gap:8px;padding-inline:10px;font-size:14px;font-weight:700;font-variant-numeric:tabular-nums}.row small::before{content:"";border:solid transparent;border-width:5px 0 5px 9px;border-left-color:currentColor}[aria-expanded=true] small::before{border:0;width:9px;height:9px;background:currentColor}
.topic .stage{margin:6px 0 12px}footer{margin-top:14px;border-top:1px solid var(--line);padding-top:14px}@media(max-width:760px){.topics{grid-template-columns:minmax(0,1fr)}}
"""
# Pressing a ticket opens its video under it and plays it. Pressing it again, or another one, closes it.
TICKETS_JS = """<script>
document.querySelector('main').onclick=e=>{const b=e.target.closest('button[data-clip]');if(!b)return;
const was=b.getAttribute('aria-expanded')==='true',open=document.querySelector('.topic .stage');
if(open){open.previousElementSibling.setAttribute('aria-expanded',false);open.remove()}
if(was)return;
const s=document.createElement('div'),v=document.createElement('video');s.className='stage';
Object.assign(v,{src:'videos/'+b.dataset.clip+'.mp4',poster:'thumbs/'+b.dataset.thumb+'.jpg',controls:true,playsInline:true});
v.setAttribute('aria-label',b.dataset.title);s.append(v);b.after(s);b.setAttribute('aria-expanded',true);v.play().catch(()=>{});b.scrollIntoView({block:'nearest'});s.scrollIntoView({block:'nearest'})};
</script>"""
shutil.rmtree(at("docs", "tickets"), ignore_errors=True)
if completed: tickets_page()
for c in d["chapters"]:
    for k in c["code"]:
        assert os.path.isdir(at("chapters", f"{c['n']}-{c['slug']}", k["folder"])), k
seen = "\n\n".join(f"**[{c['title']}]({SITE}watch/{c['link']}/)**<br>\n" + ", ".join(l["label"] for l in c["lessons"]) + f"<br>\n*{c['tools']}*" for c in d["chapters"])
quick = "\n".join(f'<a href="{SITE}watch/{k}/"><img src="docs/buttons/{k}.png" alt="{v}" height="40"></a>' for k, v in (("oidc", "OIDC"), ("jml", "Joiner, Mover, Leaver"), ("pim", "PIM"), ("break-glass", "Break-Glass"), ("access-reviews", "Access Reviews")))
listed = f"Every completed ticket is on the [All Tickets page]({SITE}tickets/).\n\n" if completed else ""
code = "\n".join(f"- [{k['title']}](chapters/{c['n']}-{c['slug']}/{k['folder']})" for c in d["chapters"] for k in c["code"])
write(f"""# {NAME}

**Michael Williams** · Identity And Access Management (IAM) · Privileged Access (PAM) · **Open to remote roles**<br>
**Certified:** SC-300 · Security+ · Network+ · AWS Machine Learning Engineer<br>
[LinkedIn](https://www.linkedin.com/in/michael-williams-21938325a) · [michaelladorian@outlook.com](mailto:michaelladorian@outlook.com)

[![She quit. Still has access? Watch the lab.](docs/player.jpg)]({SITE})

{quick}

## The Lab

I'm Michael. This is a hybrid identity platform I designed for a simulated hospital. The core is **Active Directory** on-site, synced to **Microsoft Entra ID** in the cloud. Everything else connects to that.

Each video takes one ticket: what broke, how I fixed it, and the proof it worked.

- **A leaver's access, shut off:** Active Directory in 7 seconds, Entra ID in under 3 minutes, AWS in 9 minutes.
- **Users covered by an enforced MFA policy:** from 0% to 100%.

## What You'll See

{seen}

{listed}## The Code

{code}

## Ticket Activity

{count}. [See which ones]({SITE}#activity)

[![{count}](docs/activity.svg)]({SITE}#activity)

## How I Built It

I made the design decisions and built it with an AI coding assistant.
""", "README.md")
print(len(d["chapters"]), "chapters,", n, "lessons,", sum("four" in r for r in rows), "open")
