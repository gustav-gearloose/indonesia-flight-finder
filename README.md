# Indonesia Flight Finder

Search for flights from **Billund (BLL)**, **Copenhagen (CPH)**, and **Hamburg (HAM)** to **Jakarta (CGK/HLP)** and **Bali (DPS)** — including **hidden-city ticketing** opportunities.

Data comes from Google Flights via the [`fast-flights`](https://github.com/AWeirdDev/flights) Python library. No API key needed.

---

## Requirements

- Python 3.9+
- [uv](https://docs.astral.sh/uv/) — `curl -LsSf https://astral.sh/uv/install.sh | sh`
- The [`flights` Claude skill](https://skills.sh/tychohq/agent-skills/flights) installed:
  ```bash
  npx skills add tychohq/agent-skills@flights -g -y
  ```

---

## Usage

```bash
# Search all origins → all destinations on a single date
python search.py --date 2026-09-01

# Search specific origins only
python search.py --date 2026-09-01 --origins CPH HAM

# Search only Bali, across 3 consecutive days
python search.py --date 2026-09-01 --dest DPS --days 3

# Include hidden-city checks (book Jakarta, exit at Bali — or vice versa)
python search.py --date 2026-09-01 --hidden-city

# Full run: all origins, all dates, hidden city
python search.py --date 2026-09-01 --days 5 --hidden-city
```

---

## What is "hidden city" ticketing?

Airlines sometimes price **BLL → CGK** cheaper than **BLL → DPS**, even when the BLL→CGK routing has a stopover *in Bali (DPS)*. In that case you can:

1. Buy the BLL → CGK ticket.
2. Board the plane, exit at DPS (the layover), and skip the DPS→CGK leg.

**Rules:**
- One-way tickets only (return legs will be cancelled if you skip a segment).
- No checked luggage (it will continue to CGK).
- Perfectly legal, but against most airlines' Terms of Service — don't do it every trip on the same airline.
- Works best on budget carriers and routes where the final leg is short/cheap.

The `--hidden-city` flag in this tool searches the *booked* destination and lets you compare prices side by side. It does not automatically confirm whether your specific routing actually goes via the desired layover — verify that on the Google Flights link printed in the output.

---

## Airport codes

| Code | Airport |
|------|---------|
| BLL  | Billund Airport |
| CPH  | Copenhagen Airport (Kastrup) |
| HAM  | Hamburg Airport |
| CGK  | Jakarta Soekarno-Hatta |
| HLP  | Jakarta Halim Perdanakusuma |
| DPS  | Bali Ngurah Rai (Denpasar) |

---

## With Claude Code (AI-assisted search)

This repo ships with a `.claude/` config so Claude Code can drive searches interactively. Open the repo in Claude Code and ask:

> "Find the cheapest flights from Scandinavia to Bali in September, including hidden-city options"

Claude will invoke the `flights` skill directly and compare results.
