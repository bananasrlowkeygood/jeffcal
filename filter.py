"""Fetch the SKMC Master Calendar feed and drop the events listed in hide.json."""
import json, os, re, sys, urllib.request

MY_GROUPS = {"C": 3, "D": 102}  # clinical skills group C3, CBL group D102
MY_SI_TRACK = "CTR"
ALWAYS_HIDE = r"Schedules TBA|Make-?up|NO CLASSES IN SESSION"
OUT = "jeffmed.ics"


def title_of(block):
    text = re.sub(r"\r?\n[ \t]", "", block)
    m = re.search(r"^SUMMARY[^:]*:(.*)$", text, re.M)
    t = (m.group(1) if m else "").replace("\\,", ",").replace("\\;", ";").replace("\\\\", "\\")
    return re.sub(r"\s+", " ", t).strip()


def not_my_group(title):
    m = re.search(r"\(Groups? ([A-Z])(\d+)(?:-[A-Z]?(\d+))?\)", title)
    if not m:
        return False
    letter, lo = m.group(1), int(m.group(2))
    hi = int(m.group(3) or lo)
    return not (letter in MY_GROUPS and lo <= MY_GROUPS[letter] <= hi)


def hidden(title, hide):
    if title in hide or not_my_group(title) or re.search(ALWAYS_HIDE, title, re.I):
        return True
    track = re.search(r"\((\w+) Track\)", title)
    return bool(track) and track.group(1) != MY_SI_TRACK


def main():
    hide = set(json.load(open("hide.json")))
    req = urllib.request.Request(os.environ["FEED_URL"], headers={"User-Agent": "Mozilla/5.0 (Macintosh) Calendar"})
    try:
        feed = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    except Exception as e:
        print(f"Feed not reachable, keeping the last copy: {e}")
        return
    if "BEGIN:VCALENDAR" not in feed or "END:VCALENDAR" not in feed:
        print("Feed did not look like a calendar, keeping the last copy")
        return
    nl = "\r\n" if "\r\n" in feed else "\n"
    head = feed.split("BEGIN:VEVENT", 1)[0].split("END:VCALENDAR", 1)[0]
    head = re.sub(r"^(X-WR-CALNAME|REFRESH-INTERVAL|X-PUBLISHED-TTL)[^\n]*\n", "", head, flags=re.M)
    head += nl.join(["X-WR-CALNAME:JeffMed", "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H"]) + nl
    events = re.findall(r"BEGIN:VEVENT.*?END:VEVENT\r?\n?", feed, re.S)
    kept = [e if e.endswith("\n") else e + nl for e in events if not hidden(title_of(e), hide)]
    out = head + "".join(kept) + "END:VCALENDAR" + nl
    stamp = lambda s: re.sub(r"^DTSTAMP:.*$", "", s, flags=re.M)
    if os.path.exists(OUT) and stamp(open(OUT, newline="").read()) == stamp(out):
        print(f"No changes ({len(kept)} of {len(events)} events kept)")
        return
    open(OUT, "w", newline="").write(out)
    print(f"Updated: {len(kept)} of {len(events)} events kept")


if __name__ == "__main__":
    sys.exit(main())
