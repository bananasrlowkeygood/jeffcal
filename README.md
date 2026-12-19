# <img alt="jeffcal-icon" src="icon.png" height="60" align="absmiddle"> ‎ ‎ ‎jeffcal

[![GitHub Actions](https://img.shields.io/badge/runs%20on-GitHub%20Actions-4F8CFF?style=flat-square)](.github/workflows/update.yml)
[![Python](https://img.shields.io/badge/Python-3-4F8CFF?style=flat-square)](filter.py)
[![License](https://img.shields.io/badge/license-MIT-4F8CFF?style=flat-square)](LICENSE)

**jeffcal** is the SKMC Master Calendar (JeffMD 2nd Year) with only the events I need. Every hour it pulls the school's calendar feed, drops everything I've hidden, and publishes the rest as a calendar you can subscribe to.

## Subscribe

In Calendar, choose File > New Calendar Subscription and paste:

```
https://bananasrlowkeygood.github.io/jeffcal/jeffmed.ics
```

Pick iCloud as the location so it shows on iPhone too, and set Auto-refresh to every hour.

## What gets hidden

- Sessions for other groups. It keeps clinical skills group C3, CBL group D102 and the CTR SI track.
- Make-ups, "Schedules TBA" placeholders, and break and holiday banners.
- Every event title in `hide.json`.

Anything new that the school adds shows up unless one of these hides it.

## Change what's hidden

Add or remove exact event titles in `hide.json`, or change the groups at the top of `filter.py`. Pushing either file updates the calendar within a minute or two.

The school's feed link is stored as the repository secret `FEED_URL`.

## License

MIT
