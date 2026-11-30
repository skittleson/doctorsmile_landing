#!/usr/bin/env python3
"""Daily traffic brief for doctorsmile.com + doctorsmileonline.com.

Gathers, prints to stdout:
  1. GA4 property 446120868 "Dr Smile Online" (same openhands-ga service
     account as the DCTM brief): totals split by hostname, top pages per
     domain, sources, 7-day trend, 404s.
  2. GSC search analytics for https://doctorsmileonline.com/ (top queries,
     28d). doctorsmile.com is NOT a verified GSC property — noted, skipped.
  3. Deploy status: last commits + GitHub Pages build for
     skittleson/doctorsmile_landing (gh cli).
  4. Uptime: HTTP checks of both live sites.

Run with deps (system python lacks google-auth/requests):
  cd /root/doctorsmile_landing && uv run --with google-auth --with requests python3 scripts/daily-brief.py [--days 7]

GA4 creds: ~/Downloads/openhands-504318-3d63c8d71360.json (override GA4_CREDS_PATH).
GSC: ADC at ~/.config/gcloud/application_default_credentials.json, quota
project gsc-audit-doctorsmile-2026 (same as DoCodeThatMatters/scripts/gsc-token.mjs).
Exit 0 even when a section fails; each failing section prints its reason.
"""
import argparse
import json
import os
import ssl
import subprocess
import sys
import urllib.parse
import urllib.request
from datetime import datetime

CRED_PATH = os.environ.get(
    "GA4_CREDS_PATH", os.path.expanduser("~/Downloads/openhands-504318-3d63c8d71360.json")
)
PROPERTY = "properties/" + os.environ.get("GA4_PROPERTY_ID", "446120868")
API = "https://analyticsdata.googleapis.com/v1beta"
GA_SCOPES = ["https://www.googleapis.com/auth/analytics.readonly"]
ADC_PATH = os.path.expanduser("~/.config/gcloud/application_default_credentials.json")
GSC_QUOTA_PROJECT = os.environ.get("GSC_QUOTA_PROJECT", "gsc-audit-doctorsmile-2026")
GSC_SITE = "https://doctorsmileonline.com/"
DOMAINS = ("doctorsmile.com", "doctorsmileonline.com")
GH_REPO = "skittleson/doctorsmile_landing"

HOST_FILTER = {
    "filter": {
        "fieldName": "hostName",
        "inListFilter": {"values": list(DOMAINS)},
    }
}


def section(title):
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# ---------------------------------------------------------------- GA4 ------
def ga4_token():
    from google.oauth2 import service_account
    from google.auth.transport.requests import Request

    c = service_account.Credentials.from_service_account_file(CRED_PATH, scopes=GA_SCOPES)
    c.refresh(Request())
    return c.token


def ga4_report(token, dimensions, metrics, start, limit=10, order_metric=None, order_dim=None, dim_filter=None):
    body = {
        "dateRanges": [{"startDate": start, "endDate": "today"}],
        "dimensions": [{"name": d} for d in dimensions],
        "metrics": [{"name": m} for m in metrics],
        "limit": limit,
    }
    if dim_filter:
        body["dimensionFilter"] = dim_filter
    if order_metric:
        body["orderBys"] = [{"metric": {"metricName": order_metric}, "desc": True}]
    if order_dim:
        body["orderBys"] = [{"dimension": {"dimensionName": order_dim}, "desc": False}]
    req = urllib.request.Request(
        f"{API}/{PROPERTY}:runReport",
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)


def ga4_rows(data):
    out = []
    for r in data.get("rows", []):
        dv = [x.get("value", "") for x in r.get("dimensionValues", [])]
        mv = [x.get("value", "") for x in r.get("metricValues", [])]
        out.append((dv, mv))
    return out


