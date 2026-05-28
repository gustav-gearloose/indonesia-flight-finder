#!/usr/bin/env python3
"""
Indonesia Flight Finder
Generates Google Flights search URLs for routes from
Billund (BLL), Copenhagen (CPH), Hamburg (HAM)
to Jakarta (CGK/HLP) and Bali (DPS).

Also shows "hidden city" opportunities: book a ticket to a further
destination where your actual target city is the layover — then just
exit at the layover. Can be significantly cheaper on some routes.

No API key required — opens Google Flights URLs in your browser.
"""

import argparse
import webbrowser
from datetime import datetime, timedelta
from itertools import product
from urllib.parse import urlencode

ORIGINS = {
    "BLL": "Billund",
    "CPH": "Copenhagen",
    "HAM": "Hamburg",
}

DESTINATIONS = {
    "CGK": "Jakarta (Soekarno-Hatta)",
    "HLP": "Jakarta (Halim)",
    "DPS": "Bali (Denpasar)",
}

# For hidden-city: pairs of (actual_destination, booked_destination)
# The idea: book origin→booked_dest, exit at actual_dest (the layover).
HIDDEN_CITY_PAIRS = [
    ("DPS", "CGK"),  # Want Bali? Book Jakarta — if the plane stops in Bali first
    ("CGK", "DPS"),  # Want Jakarta? Book Bali — if the plane stops in Jakarta first
]


def google_flights_url(origin: str, destination: str, date: str) -> str:
    """Build a Google Flights one-way search URL."""
    # Google Flights deep-link format
    base = "https://www.google.com/travel/flights"
    params = {
        "q": f"Flights from {origin} to {destination} on {date}",
        "curr": "EUR",
    }
    return f"{base}?{urlencode(params)}"


def google_flights_direct_url(origin: str, destination: str, date: str) -> str:
    """
    Build a more direct Google Flights URL using the /flights/#flt= format.
    This drops the user straight into the search results.
    """
    date_fmt = datetime.strptime(date, "%Y-%m-%d").strftime("%Y-%m-%d")
    return (
        f"https://www.google.com/travel/flights/search"
        f"?tfs=CBwQAhooagcIARIDQkxMEgoyMDI2LTA5LTAxGgtaAggBKgNDR0sYAzABQhAIAhIEQ0dLGgNCTEwyAxAA"
        f"&tfu=EgYIARACGAA"
        # Simpler readable fallback:
        f"&q={origin}+to+{destination}+{date_fmt}"
    )


def kiwi_url(origin: str, destination: str, date: str) -> str:
    """Kiwi.com is better for hidden-city / unusual routing searches."""
    date_fmt = datetime.strptime(date, "%Y-%m-%d").strftime("%d/%m/%Y")
    return (
        f"https://www.kiwi.com/en/search/results"
        f"/{origin.lower()}-airport/{destination.lower()}-airport"
        f"/{date_fmt}/no-return"
        f"?currency=EUR&adults=1&price[]=0,99999"
    )


def skiplagged_url(origin: str, destination: str, date: str) -> str:
    """Skiplagged specialises in hidden-city tickets."""
    return (
        f"https://skiplagged.com/flights"
        f"/{origin}/{destination}/{date}"
    )


def print_route(origin: str, dest: str, date: str, hidden: bool = False, label: str = "") -> None:
    tag = f"  [HIDDEN CITY — exit at {label}]" if hidden else ""
    print(f"\n  {ORIGINS.get(origin, origin)} ({origin}) → {DESTINATIONS.get(dest, dest)} ({dest})  |  {date}{tag}")
    print(f"    Google Flights : {google_flights_url(origin, dest, date)}")
    print(f"    Kiwi.com       : {kiwi_url(origin, dest, date)}")
    if hidden:
        print(f"    Skiplagged     : {skiplagged_url(origin, dest, date)}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate flight search URLs for Indonesia trips (Jakarta / Bali).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python search.py --date 2026-09-01
  python search.py --date 2026-09-01 --origins CPH HAM
  python search.py --date 2026-09-01 --dest DPS --days 3
  python search.py --date 2026-09-01 --hidden-city
  python search.py --date 2026-09-01 --days 5 --hidden-city --open
        """,
    )
    parser.add_argument("--date", required=True, help="Departure date (YYYY-MM-DD)")
    parser.add_argument(
        "--days", type=int, default=1,
        help="Check this many consecutive days from --date (default: 1)"
    )
    parser.add_argument(
        "--origins", nargs="+", default=list(ORIGINS.keys()),
        choices=list(ORIGINS.keys()),
        help="Origin airports (default: BLL CPH HAM)"
    )
    parser.add_argument(
        "--dest", nargs="+", default=list(DESTINATIONS.keys()),
        choices=list(DESTINATIONS.keys()),
        help="Destination airports (default: CGK HLP DPS)"
    )
    parser.add_argument(
        "--hidden-city", action="store_true",
        help="Also show hidden-city ticket opportunities"
    )
    parser.add_argument(
        "--open", action="store_true",
        help="Open all Google Flights URLs in your browser automatically"
    )

    args = parser.parse_args()

    base_date = datetime.strptime(args.date, "%Y-%m-%d")
    dates = [(base_date + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(args.days)]

    print("=" * 70)
    print("  INDONESIA FLIGHT FINDER")
    print("=" * 70)
    print(f"  Origins      : {', '.join(f'{k} ({v})' for k, v in ORIGINS.items() if k in args.origins)}")
    print(f"  Destinations : {', '.join(f'{k} ({v})' for k, v in DESTINATIONS.items() if k in args.dest)}")
    print(f"  Date(s)      : {', '.join(dates)}")
    if args.hidden_city:
        print("  Hidden city  : YES — also checking cheaper routing hacks")
    print("=" * 70)

    for date in dates:
        print(f"\n{'━'*70}")
        print(f"  DIRECT ROUTES  |  {date}")
        print(f"{'━'*70}")
        for origin, dest in product(args.origins, args.dest):
            print_route(origin, dest, date)
            if args.open:
                webbrowser.open(google_flights_url(origin, dest, date))

        if args.hidden_city:
            print(f"\n{'━'*70}")
            print(f"  HIDDEN CITY OPTIONS  |  {date}")
            print("""
  Book a ticket to the BOOKED destination below, but exit the plane at
  the LAYOVER city (your actual destination). The ticket can be cheaper
  because the airline prices the full route lower than just the first leg.

  Rules:
  - One-way tickets only (return will be cancelled if you skip a segment)
  - No checked luggage (continues to booked destination)
  - Legal but against most airlines' ToS — don't abuse it
  - Verify on Skiplagged that the route actually stops where you want
""" + "━"*70)
            for origin in args.origins:
                for actual_dest, booked_dest in HIDDEN_CITY_PAIRS:
                    if actual_dest in args.dest or booked_dest in args.dest:
                        print_route(
                            origin, booked_dest, date,
                            hidden=True,
                            label=f"{actual_dest} ({DESTINATIONS.get(actual_dest, '')})"
                        )
                        if args.open:
                            webbrowser.open(skiplagged_url(origin, booked_dest, date))

    print("\n" + "=" * 70)
    print("  Tip: Skiplagged.com is the best tool for hidden-city searches.")
    print("  Kiwi.com also finds unusual multi-leg combinations cheaply.")
    print("=" * 70)


if __name__ == "__main__":
    main()
