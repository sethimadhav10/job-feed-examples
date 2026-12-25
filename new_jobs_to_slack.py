"""Send new jobs at the companies you follow to a Slack channel.

Needs APIFY_TOKEN and SLACK_WEBHOOK_URL. Run it once a day, for example with cron.
"""
import json
import os
import sys
import urllib.request

from apify_run import run_tool

COMPANIES = [
    "https://boards.greenhouse.io/figma",
    "https://jobs.ashbyhq.com/ramp",
    "lever:palantir",
]
MAX_USD = 0.10


def slack_safe(text):
    return str(text or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def send(webhook, text):
    request = urllib.request.Request(
        webhook,
        data=json.dumps({"text": text}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    urllib.request.urlopen(request, timeout=30).close()


webhook = os.environ.get("SLACK_WEBHOOK_URL")
if not webhook:
    sys.exit("Set SLACK_WEBHOOK_URL first.")

jobs = run_tool(
    "ats-jobs-feed",
    {
        "companies": COMPANIES,
        "maxJobsPerCompany": 10,
        "onlyNewJobs": True,  # skip jobs already returned under this memory name
        "memoryName": "slack-example",
    },
    MAX_USD,
)

# Keep a copy: the tool will not return these jobs again, even if Slack is down.
with open("new_jobs.jsonl", "a", encoding="utf-8") as backup:
    for job in jobs:
        backup.write(json.dumps(job, ensure_ascii=False) + "\n")

lines = [
    f"<{job.get('jobUrl')}|{slack_safe(job.get('title'))}> - "
    f"{slack_safe(job.get('company'))}, {slack_safe(job.get('location') or 'no location given')}"
    for job in jobs
]
for start in range(0, len(lines), 15):
    send(webhook, "\n".join(lines[start:start + 15]))
print(f"{len(jobs)} new jobs sent.")