def run_ga4(days):
    section(f"GA4 traffic — last {days} days ({' + '.join(DOMAINS)})")
    try:
        token = ga4_token()
        rows = ga4_rows(ga4_report(token, ["hostName"],
                                   ["screenPageViews", "totalUsers", "sessions", "engagementRate"],
                                   f"{days}daysAgo", limit=20, order_metric="sessions"))
        print("Per domain (property also carries the branch domains):")
        for dv, mv in rows:
            mark = " *" if dv[0] in DOMAINS else ""
            print(f"  {dv[0]:<26} pv {mv[0]:>6}  users {mv[1]:>6}  sess {mv[2]:>6}  eng {float(mv[3])*100:.1f}%{mark}")
        print("  (* = the two domains this brief covers)")
        rows = ga4_rows(ga4_report(token, ["date", "hostName"], ["totalUsers"], f"{days}daysAgo",
                                   limit=100, order_dim="date", dim_filter=HOST_FILTER))
        print("\nDaily users (doctorsmile.com / doctorsmileonline.com):")
        by_date = {}
        for dv, mv in rows:
            by_date.setdefault(dv[0], {})[dv[1]] = mv[0]
        for d in sorted(by_date):
            a = by_date[d].get("doctorsmile.com", "-")
            b = by_date[d].get("doctorsmileonline.com", "-")
            print(f"  {d}  {a:>5}  {b:>5}")
        for host in DOMAINS:
            filt = {"filter": {"fieldName": "hostName", "stringFilter": {"matchType": "EXACT", "value": host}}}
            rows = ga4_rows(ga4_report(token, ["pagePath"], ["screenPageViews", "totalUsers"],
                                       f"{days}daysAgo", limit=8, order_metric="screenPageViews", dim_filter=filt))
            print(f"\nTop pages — {host}:")
            for dv, mv in rows:
                print(f"  {mv[0]:>6} pv {mv[1]:>5} u  {dv[0][:60]}")
            rows = ga4_rows(ga4_report(token, ["sessionSource", "sessionMedium"], ["totalUsers"],
                                       f"{days}daysAgo", limit=8, order_metric="totalUsers", dim_filter=filt))
            print(f"Sources — {host}:")
            for dv, mv in rows:
                print(f"  {mv[0]:>5} u  {dv[0]} / {dv[1]}")
        rows = ga4_rows(ga4_report(token, ["pagePathPlusQueryString"], ["screenPageViews"],
                                   f"{days}daysAgo", limit=10, order_metric="screenPageViews",
                                   dim_filter=HOST_FILTER))
        notfound = [(dv, mv) for dv, mv in rows if "404" in dv[0] or "not found" in dv[0].lower()]
        print("\n404s (top):" if notfound else "\n404s: none in top paths")
        for dv, mv in notfound:
            print(f"  {mv[0]:>6} pv  {dv[0][:70]}")
    except Exception as e:
        print(f"  GA4 FAILED: {type(e).__name__}: {e}")
        if "credentials" in str(e).lower() or "default" in str(e).lower():
            print("  Check GA4_CREDS_PATH — creds live in ~/Downloads/openhands-504318-*.json")


# --------------------------------------------------------------- GSC -------
def gsc_token():
    adc = json.load(open(ADC_PATH))
    body = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "client_id": adc["client_id"],
        "client_secret": adc["client_secret"],
        "refresh_token": adc["refresh_token"],
    }).encode()
    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=body,
                                 headers={"content-type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=30) as r:
        tok = json.load(r)["access_token"]
    return tok


def run_gsc():
    section(f"GSC — {GSC_SITE} (28d). doctorsmile.com is not a verified property.")
    try:
        tok = gsc_token()
        from datetime import timedelta
        end = datetime.now() - timedelta(days=3)
        start = end - timedelta(days=28)
        body = json.dumps({"startDate": start.strftime("%Y-%m-%d"), "endDate": end.strftime("%Y-%m-%d"),
                           "rowLimit": 15, "dimensions": ["query"]}).encode()
        url = urllib.parse.quote(GSC_SITE, safe="")
        req = urllib.request.Request(
            f"https://www.googleapis.com/webmasters/v3/sites/{url}/searchAnalytics/query",
            data=body, headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json",
                                "x-goog-user-project": GSC_QUOTA_PROJECT})
        with urllib.request.urlopen(req, timeout=45) as r:
            data = json.load(r)
        rows = data.get("rows", [])
        print(f"Top queries ({len(rows)}):")
        for row in rows:
            k = row["keys"][0]
            print(f"  {row['clicks']:>4} c {row['impressions']:>6} i  ctr {row['ctr']*100:4.1f}%  pos {row['position']:4.1f}  {k[:50]}")
    except Exception as e:
        print(f"  GSC FAILED: {type(e).__name__}: {e} — ADC expired? Check ~/.config/gcloud.")


