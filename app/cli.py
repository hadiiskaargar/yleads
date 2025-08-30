import argparse
from pathlib import Path

from .source.yelp.strategy import scrape as scrape_yelp_html
from .source.yelp_fusion.strategy import fetch as fetch_yelp_api
from .storage.csv import save_csv

def main():
    parser = argparse.ArgumentParser(prog="yleads")
    parser.add_argument("--term", required=True)
    parser.add_argument("--loc", required=True)
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--out", default="leads.csv")
    parser.add_argument("--provider", choices=["yelp_html", "yelp_api"], default="yelp_api")
    args = parser.parse_args()

    items = fetch_yelp_api(args.term, args.loc, args.limit) if args.provider == "yelp_api" \
            else scrape_yelp_html(args.term, args.loc, args.limit)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    save_csv(items, args.out)
    print(f"Saved {len(items)} leads → {args.out}")

if __name__ == "__main__":
    main()
