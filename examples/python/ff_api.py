"""Minimal FF API PANEL client (standard library only).

Usage:
    export FF_API_KEY=your_key
    python ff_api.py lookup 1234567
    python ff_api.py redeem 1234567 YOUR16CHARCARDPIN

Based on the public docs at https://ff-api.com — verify field names there.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_URL = "https://ff-api.com"


class FFApi:
    def __init__(self, api_key=None, base_url=BASE_URL, timeout=30):
        self.api_key = api_key or os.environ.get("FF_API_KEY")
        if not self.api_key:
            raise ValueError("Set FF_API_KEY or pass api_key")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _post(self, path, body):
        req = urllib.request.Request(
            self.base_url + path,
            data=json.dumps(body).encode(),
            headers={"X-API-Key": self.api_key, "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return r.status, json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            raw = e.read()
            try:
                return e.code, json.loads(raw or b"{}")
            except ValueError:
                return e.code, {"error": raw.decode(errors="replace")}

    def lookup(self, uid, game="freefire"):
        """Player lookup: POST /api/{game}/get"""
        return self._post(f"/api/{game}/get", {"uid": str(uid)})[1]

    def redeem(self, uid, code, game="freefire", wait=True, poll_every=3, max_wait=60):
        """Redeem a code. Polls /status while the request is still open.

        Never resends the code: on HTTP 202 / final=false we only poll.
        Non-FreeFire games also need a 64-hex `client_request_id`.
        """
        body = {"uid": str(uid), "code": code}
        if game != "freefire":
            body["client_request_id"] = os.urandom(32).hex()
        status, data = self._post(f"/api/{game}/redeem", body)
        if not wait:
            return status, data
        deadline = time.time() + max_wait
        while (status == 202 or data.get("final") is False) and time.time() < deadline:
            time.sleep(poll_every)
            sbody = {"request_id": data.get("request_id")} if data.get("request_id") \
                else {"client_request_id": body.get("client_request_id")}
            status, data = self._post(f"/api/{game}/redeem/status", sbody)
        return status, data


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    api = FFApi()
    if sys.argv[1] == "lookup":
        print(json.dumps(api.lookup(sys.argv[2]), indent=2, ensure_ascii=False))
    elif sys.argv[1] == "redeem" and len(sys.argv) >= 4:
        code, result = api.redeem(sys.argv[2], sys.argv[3])
        print(code, json.dumps(result, indent=2, ensure_ascii=False))
    else:
        sys.exit(__doc__)
