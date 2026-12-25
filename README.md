# Job feed and PDF examples

Three short Python scripts that use the Tallowbird tools on Apify. Tallowbird makes these tools and charges for them.

| Script | What it does | Tool it calls |
|---|---|---|
| `new_jobs_to_slack.py` | Sends new jobs at the companies you list to a Slack channel | [ats-jobs-feed](https://apify.com/tallowbird/ats-jobs-feed) |
| `remote_jobs_to_csv.py` | Saves remote engineering jobs from Remote OK, Arbeitnow and Jobicy to a CSV | [remote-jobs-feed](https://apify.com/tallowbird/remote-jobs-feed) |
| `pdfs_to_markdown.py` | Turns public PDF links into Markdown files | [document-text-extractor](https://apify.com/tallowbird/document-text-extractor) |

## Set up

You need Python 3.9 or newer and an Apify account. There is nothing to install.

```
export APIFY_TOKEN="your token"
python3 remote_jobs_to_csv.py
```

Your token is in Apify Console, under Settings > API & Integrations. Keep it out of your code. The Slack script also needs `SLACK_WEBHOOK_URL`, from a Slack incoming webhook.

## Cost

The tools charge $0.002 per job or per PDF page on Apify's free plan, less on paid plans. Each script sets a limit of $0.10 per run. Change `MAX_USD` to raise or lower it.

## Good to know

- The jobs tool reads the public job boards of Greenhouse, Lever, Ashby, Workable, SmartRecruiters and Recruitee. It does not cover Workday, iCIMS or Taleo.
- Salary is empty when the job board does not publish it.
- The Slack script asks only for jobs it has not returned before. The first runs work through the jobs already open, up to 10 per company each time. It keeps a copy in `new_jobs.jsonl` in case Slack is down.
- Don't run the Slack script twice at the same time. Both runs would return, and charge for, the same jobs.
- The PDF script reads the first 10 pages of each file. The $0.10 limit covers about 50 pages, so raise it for a longer list.
- A run that takes over 5 minutes stops the script. Its results are still in Apify Console, under Runs.

Tallowbird is independent and not affiliated with the job boards named here. Questions and bugs: open an issue.
