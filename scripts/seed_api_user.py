#!/usr/bin/env python3
import argparse
import json
import sys

import httpx


def main() -> int:
    parser = argparse.ArgumentParser(description="Seed an API user through admin endpoint.")
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--admin-key", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--email", required=True)
    parser.add_argument(
        "--scopes",
        default="shakti:invoke",
        help="Comma-separated scope list. Example: shakti:invoke,shakti:move",
    )
    args = parser.parse_args()

    scopes = [scope.strip() for scope in args.scopes.split(",") if scope.strip()]
    payload = {"name": args.name, "email": args.email, "scopes": scopes}

    try:
        response = httpx.post(
            f"{args.base_url.rstrip('/')}/admin/users",
            headers={"X-Admin-Key": args.admin_key},
            json=payload,
            timeout=15,
        )
        response.raise_for_status()
    except httpx.HTTPError as exc:
        print(f"Failed to seed user: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(response.json(), indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
