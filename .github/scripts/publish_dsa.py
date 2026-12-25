import datetime
import json
import os
import pathlib
import shutil
import urllib.request
import zoneinfo

ROOT = pathlib.Path(__file__).resolve().parents[2]
IST = zoneinfo.ZoneInfo("Asia/Kolkata")


def set_output(published):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"published={'true' if published else 'false'}\n")


def notify_queue_empty():
    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        print("queue empty; no GitHub context to open an issue")
        return
    title = "Queue empty: add more DSA concepts"
    api = f"https://api.github.com/repos/{repo}/issues"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
    }
    try:
        req = urllib.request.Request(api + "?state=open&per_page=100", headers=headers)
        with urllib.request.urlopen(req) as r:
            open_issues = json.load(r)
        if any(i["title"] == title for i in open_issues):
            print("queue empty; reminder issue already open")
            return
        payload = {
            "title": title,
            "body": "The `_queue/` folder is empty, so the twice-daily workflow has nothing to publish.\n\n"
            "Add more markdown concept files there (e.g. `25-your-topic.md`) to resume.",
        }
        req = urllib.request.Request(
            api, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST"
        )
        urllib.request.urlopen(req)
        print("queue empty; opened reminder issue")
    except Exception as exc:
        print("could not open reminder issue:", exc)


def replace_block(body, start, end, inner):
    a = body.index(start) + len(start)
    b = body.index(end)
    return body[:a] + "\n" + inner + "\n" + body[b:]


now = datetime.datetime.now(IST)
today = now.date()
stamp = now.strftime("%Y-%m-%d %H:%M IST")

queue = ROOT / "_queue"
pending = sorted(queue.glob("*.md")) if queue.exists() else []
if not pending:
    notify_queue_empty()
    set_output(False)
    raise SystemExit(0)

src = pending[0]
name = src.name
num = name.split("-", 1)[0]
title = next(
    (line[2:].strip() for line in src.read_text(encoding="utf-8").splitlines() if line.startswith("# ")),
    src.stem,
)

log = ROOT / "log.md"
text = log.read_text(encoding="utf-8") if log.exists() else "# Daily Log\n"
first = None
entries = 0
for line in text.splitlines():
    if line.startswith("- `"):
        entries += 1
        if first is None:
            first = datetime.date.fromisoformat(line[3:13])
if first is None:
    first = today
day = (today - first).days + 1

dsa = ROOT / "dsa"
dsa.mkdir(exist_ok=True)
shutil.move(str(src), str(dsa / name))

link = f"dsa/{name}"
entry = f"- `{stamp}` — Day {day}, #{entries + 1}: [{title}]({link})\n"
if not text.endswith("\n"):
    text += "\n"
log.write_text(text + entry, encoding="utf-8")

readme = ROOT / "README.md"
body = readme.read_text(encoding="utf-8")
stats = "\n".join(
    [
        f"- **Day:** {day}",
        f"- **Published:** {entries + 1}",
        f"- **Upcoming:** {len(pending) - 1}",
        f"- **Started:** {first.isoformat()}",
        f"- **Last publish:** {stamp}",
    ]
)
body = replace_block(body, "<!-- STATS:START -->", "<!-- STATS:END -->", stats)

row = f"| {num} | [{title}]({link}) | {stamp} |"
a = body.index("<!-- INDEX:START -->") + len("<!-- INDEX:START -->")
b = body.index("<!-- INDEX:END -->")
inner = body[a:b].strip("\n")
body = body[:a] + "\n" + inner + "\n" + row + "\n" + body[b:]
readme.write_text(body, encoding="utf-8")

with open("/tmp/commit_msg.txt", "w", encoding="utf-8") as f:
    f.write(f"dsa: {title} ({stamp})\n")
set_output(True)
