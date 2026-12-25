"""Turn a list of public PDF links into Markdown files, one per PDF.

Put the links in pdf_links.txt, one per line.
"""
import pathlib

from apify_run import run_tool

MAX_USD = 0.10

links = [line.strip() for line in open("pdf_links.txt", encoding="utf-8") if line.strip()]
links = list(dict.fromkeys(links))
pages = run_tool("document-text-extractor", {"fileUrls": links, "maxPages": 10}, MAX_USD)

output = pathlib.Path("markdown")
output.mkdir(exist_ok=True)
for number, link in enumerate(links, 1):
    rows = [page for page in pages if page.get("fileUrl") == link]
    for row in rows:
        if row.get("error"):
            print(f"{link}: {row['error']}")
    good = sorted((row for row in rows if row.get("markdown")), key=lambda row: row.get("pageNumber") or 0)
    if not good:
        print(f"{link}: no text returned")
        continue
    target = output / f"{number:03d}.md"
    target.write_text(f"Source: {link}\n\n" + "\n\n".join(row["markdown"] for row in good), encoding="utf-8")
    print(f"{target}: {len(good)} pages")
