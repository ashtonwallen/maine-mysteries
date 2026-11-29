"""Minimal USGS EROS M2M (EarthExplorer Machine-to-Machine) client.

Login uses the 'login-token' endpoint with an ERS application token (the password
'login' endpoint was deprecated 26 Feb 2025). Credentials come only from the
environment, never from files:

    EROS_M2M_USER   ERS username (USGS_USER accepted as fallback)
    EROS_M2M_TOKEN  application token (ERS > Profile Home > Application Tokens, scope 'M2M API')
    (USGS_TOKEN accepted as fallback; it was revoked on 2026-11-25.)

The API key returned by login-token goes in the 'X-Auth-Token' header.
Calls are made one at a time on purpose (this PC crashed under heavy parallel load).
"""
import os
import sys
import time

import requests

BASE = "https://m2m.cr.usgs.gov/api/api/json/stable/"


class M2MError(RuntimeError):
    pass


def _env(name):
    """Process env first; on Windows fall back to the user-scope variable in the
    registry, so a variable set with SetEnvironmentVariable(..., 'User') works
    without restarting the shell."""
    v = os.environ.get(name)
    if v or os.name != "nt":
        return v
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, name)[0]
    except OSError:
        return None


class M2M:
    def __init__(self):
        user = _env("EROS_M2M_USER") or _env("USGS_USER")
        token = _env("EROS_M2M_TOKEN") or _env("USGS_TOKEN")
        if not user or not token:
            sys.exit("EROS_M2M_USER/EROS_M2M_TOKEN (or USGS_USER/USGS_TOKEN) must be set in the environment.")
        self.s = requests.Session()
        self.s.headers["User-Agent"] = "maine-mysteries-research/0.1"
        self.key = None
        self.key = self.call("login-token", {"username": user, "token": token})
        self.s.headers["X-Auth-Token"] = self.key

    def call(self, endpoint, payload=None, tries=3):
        for attempt in range(tries):
            r = self.s.post(BASE + endpoint, json=payload or {}, timeout=180)
            try:
                out = r.json()
            except ValueError:
                out = None
            if out is not None and out.get("errorCode") is None and r.status_code < 400:
                return out.get("data")
            msg = f"{endpoint}: HTTP {r.status_code} {out.get('errorCode') if out else ''} {out.get('errorMessage') if out else r.text[:300]}"
            if out and out.get("errorCode") in ("RATE_LIMIT", "RATE_LIMIT_USER_DL") and attempt < tries - 1:
                time.sleep(10 * (attempt + 1))
                continue
            if r.status_code >= 500 and attempt < tries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            raise M2MError(msg)

    def close(self):
        if self.key:
            try:
                self.call("logout")
            except Exception:
                pass
            self.key = None

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()


def mbr(w, s, e, n):
    return {
        "filterType": "mbr",
        "lowerLeft": {"latitude": s, "longitude": w},
        "upperRight": {"latitude": n, "longitude": e},
    }


if __name__ == "__main__":
    # Login check only: prints whether login-token works, never the key.
    with M2M() as api:
        print("login-token OK, API key length", len(api.key))
        perms = api.call("permissions")
        print("permissions:", perms)