# ----------------------------------------------------- deployments ---------
def gh_api(path):
    """GET a GitHub API path using the token from ~/.git-credentials (gh cli absent here)."""
    import netrc  # noqa: F401  (kept for clarity; creds come from store file)
    token = None
    cred_file = os.path.expanduser("~/.git-credentials")
    if os.path.exists(cred_file):
        for line in open(cred_file):
            p = urllib.parse.urlparse(line.strip())
            if p.hostname == "github.com" and p.password:
                token = urllib.parse.unquote(p.password)
                break
    req = urllib.request.Request(f"https://api.github.com{path}", headers={
        "Authorization": f"Bearer {token}" if token else "",
        "Accept": "application/vnd.github+json", "User-Agent": "daily-brief/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def run_deploys():
    section(f"Deploy — {GH_REPO}")
    try:
        commits = gh_api(f"/repos/{GH_REPO}/commits?per_page=5")
        print("Last commits:")
        for c in commits:
            print(f"  {c['sha'][:7]} {c['commit']['author']['date'][:16]} {c['commit']['message'].splitlines()[0]}")
    except Exception as e:
        print(f"  commits FAILED: {type(e).__name__}: {e}")
    try:
        b = gh_api(f"/repos/{GH_REPO}/pages/builds/latest")
        print(f"Pages build: {b.get('status')}  {str(b.get('commit',''))[:7]}  {b.get('created_at')}")
    except Exception as e:
        # Custom-domain Pages (doctorsmile.com) has no build API for the repo; fall back to live check.
        print(f"Pages build API: n/a ({e}) — custom-domain deploy, see live checks.")


# ------------------------------------------------------------- uptime ------
def run_uptime():
    section("Live-site checks")
    urls = [
        "https://doctorsmile.com/",
        "https://www.doctorsmile.com/",
        "https://doctorsmileonline.com/",
        "https://doctorsmileonline.com/sitemap.xml",
        "https://doctorsmileonline.com/robots.txt",
        "https://skittleson.github.io/doctorsmile_landing/",
    ]
    lenient = ssl.create_default_context()
    lenient.check_hostname = False  # report status even on cert-name mismatch (known: www.doctorsmile.com)
    for u in urls:
        req = urllib.request.Request(u, headers={"User-Agent": "daily-brief/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                print(f"  {r.status}  {u}")
        except Exception as e:
            try:  # cert-name mismatch still means the site is up — report it as a cert flag
                with urllib.request.urlopen(req, timeout=20, context=lenient) as r:
                    print(f"  {r.status}  {u}  CERT PROBLEM: {e}")
            except Exception:
                print(f"  FAIL {u}  ({type(e).__name__}: {e})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    args = ap.parse_args()
    print(f"# Daily brief — {datetime.now().strftime('%Y-%m-%d %H:%M %Z')} — doctorsmile.com + doctorsmileonline.com")
    run_ga4(args.days)
    run_gsc()
    run_deploys()
    run_uptime()
    return 0


if __name__ == "__main__":
    sys.exit(main())
