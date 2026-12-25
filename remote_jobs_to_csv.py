"""Save remote engineering jobs from Remote OK, Arbeitnow and Jobicy to remote_jobs.csv."""
import csv

from apify_run import run_tool

COLUMNS = ["title", "company", "location", "salaryMin", "salaryMax", "salaryCurrency",
           "postedAt", "jobUrl", "attribution"]
MAX_USD = 0.10

jobs = run_tool(
    "remote-jobs-feed",
    {"keywords": ["engineer"], "remoteOnly": True, "maxJobs": 40},
    MAX_USD,
)

with open("remote_jobs.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=COLUMNS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(jobs)
print(f"{len(jobs)} jobs saved to remote_jobs.csv. Keep the attribution column if you publish them.")
