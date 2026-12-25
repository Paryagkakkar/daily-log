import datetime
import pathlib
import zoneinfo

IST = zoneinfo.ZoneInfo("Asia/Kolkata")
now = datetime.datetime.now(IST)
today = now.date()

log = pathlib.Path("log.md")
if not log.exists():
    log.write_text("# Daily Log\n", encoding="utf-8")

text = log.read_text(encoding="utf-8")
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

stamp = now.strftime("%Y-%m-%d %H:%M IST")
entry = f"- `{stamp}` — Day {day}, entry #{entries + 1} ({today.strftime('%A')})\n"
if not text.endswith("\n"):
    text += "\n"
log.write_text(text + entry, encoding="utf-8")

readme = pathlib.Path("README.md")
body = readme.read_text(encoding="utf-8")
start, end = "<!-- STATS:START -->", "<!-- STATS:END -->"
stats = "\n".join(
    [
        start,
        f"- **Day:** {day}",
        f"- **Entries:** {entries + 1}",
        f"- **Started:** {first.isoformat()}",
        f"- **Last push:** {stamp}",
        end,
    ]
)
pre = body[: body.index(start)]
post = body[body.index(end) + len(end) :]
readme.write_text(pre + stats + post, encoding="utf-8")
