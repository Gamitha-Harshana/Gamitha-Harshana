#!/usr/bin/env python3
"""Generate the glass-style SVG cards used by README.md.

Edit the text below, then run:  python scripts/build.py
The stats card fills with live numbers when GITHUB_TOKEN is set
(the GitHub Actions workflow does this for you).
"""
import json
import os
import urllib.request
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

USER = "gamitha-harshana"
ASSETS = Path(__file__).resolve().parent.parent / "assets"

FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'Fira Code', 'Cascadia Code', Consolas, Menlo, monospace"
CYAN, BLUE, VIOLET, PINK, GREEN = "#30C3FF", "#4F7CFF", "#9B6BFF", "#FF6BB5", "#3DDC97"


# ---------------------------------------------------------------- glass engine
def text(x, y, value, size=16, fill="#E8F1FF", weight=400, anchor="start", font=FONT, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(value))}</text>')


def card(name, w, h, panels, body, orbs, title, css="", radius=22):
    """Background orbs, then frosted panels (soft copy of the orbs + tint + rim light)."""
    defs, sharp, soft = [], [], []
    for i, (cx, cy, r, color) in enumerate(orbs):
        defs.append(f'<radialGradient id="s{i}"><stop offset="0" stop-color="{color}" stop-opacity=".95"/>'
                    f'<stop offset=".72" stop-color="{color}" stop-opacity=".55"/>'
                    f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
        defs.append(f'<radialGradient id="b{i}"><stop offset="0" stop-color="{color}" stop-opacity=".55"/>'
                    f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
        sharp.append(f'<circle class="o o{i % 3}" cx="{cx}" cy="{cy}" r="{r}" fill="url(#s{i})"/>')
        soft.append(f'<circle class="o o{i % 3}" cx="{cx}" cy="{cy}" r="{r * 1.6}" fill="url(#b{i})"/>')

    glass = []
    for i, (x, y, pw, ph) in enumerate(panels):
        box = f'x="{x}" y="{y}" width="{pw}" height="{ph}" rx="{radius}"'
        defs.append(f'<clipPath id="c{i}"><rect {box}/></clipPath>')
        glass.append(f'<g clip-path="url(#c{i})"><rect {box} fill="#0D1530"/>{"".join(soft)}'
                     f'<rect {box} fill="url(#tint)"/></g>'
                     f'<rect {box} fill="none" stroke="url(#rim)" stroke-width="1.4"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A0F24"/><stop offset="1" stop-color="#141033"/></linearGradient>
<linearGradient id="tint" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".14"/><stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity=".09"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".6"/><stop offset=".45" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".5"/></linearGradient>
<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
<clipPath id="frame"><rect width="{w}" height="{h}" rx="{radius + 4}"/></clipPath>
{"".join(defs)}
</defs>
<style>
.o{{animation:drift 14s ease-in-out infinite alternate}}
.o1{{animation-duration:18s;animation-direction:alternate-reverse}}
.o2{{animation-duration:22s}}
@keyframes drift{{from{{transform:translate(-22px,-10px)}}to{{transform:translate(26px,14px)}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#frame)">
<rect width="{w}" height="{h}" fill="url(#bg)"/>
{"".join(sharp)}
{"".join(glass)}
{body}
</g>
</svg>'''
    (ASSETS / f"{name}.svg").write_text(svg, encoding="utf-8")


def heading(x, y, label):
    return text(x, y, label, 21, "#fff", 700) + f'<rect x="{x}" y="{y + 10}" width="44" height="4" rx="2" fill="url(#accent)"/>'


# ---------------------------------------------------------------- cards
def header():
    lines = ["Learn Fast, Apply Knowledge, Achieve Big Goals",
             "Think Big, Start Small, Keep Moving Forward",
             "Innovate, Build, Learn, and Never Stop Growing"]
    body = text(450, 98, "Hi, I'm Gamitha Harshana", 44, "#fff", 800, "middle")
    body += text(450, 138, "Undergraduate Computer Network Student  •  Sri Lanka", 18, "#BFD4F5", 400, "middle")
    body += '<rect x="420" y="158" width="60" height="4" rx="2" fill="url(#accent)"/>'
    for i, line in enumerate(lines):
        body += text(450, 202, line, 17, CYAN, 600, "middle", MONO, f'class="t" style="animation-delay:{i * 4}s"')
    css = (".t{opacity:0;animation:cycle 12s infinite}"
           "@keyframes cycle{0%{opacity:0}4%,29%{opacity:1}33%,100%{opacity:0}}"
           "@media (prefers-reduced-motion:reduce){.t:first-of-type{opacity:1}}")
    card("header", 900, 270, [(60, 32, 780, 206)], body,
         [(90, 60, 90, CYAN), (800, 220, 120, VIOLET), (640, 30, 60, PINK), (250, 250, 70, BLUE)],
         "Gamitha Harshana, undergraduate computer network student. " + ". ".join(lines), css)


def about():
    body = heading(48, 62, "About Me")
    for i, line in enumerate(["I study computer networking and enjoy",
                              "turning theory into working projects.",
                              "I'm into networks, the web and security."]):
        body += text(48, 106 + i * 27, line, 16, "#D5E3FA")
    for i, (label, color) in enumerate([("Computer Networks", CYAN), ("Web Development", VIOLET),
                                        ("Cyber Security", PINK), ("Programming", GREEN)]):
        x, y = 48 + (i % 2) * 188, 190 + (i // 2) * 44
        body += (f'<rect x="{x}" y="{y}" width="176" height="34" rx="17" fill="#fff" fill-opacity=".08" stroke="{color}" stroke-opacity=".6"/>'
                 f'<circle cx="{x + 18}" cy="{y + 17}" r="4" fill="{color}"/>' + text(x + 30, y + 22, label, 14))

    body += heading(486, 62, "Current Focus")
    focus = [("Advanced networking", "Going deeper into the concepts", CYAN),
             ("Practical web projects", "Learning by building", VIOLET),
             ("Problem solving", "Improving a little every day", GREEN)]
    for i, (name, sub, color) in enumerate(focus):
        y = 100 + i * 58
        body += (f'<circle class="p" cx="494" cy="{y + 8}" r="6" fill="{color}" style="animation-delay:{i * .5}s"/>'
                 + text(514, y + 10, name, 16, "#fff", 600) + text(514, y + 32, sub, 14, "#AFC4E8"))
    css = ".p{animation:pulse 2s ease-in-out infinite}@keyframes pulse{50%{opacity:.3}}"
    card("about", 900, 310, [(20, 20, 424, 270), (458, 20, 422, 270)], body,
         [(40, 290, 90, BLUE), (450, 40, 80, CYAN), (860, 270, 100, VIOLET)],
         "About me: computer networks, web development, cyber security and programming. "
         "Current focus: advanced networking, web projects and problem solving.", css)


def skills():
    groups = [
        ("Languages", [("Python", "#4B8BBE"), ("Java", "#F89820"), ("PHP", "#8993DD"), ("JavaScript", "#F7DF1E"),
                       ("HTML", "#E96228"), ("CSS", "#2FA4E7"), ("Dart", "#00B4AB")]),
        ("Networking", [("OSI Model", CYAN), ("TCP/IP", BLUE), ("IPv4 & IPv6", VIOLET), ("Subnetting", PINK),
                        ("DNS", GREEN)]),
        ("Tools", [("Git", "#F05033"), ("GitHub", "#FFFFFF"), ("VS Code", "#2FA4E7"), ("Linux", "#FCC624"),
                   ("MySQL", "#5FB0D6"), ("React", "#61DAFB"), ("Next.js", "#FFFFFF"),
                   ("Node.js", "#6CC24A"), ("Flutter", "#47C5FB")]),
    ]
    panels, body = [], ""
    for col, (title, items) in enumerate(groups):
        x = 20 + col * 290
        panels.append((x, 20, 280, 440))
        body += heading(x + 26, 62, title)
        for i, (label, color) in enumerate(items):
            y = 92 + i * 39
            body += (f'<rect x="{x + 22}" y="{y}" width="236" height="31" rx="10" fill="#fff" fill-opacity=".08" stroke="#fff" stroke-opacity=".16"/>'
                     f'<circle cx="{x + 42}" cy="{y + 15.5}" r="5" fill="{color}"/>' + text(x + 58, y + 21, label, 15))
    card("skills", 900, 480, panels, body,
         [(60, 60, 90, CYAN), (320, 420, 110, VIOLET), (610, 70, 90, BLUE), (870, 430, 90, PINK)],
         "Skills. " + " ".join(f"{t}: {', '.join(n for n, _ in i)}." for t, i in groups))


def request(url, token, payload=None):
    req = urllib.request.Request(url, data=json.dumps(payload).encode() if payload else None,
                                 headers={"Authorization": f"Bearer {token}", "User-Agent": USER})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def graphql(token, query, **variables):
    data = request("https://api.github.com/graphql", token, {"query": query, "variables": variables})
    if data.get("errors"):
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


def streaks(days, today):
    """days: {date: count}. Returns (current, longest) as (length, start, end)."""
    longest = run = (0, None, None)
    for day in sorted(d for d in days if d <= today):
        if days[day]:
            run = (run[0] + 1, run[1] or day, day)
            longest = max(longest, run, key=lambda r: r[0])
        elif day != today:  # an empty today does not break the streak yet
            run = (0, None, None)
    return run, longest


def grade(commits, prs, issues, reviews, stars, followers):
    """Same weighting as the popular github-readme-stats rank."""
    exp = lambda x: 1 - 2 ** -x
    log = lambda x: x / (1 + x)
    score = (2 * exp(commits / 250) + 3 * exp(prs / 50) + exp(issues / 25) + exp(reviews / 2)
             + 4 * log(stars / 50) + log(followers / 10)) / 12
    percentile = (1 - score) * 100
    levels = zip([1, 12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100],
                 ["S", "A+", "A", "A-", "B+", "B", "B-", "C+", "C"])
    return next(level for limit, level in levels if percentile <= limit), score


def fetch_stats(token):
    today = datetime.now(timezone.utc).date()
    repos, page = [], 1
    while True:
        batch = request(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner", token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in repos if not r["fork"]]

    sizes = {}
    for repo in own:
        for lang, size in request(repo["languages_url"], token).items():
            sizes[lang] = sizes.get(lang, 0) + size

    user = graphql(token, """query($u:String!){user(login:$u){
        followers{totalCount} pullRequests{totalCount} issues{totalCount}
        repositoriesContributedTo(contributionTypes:[COMMIT,ISSUE,PULL_REQUEST,REPOSITORY]){totalCount}
        contributionsCollection{contributionYears}}}""", u=USER)

    days, total, commits, reviews = {}, 0, 0, 0
    for year in user["contributionsCollection"]["contributionYears"]:
        c = graphql(token, """query($u:String!,$a:DateTime!,$b:DateTime!){user(login:$u){
            contributionsCollection(from:$a,to:$b){totalCommitContributions totalPullRequestReviewContributions
            contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}""",
                    u=USER, a=f"{year}-01-01T00:00:00Z", b=f"{year}-12-31T23:59:59Z")["contributionsCollection"]
        total += c["contributionCalendar"]["totalContributions"]
        reviews += c["totalPullRequestReviewContributions"]
        if year == today.year:
            commits = c["totalCommitContributions"]
        for week in c["contributionCalendar"]["weeks"]:
            for d in week["contributionDays"]:
                days[date.fromisoformat(d["date"])] = d["contributionCount"]

    stars = sum(r["stargazers_count"] for r in own)
    prs, issues = user["pullRequests"]["totalCount"], user["issues"]["totalCount"]
    current, longest = streaks(days, today)
    first = min((d for d, n in days.items() if n), default=None)
    size_total = sum(sizes.values()) or 1
    return {
        "rows": [stars, commits, prs, issues, user["repositoriesContributedTo"]["totalCount"]],
        "year": today.year,
        "grade": grade(commits, prs, issues, reviews, stars, user["followers"]["totalCount"]),
        "total": total, "first": first, "current": current, "longest": longest,
        "langs": [(n, 100 * v / size_total) for n, v in sorted(sizes.items(), key=lambda kv: -kv[1])[:8]],
    }


def short(day):
    return f"{day:%b} {day.day}" if day else "–"


def stats():
    token = os.environ.get("GITHUB_TOKEN")
    # Without a token the card shows dashes. With one, an API error stops the run
    # so that good numbers are never overwritten by empty ones.
    d = fetch_stats(token) if token else {
        "rows": ["–"] * 5, "year": date.today().year, "grade": ("–", 0), "total": "–", "first": None,
        "current": ("–", None, None), "longest": ("–", None, None), "langs": []}
    orange = "#FF9F43"
    panels = [(20, 20, 540, 220), (20, 254, 540, 180), (574, 20, 306, 414)]

    body = heading(46, 58, "Gamitha Harshana's GitHub Stats")
    labels = ["Total Stars Earned", f"Total Commits ({d['year']})", "Total PRs", "Total Issues",
              "Contributed to (last year)"]
    for i, (label, value, color) in enumerate(zip(labels, d["rows"], [CYAN, BLUE, VIOLET, PINK, GREEN])):
        y = 102 + i * 28
        body += (f'<circle cx="51" cy="{y - 5}" r="5" fill="{color}"/>' + text(68, y, label + ":", 15, "#D5E3FA")
                 + text(314, y, value, 15, "#fff", 700))
    level, score = d["grade"]
    ring = 2 * 3.14159 * 52
    body += (f'<circle cx="466" cy="146" r="52" fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="9"/>'
             f'<circle cx="466" cy="146" r="52" fill="none" stroke="url(#accent)" stroke-width="9" stroke-linecap="round" '
             f'stroke-dasharray="{ring * score:.1f} {ring:.1f}" transform="rotate(-90 466 146)" opacity="{1 if score else 0}"/>'
             + text(466, 156, level, 30, "#fff", 800, "middle"))

    span = lambda s: f"{short(s[1])} - {short(s[2])}" if s[1] else "–"
    since = f"{short(d['first'])}, {d['first'].year} - Present" if d["first"] else "–"
    body += ('<path d="M200 278V410M380 278V410" stroke="#fff" stroke-opacity=".2"/>'
             + text(110, 340, d["total"], 34, "#fff", 800, "middle")
             + text(110, 374, "Total Contributions", 14, "#E8F1FF", 400, "middle")
             + text(110, 402, since, 12, "#AFC4E8", 400, "middle")
             + f'<circle cx="290" cy="322" r="40" fill="none" stroke="{orange}" stroke-width="6"/>'
             + '<circle cx="290" cy="282" r="13" fill="#1A2142"/>'
             + f'<path class="f" d="M291 270c2 7 10 10 9 19c-1 6-5 9-10 9s-10-4-10-10c0-5 3-7 5-11c1 3 2 4 4 4c2-3 3-6 2-11z" fill="{orange}"/>'
             + text(290, 333, d["current"][0], 30, "#fff", 800, "middle")
             + text(290, 390, "Current Streak", 14, orange, 700, "middle")
             + text(290, 414, span(d["current"]), 12, "#AFC4E8", 400, "middle")
             + text(470, 340, d["longest"][0], 34, "#fff", 800, "middle")
             + text(470, 374, "Longest Streak", 14, "#E8F1FF", 400, "middle")
             + text(470, 402, span(d["longest"]), 12, "#AFC4E8", 400, "middle"))

    body += heading(600, 58, "Most Used Languages")
    colors = [CYAN, BLUE, VIOLET, PINK, GREEN, "#FF9F43", "#F7DF1E", "#B8C7E6"]
    for i, ((name, pct), color) in enumerate(zip(d["langs"], colors)):
        y = 98 + i * 41
        body += (text(600, y, name, 13, "#D5E3FA") + text(854, y, f"{pct:.2f}%", 13, "#fff", 600, "end")
                 + f'<rect x="600" y="{y + 8}" width="254" height="8" rx="4" fill="#fff" fill-opacity=".14"/>'
                 + f'<rect x="600" y="{y + 8}" width="{max(8, 2.54 * pct):.1f}" height="8" rx="4" fill="{color}"/>')
    if not d["langs"]:
        body += (text(600, 104, "Run the “Update profile cards”", 14, "#AFC4E8")
                 + text(600, 126, "workflow to load live data.", 14, "#AFC4E8"))

    css = ".f{animation:flame 1.2s ease-in-out infinite}@keyframes flame{50%{opacity:.55}}"
    card("stats", 900, 454, panels, body,
         [(70, 40, 80, CYAN), (420, 430, 100, VIOLET), (860, 60, 90, BLUE), (600, 250, 60, PINK)],
         f"GitHub stats: {d['total']} total contributions, current streak {d['current'][0]}, "
         f"longest streak {d['longest'][0]}", css)


def buttons():
    for name, label, color in [("linkedin", "LinkedIn", BLUE), ("facebook", "Facebook", VIOLET), ("portfolio", "Portfolio", CYAN)]:
        body = (f'<circle cx="52" cy="32" r="5" fill="{color}"/>' + text(110, 38, label, 17, "#fff", 700, "middle")
                + text(166, 38, "↗", 17, "#BFD4F5", 700, "middle"))
        card(name, 220, 64, [(8, 8, 204, 48)], body, [(30, 50, 40, color), (190, 10, 45, CYAN)], label, radius=18)


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for build in (header, about, skills, stats, buttons):
        build()
    print("Cards written to", ASSETS)
