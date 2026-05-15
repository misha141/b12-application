import json
import hmac
import hashlib
import requests
import os
from datetime import datetime, timezone

# Build GitHub Actions run link automatically
action_run_link = (
    f"https://github.com/"
    f"{os.environ['GITHUB_REPOSITORY']}"
    f"/actions/runs/"
    f"{os.environ['GITHUB_RUN_ID']}"
)

payload = {
    "action_run_link": action_run_link,
    "email": "mishakumari559@gmail.com",
    "name": "Misha Kumari",
    "repository_link": "https://github.com/misha141/b12-application",
    "resume_link": "https://www.linkedin.com/in/misha-kumari",
    "timestamp": datetime.now(timezone.utc)
        .isoformat(timespec="milliseconds")
        .replace("+00:00", "Z")
}

# Compact JSON with sorted keys
body = json.dumps(
    payload,
    separators=(",", ":"),
    sort_keys=True
).encode("utf-8")

# Secret key
secret = b"hello-there-from-b12"

# Create HMAC SHA256 signature
signature = hmac.new(
    secret,
    body,
    hashlib.sha256
).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature-256": f"sha256={signature}"
}

response = requests.post(
    "https://b12.io/apply/submission",
    data=body,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.text)