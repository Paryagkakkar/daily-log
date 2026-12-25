import datetime
import json
import os
import pathlib
import random
import re
import shutil
import urllib.request
import zoneinfo

ROOT = pathlib.Path(__file__).resolve().parents[2]
IST = zoneinfo.ZoneInfo("Asia/Kolkata")

# Push windows (IST): morning 10:00-13:00, evening 18:00-21:00.
MORNING_START, MORNING_END = 10 * 60, 13 * 60
EVENING_START, EVENING_END = 18 * 60, 21 * 60
GRACE_MIN = 15       # allow delayed cron runs shortly after a window closes
TARGET_SPAN = 165    # random target lands in [start, start+165) -> e.g. 10:00-12:44


def pick_target(date, session):
    rng = random.Random(f"{date.isoformat()}-{session}")
    start = MORNING_START if session == "am" else EVENING_START
    return start + rng.randrange(TARGET_SPAN)


def decide(now, am_done, pm_done):
    t = now.hour * 60 + now.minute
    if MORNING_START <= t <= MORNING_END + GRACE_MIN:
        session, done = "am", am_done
    elif EVENING_START <= t <= EVENING_END + GRACE_MIN:
        session, done = "pm", pm_done
    else:
        return False, "outside push windows"
    if done:
        return False, f"{session} lesson already published today"
    target = pick_target(now.date(), session)
    hhmm = f"{target // 60:02d}:{target % 60:02d} IST"
    if t < target:
        return False, f"random target for {session} is {hhmm} — waiting"
    return True, f"target {hhmm} reached"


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
            "Add more markdown files named `<topic>--<NN>-<slug>.md` there (e.g. `arrays--46-some-topic.md`) to resume.",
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


def parse_queue_name(name):
    topic, sep, rest = name.partition("--")
    if not sep:
        return "misc", name, 10**9
    m = re.match(r"(\d+)", rest)
    order = int(m.group(1)) if m else 10**9
    return topic, rest, order


def log_summary(text):
    entries = 0
    first = None
    last_date = None
    am_done = pm_done = False
    for line in text.splitlines():
        if not line.startswith("- `"):
            continue
        entries += 1
        d = datetime.date.fromisoformat(line[3:13])
        if first is None:
            first = d
        last_date = d
    return entries, first, last_date


def main():
    now = datetime.datetime.now(IST)
    today = now.date()
    stamp = now.strftime("%Y-%m-%d %H:%M IST")
    force = os.environ.get("FORCE_PUBLISH") == "true"

    log = ROOT / "log.md"
    text = log.read_text(encoding="utf-8") if log.exists() else "# Daily Log\n"

    am_done = pm_done = False
    for line in text.splitlines():
        if line.startswith("- `") and line[3:13] == today.isoformat():
            mins = int(line[14:16]) * 60 + int(line[17:19])
            if mins < 15 * 60:
                am_done = True
            else:
                pm_done = True

    if force:
        ok, reason = True, "manual dispatch"
    else:
        ok, reason = decide(now, am_done, pm_done)
    print(reason)
    if not ok:
        set_output(False)
        return

    queue = ROOT / "_queue"
    pending = sorted(queue.glob("*.md")) if queue.exists() else []
    if not pending:
        notify_queue_empty()
        set_output(False)
        return

    pending.sort(key=lambda p: parse_queue_name(p.name)[2])
    src = pending[0]
    topic, rest, _ = parse_queue_name(src.name)
    num = rest.split("-", 1)[0]
    title = next(
        (line[2:].strip() for line in src.read_text(encoding="utf-8").splitlines() if line.startswith("# ")),
        src.stem,
    )

    entries, first, last_date = log_summary(text)
    if first is None:
        first = today
    day = (today - first).days + 1

    dest_dir = ROOT / "dsa" / topic
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dest_dir / rest))

    link = f"dsa/{topic}/{rest}"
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

    row = f"| {num} | [{title}]({link}) | {topic} | {stamp} |"
    a = body.index("<!-- INDEX:START -->") + len("<!-- INDEX:START -->")
    b = body.index("<!-- INDEX:END -->")
    inner = body[a:b].strip("\n")
    body = body[:a] + "\n" + inner + "\n" + row + "\n" + body[b:]
    readme.write_text(body, encoding="utf-8")

    with open("/tmp/commit_msg.txt", "w", encoding="utf-8") as f:
        f.write(f"dsa: {title} ({stamp})\n")
    set_output(True)


if __name__ == "__main__":
    main()
