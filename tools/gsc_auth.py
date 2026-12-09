"""One-time read-only Search Console sign-in, done by Dourado himself.

Needs .secrets/oauth-client.json, the Desktop app client file from the
velacore-seo Google Cloud project. Opens Google's own sign-in page in the
browser; Dourado signs in and clicks Allow. Vale never sees the password.
Saves a read-only pass to .secrets/gsc-token.json, which git ignores.
Run from the repo root with plain python:  python tools/gsc_auth.py
"""
import base64
import hashlib
import http.server
import json
import os
import secrets
import urllib.parse
import webbrowser

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIENT = os.path.join(ROOT, ".secrets", "oauth-client.json")
TOKEN = os.path.join(ROOT, ".secrets", "gsc-token.json")
SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"
ACCOUNT = "firstventuregroupllc@gmail.com"


def main():
    c = json.load(open(CLIENT, encoding="utf-8"))
    c = c.get("installed") or c.get("web")
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    state = secrets.token_urlsafe(16)
    result = {}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if q.get("state", [""])[0] == state:
                result.update({k: v[0] for k, v in q.items()})
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            msg = ("Done. You can close this tab and go back to the chat."
                   if "code" in result else "Sign-in did not finish. Go back to the chat.")
            self.wfile.write(f"<p style='font:18px sans-serif'>{msg}</p>".encode())

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), Handler)
    redirect = f"http://127.0.0.1:{srv.server_port}"
    url = c["auth_uri"] + "?" + urllib.parse.urlencode({
        "client_id": c["client_id"], "redirect_uri": redirect,
        "response_type": "code", "scope": SCOPE, "access_type": "offline",
        "prompt": "consent", "login_hint": ACCOUNT, "state": state,
        "code_challenge": challenge, "code_challenge_method": "S256"})
    print("Opening Google sign-in in your browser. If it does not open, paste this:")
    print(url)
    webbrowser.open(url)
    srv.timeout = 600
    srv.handle_request()
    if "code" not in result:
        raise SystemExit(f"No sign-in code came back: {result.get('error', 'timed out')}")
    r = requests.post(c["token_uri"], data={
        "code": result["code"], "client_id": c["client_id"],
        "client_secret": c.get("client_secret", ""), "redirect_uri": redirect,
        "grant_type": "authorization_code", "code_verifier": verifier})
    r.raise_for_status()
    t = r.json()
    if "refresh_token" not in t:
        raise SystemExit("Google gave no lasting pass. Run again.")
    if t.get("scope", "").split() != [SCOPE]:
        raise SystemExit(f"Unexpected access granted: {t.get('scope')}. Nothing saved.")
    json.dump({"type": "authorized_user", "client_id": c["client_id"],
               "client_secret": c.get("client_secret", ""),
               "refresh_token": t["refresh_token"], "token_uri": c["token_uri"],
               "scopes": [SCOPE]}, open(TOKEN, "w", encoding="utf-8"))
    print("Saved a read-only Search Console pass to .secrets/gsc-token.json")


if __name__ == "__main__":
    main()
