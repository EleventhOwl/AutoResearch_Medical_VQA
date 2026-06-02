from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from urllib.error import HTTPError, URLError


OPENALEX_ENDPOINT = "https://api.openalex.org/works"
SEMANTIC_SCHOLAR_ENDPOINT = "https://api.semanticscholar.org/graph/v1/paper/search"


def get_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "AutoResearch/0.1"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def search_openalex(query: str, limit: int) -> list[dict]:
    params = urllib.parse.urlencode(
        {
            "search": query,
            "per-page": limit,
            "select": "id,display_name,publication_year,doi,primary_location,authorships",
        }
    )
    data = get_json(f"{OPENALEX_ENDPOINT}?{params}")
    results = []
    for item in data.get("results", []):
        authors = [
            authorship.get("author", {}).get("display_name")
            for authorship in item.get("authorships", [])
            if authorship.get("author", {}).get("display_name")
        ]
        source = item.get("primary_location") or {}
        results.append(
            {
                "source": "OpenAlex",
                "title": item.get("display_name"),
                "year": item.get("publication_year"),
                "doi": item.get("doi"),
                "url": (source.get("landing_page_url") if source else None) or item.get("id"),
                "authors": authors[:6],
            }
        )
    return results


def search_semantic_scholar(query: str, limit: int) -> list[dict]:
    params = urllib.parse.urlencode(
        {
            "query": query,
            "limit": limit,
            "fields": "title,year,authors,url,externalIds",
        }
    )
    data = get_json(f"{SEMANTIC_SCHOLAR_ENDPOINT}?{params}")
    results = []
    for item in data.get("data", []):
        external_ids = item.get("externalIds") or {}
        results.append(
            {
                "source": "Semantic Scholar",
                "title": item.get("title"),
                "year": item.get("year"),
                "doi": external_ids.get("DOI"),
                "arxiv": external_ids.get("ArXiv"),
                "url": item.get("url"),
                "authors": [author.get("name") for author in item.get("authors", [])[:6]],
            }
        )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch candidate literature from real scholarly APIs.")
    parser.add_argument("query", help="Search query, for example: medical visual question answering")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--output", default="data/literature_candidates.json")
    args = parser.parse_args()

    candidates: dict[str, object] = {"query": args.query, "errors": []}
    for name, search in [
        ("openalex", search_openalex),
        ("semantic_scholar", search_semantic_scholar),
    ]:
        try:
            candidates[name] = search(args.query, args.limit)
        except (HTTPError, URLError, TimeoutError) as error:
            candidates[name] = []
            candidates["errors"].append(
                {
                    "source": name,
                    "message": str(error),
                    "note": "Retry later or use another verified source before adding citations.",
                }
            )

    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(candidates, handle, ensure_ascii=False, indent=2)

    print(f"Wrote literature candidates to {args.output}")
    if candidates["errors"]:
        print("Some sources failed; see errors in the output JSON.")


if __name__ == "__main__":
    main()
