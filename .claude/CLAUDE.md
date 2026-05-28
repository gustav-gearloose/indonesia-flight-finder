# Indonesia Flight Finder

This repo finds flights from Billund (BLL), Copenhagen (CPH), Hamburg (HAM) to Jakarta (CGK/HLP) and Bali (DPS).

## How to search

Use the `flights` skill (already installed globally) or run `search.py` directly.

**Via skill:**
```
/flights BLL DPS 2026-09-01
```

**Via script:**
```bash
python search.py --date 2026-09-01 --hidden-city
```

## Hidden city strategy
When asked about hidden-city flights, explain:
- Book a ticket to a further destination where the real target is a layover
- Exit at the layover — don't take the connecting leg
- Compare: direct BLL→DPS price vs BLL→CGK price (where DPS is the stopover)
- Always print both prices side by side so the user can judge

## Key airport codes
BLL=Billund, CPH=Copenhagen, HAM=Hamburg, CGK=Jakarta, HLP=Jakarta Halim, DPS=Bali

## Skill location
The flights search script lives at: ~/.agents/skills/flights/scripts/flights-search
Run with: uvx --with fast-flights python3 ~/.agents/skills/flights/scripts/flights-search <origin> <dest> <date> --link
