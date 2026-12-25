"""Run a tool on Apify, wait for it, and return its rows. Standard library only."""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request


def run_tool(tool, tool_input, max_usd):
    """Start `tool` with `tool_input`. The run stops at `max_usd`."""
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first. Your token is in Apify Console, under Settings > API & Integrations.")
    query = urllib.parse.urlencode({"maxTotalChargeUsd": max_usd})
    url = f"https://api.apify.com/v2/acts/tallowbird~{tool}/run-sync-get-dataset-items?{query}"
    request = urllib.request.Request(
        url,
        data=json.dumps(tool_input).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=330) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 408:
            sys.exit("The run took over 5 minutes. Look for its results in Apify Console, under Runs.")
        sys.exit(f"Apify answered {error.code}: {error.read().decode('utf-8', 'replace')[:500]}")
    except OSError as error:
        sys.exit(f"Connection problem: {error}. Check Apify Console, under Runs, before you try again.")
