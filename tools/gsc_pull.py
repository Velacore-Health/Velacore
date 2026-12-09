"""Read-only Search Console pull for velacorehealth.com.

Uses Dourado's read-only pass in .secrets/gsc-token.json if present, else
the robot key in .secrets/gsc-key.json; git ignores both. Read-only scope. It can never change anything in Search Console.
Run from the repo root WITHOUT -I, because google-auth lives in the user
site-packages:  python tools/gsc_pull.py [days]
Writes CSV files to _audit/gsc/, which git ignores, and prints a summary.
"""
import csv
import datetime as dt
import os
import sys

from google.auth.transport.requests import AuthorizedSession
from google.oauth2 import credentials as user_credentials
from google.oauth2 import service_account

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = os.path.join(ROOT, ".secrets", "gsc-key.json")
TOKEN = os.path.join(ROOT, ".secrets", "gsc-token.json")
OUT = os.path.join(ROOT, "_audit", "gsc")
SITE = "sc-domain:velacorehealth.com"
SCOPE = ["https://www.googleapis.com/auth/webmasters.readonly"]
API = "https://searchconsole.googleapis.com/webmasters/v3"


def session():
    # Dourado's own read-only pass from tools/gsc_auth.py wins; the robot key
    # is the fallback, blocked by Google's "email not found" bug since 2026.
    if os.path.exists(TOKEN):
        creds = user_credentials.Credentials.from_authorized_user_file(TOKEN, SCOPE)
    else:
        creds = service_account.Credentials.from_service_account_file(KEY, scopes=SCOPE)
    return AuthorizedSession(creds)


def sites(s):
    r = s.get(f"{API}/sites")
    r.raise_for_status()
    return [x["siteUrl"] for x in r.json().get("siteEntry", [])]


def query(s, start, end, dims, search_type="web"):
    rows, offset = [], 0
    url = f"{API}/sites/{SITE.replace(':', '%3A')}/searchAnalytics/query"
    while True:
        body = {"startDate": start, "endDate": end, "dimensions": dims,
                "type": search_type, "rowLimit": 25000, "startRow": offset}
        r = s.post(url, json=body)
        r.raise_for_status()
        batch = r.json().get("rows", [])
        rows += batch
        if len(batch) < 25000:
            return rows
        offset += 25000


def save(name, dims, rows):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(dims + ["clicks", "impressions", "ctr", "position"])
        for r in rows:
            w.writerow(r["keys"] + [r["clicks"], r["impressions"],
                                    round(r["ctr"], 4), round(r["position"], 1)])
    return path


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 90
    end = dt.date.today() - dt.timedelta(days=2)
    start = end - dt.timedelta(days=days - 1)
    s = session()
    owned = sites(s)
    if SITE not in owned:
        print(f"Signed in to Google, but no access to {SITE} yet.")
        print("Sites it can see:", owned or "none")
        print("Run python tools/gsc_auth.py to sign in again, read only.")
        sys.exit(2)
    a, b = start.isoformat(), end.isoformat()
    sets = {
        "queries.csv": ["query"],
        "pages.csv": ["page"],
        "query_page.csv": ["query", "page"],
        "daily.csv": ["date"],
        "countries.csv": ["country"],
        "devices.csv": ["device"],
    }
    print(f"Search Console, {a} to {b}")
    for name, dims in sets.items():
        rows = query(s, a, b, dims)
        save(name, dims, rows)
        print(f"  {name}: {len(rows)} rows")
    total = query(s, a, b, [])
    if total:
        t = total[0]
        print(f"Totals: {t['clicks']} clicks, {t['impressions']} impressions, "
              f"average position {t['position']:.1f}")
    near = [r for r in query(s, a, b, ["query"]) if 8 <= r["position"] <= 20]
    near.sort(key=lambda r: -r["impressions"])
    print("Searches in positions 8 to 20, most seen first:")
    for r in near[:15]:
        print(f"  {r['keys'][0]}: {r['impressions']} seen, position {r['position']:.1f}")


if __name__ == "__main__":
    main()
