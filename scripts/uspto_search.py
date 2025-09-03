"""Simple client to search USPTO patent publications.

This script queries the USPTO Industrial Design API to fetch patent
publication data matching a search term.
"""
from __future__ import annotations

import argparse
import requests

API_URL = "https://developer.uspto.gov/ibd-api/v1/application/publications"


def search_patents(query: str, limit: int = 10, from_date: str | None = None, to_date: str | None = None):
    """Search published patents using the USPTO IBD API.

    Parameters
    ----------
    query: str
        Text to search for in patent metadata.
    limit: int, optional
        Maximum number of records to return.
    from_date: str, optional
        ISO formatted start publication date (YYYY-MM-DD).
    to_date: str, optional
        ISO formatted end publication date (YYYY-MM-DD).
    """
    params = {
        "searchText": query,
        "rows": limit,
        "start": 0,
    }
    if from_date:
        params["publicationFromDate"] = from_date
    if to_date:
        params["publicationToDate"] = to_date

    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json().get("results", [])


def main() -> None:
    parser = argparse.ArgumentParser(description="Search USPTO patent publications")
    parser.add_argument("query", help="search query text")
    parser.add_argument("--limit", type=int, default=10, help="maximum results to return")
    parser.add_argument("--from-date", dest="from_date", help="start publication date (YYYY-MM-DD)")
    parser.add_argument("--to-date", dest="to_date", help="end publication date (YYYY-MM-DD)")
    args = parser.parse_args()

    results = search_patents(args.query, args.limit, args.from_date, args.to_date)

    for res in results:
        patent_no = res.get("patentNumber", "N/A")
        pub_date = res.get("publicationDate", "unknown")
        title = res.get("inventionTitle", "")
        print(f"{patent_no}\t{pub_date}\t{title}")


if __name__ == "__main__":
    main()
