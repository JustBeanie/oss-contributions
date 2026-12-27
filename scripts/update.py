"""Refreshes the contribution record, then rewrites the README and home page from it.

    python scripts/update.py            # ask GitHub, then rewrite
    python scripts/update.py --offline  # only rewrite from data/contributions.json
    python scripts/update.py --check    # fail if the pages don't match the data

Needs only Python. Asking GitHub needs a token in GITHUB_TOKEN; any token that can
read public data will do.
"""

import html
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUTHOR = "JustBeanie"
QUERY = """query($search: String!, $all: String!, $after: String) {
  authored: search(query: $all, type: ISSUE, first: 1) { issueCount }
  search(query: $search, type: ISSUE, first: 100, after: $after) {
    issueCount
    pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest {
      id number title state createdAt mergedAt additions deletions
      repository { nameWithOwner owner { login } }
    } }
  }
}"""


def fetch(token):
    """Every public pull request by the author in somebody else's repository, and how many there are anywhere."""
    found, after = [], None
    while True:
        every = f"is:pr is:public author:{AUTHOR}"
        variables = {"search": f"{every} -user:{AUTHOR}", "all": every, "after": after}
        request = urllib.request.Request(
            "https://api.github.com/graphql",
            json.dumps({"query": QUERY, "variables": variables}).encode(),
            {"Authorization": f"Bearer {token}", "User-Agent": "oss-contributions"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            answer = json.load(response)
        if answer.get("errors"):
            raise RuntimeError(answer["errors"])
        page = answer["data"]["search"]
        found += [node for node in page["nodes"] if node]
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    if len(found) != page["issueCount"]:
        raise RuntimeError(f"GitHub reported {page['issueCount']} pull requests but returned {len(found)}")
    return found, answer["data"]["authored"]["issueCount"]


def ask(path, token):
    request = urllib.request.Request(
        f"https://api.github.com/{path}", headers={"Authorization": f"Bearer {token}", "User-Agent": "oss-contributions"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def downloads(releases, file):
    """How often one release file was downloaded, over all releases. None if no release has it."""
    found = [asset["download_count"] for release in releases for asset in release["assets"] if asset["name"] == file]
    return sum(found) if found else None


def counts(pull):
    """Somebody else's repository, and at least one changed line."""
    return pull["repository"]["owner"]["login"].lower() != AUTHOR.lower() and pull["additions"] + pull["deletions"] > 0


def merge(record, pulls, authored=0):
    """Adds new merges. An entry stays even if its repository later disappears, and the total never drops."""
    merged = {entry["id"]: entry for entry in record.get("merged", [])}
    waiting = []
    for pull in filter(counts, pulls):
        entry = {
            "id": pull["id"],
            "repository": pull["repository"]["nameWithOwner"],
            "number": pull["number"],
            "title": " ".join(pull["title"].split()),
        }
        if pull["state"] == "MERGED":
            merged[pull["id"]] = entry | {"merged": pull["mergedAt"][:10]}
        elif pull["state"] == "OPEN":
            waiting.append(entry | {"opened": pull["createdAt"][:10]})
    newest = lambda key: lambda entry: (entry[key], entry["repository"].lower(), entry["number"])
    return {
        "downloads": record.get("downloads", {}),
        "authored": max(authored, record.get("authored", 0)),
        "merged": sorted(merged.values(), key=newest("merged"), reverse=True),
        "open": sorted(waiting, key=newest("opened"), reverse=True),
    }


def link(entry):
    return f"https://github.com/{entry['repository']}/pull/{entry['number']}"


def plain(text):
    """A title made safe for a Markdown table and for HTML."""
    return re.sub(r"([\\`*_\[\]|~])", r"\\\1", html.escape(text, quote=False)).replace("@", "@&#8203;")


def totals(record):
    merged = record["merged"]
    return len(merged), len({entry["repository"].lower() for entry in merged})


def stats(record):
    """The four headline numbers: value, name, what it means, what's behind it and where that is."""
    pulls, projects = totals(record)
    years = {}
    for entry in record["merged"]:
        years[entry["merged"][:4]] = years.get(entry["merged"][:4], 0) + 1
    by_year = ", ".join(f"{count} in {year}" for year, count in sorted(years.items(), reverse=True)[:3])
    ranked = breakdown(record, most=projects)
    names = ", ".join("HACS" if name == "hacs/default" else name.split("/")[1] for name, _ in ranked[:3])
    top = f"{ranked[0][0].split('/')[1]} alone has {ranked[0][1]}" if ranked else ""
    search = f"https://github.com/search?type=pullrequests&q=is%3Apr+is%3Apublic+author%3A{AUTHOR}"
    share = f"{100 * pulls / record['authored']:.0f}% are merged changes for other people" if record["authored"] else ""
    return [
        (f"{pulls:,}", "Merged pull requests", "In other people’s projects", by_year, "#changes"),
        (f"{projects:,}", "Outside projects", "Different repositories", f"{names}{' and more' if projects > 3 else ''}", "#active"),
        (f"{record['authored']:,}", "Pull requests opened", "Everywhere public, my own projects included", share, search),
        (f"{pulls / projects if projects else 0:.1f}", "Average per project", "Merged pull requests", top, "#active"),
    ]


def breakdown(record, most=7):
    """The projects with the most merged changes."""
    found = {}
    for entry in record["merged"]:
        found[entry["repository"]] = found.get(entry["repository"], 0) + 1
    return sorted(found.items(), key=lambda item: (-item[1], item[0].lower()))[:most]


def table(entries, key, heading):
    rows = [f"| Project | Pull request | Change | {heading} |", "|---|---|---|---|"]
    for entry in entries:
        repository = entry["repository"]
        rows.append(
            f"| [{repository}](https://github.com/{repository}) | [#{entry['number']}]({link(entry)}) "
            f"| {plain(entry['title'])} | {entry[key]} |"
        )
    return "\n".join(rows)


def downloaded(record, item, form):
    count = record["downloads"].get(item["repository"])
    return "Downloads are counted from the next release" if count is None else form.format(f"{count:,}")


def install(item):
    owner, name = item["repository"].split("/")
    return f"https://my.home-assistant.io/redirect/hacs_repository/?owner={owner}&repository={name}&category={item['category']}"


def readme(record, highlights):
    numbers = stats(record)
    featured = "\n".join(
        f"- **[{plain(item['title'])}]({link(item)})** in {item['repository']}. {item['text']}"
        for item in highlights["featured"]
    )
    own = "\n".join(
        f"| [**{item['name']}**]({item['url']}) | {item['text']} | [Code](https://github.com/{item['repository']}) |"
        for item in highlights["projects"]
    )
    market = "\n".join(
        f"| [**{item['name']}**]({item['url']}) | {item['text']} | {downloaded(record, item, '**{}**')} | [Install]({install(item)}) |"
        for item in highlights["marketplace"]
    )
    waiting = table(record["open"], "opened", "Opened") if record["open"] else "Nothing is waiting right now."
    return {
        "totals": "| {} |\n|{}\n| {} |".format(
            " | ".join(name for _, name, *_ in numbers), ":---:|" * len(numbers), " | ".join(f"**{value}**" for value, *_ in numbers)
        ),
        "featured": featured,
        "marketplace": f"| Project | What it does | Downloads | |\n|---|---|---|---|\n{market}",
        "projects": f"| Project | What it does | |\n|---|---|---|\n{own}",
        "merged": table(record["merged"], "merged", "Merged"),
        "open": waiting,
    }


def home(record, highlights):
    text = html.escape
    numbers = "\n".join(
        f'<li><a href="{text(place)}"><b>{name}</b><strong data-value="{value}">{value}</strong>'
        f'<span class="note">{note}</span><span class="more">{text(more)}</span></a></li>'
        for value, name, note, more, place in stats(record)
    )
    counted = breakdown(record)
    bars = "\n".join(
        f'<li><a href="https://github.com/{text(name)}">{text(name)}</a>'
        f'<span class="bar" aria-hidden="true"><i style="width: {100 * count / counted[0][1]:.1f}%"></i></span><b>{count}</b></li>'
        for name, count in counted
    )
    featured = "\n".join(
        f'<li><a href="{link(item)}"><span class="bn-window"><img src="images/{item["image"]}.webp" alt="{text(item["alt"])}" loading="lazy" width="1000" height="625"></span>'
        f'<strong>{text(item["title"])}</strong>'
        f'<small>{text(item["repository"])} #{item["number"]}</small>'
        f'<span>{text(item["text"])}</span></a></li>'
        for item in highlights["featured"]
    )
    market = "\n".join(
        f'<li><a href="{item["url"]}"><span class="bn-window"><img src="images/{item["image"]}.webp" alt="" loading="lazy" width="730" height="456"></span>'
        f'<strong>{text(item["name"])}</strong></a><p>{text(item["text"])}</p>'
        f'<p class="downloads">{downloaded(record, item, "<b>{}</b> downloads")}</p>'
        f'<p class="market-links"><a href="{install(item)}"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open {text(item["name"])} in the Home Assistant marketplace"></a>'
        f'<a href="https://github.com/hacs/default/pull/{item["number"]}">See when it was accepted</a></p></li>'
        for item in highlights["marketplace"]
    )
    own = "\n".join(
        f'<li><a href="{item["url"]}"><span class="bn-window"><img src="images/{item["image"]}.webp" alt="" loading="lazy" width="730" height="456"></span>'
        f'<strong>{text(item["name"])}</strong><span>{text(item["text"])}</span></a></li>'
        for item in highlights["projects"]
    )

    def rows(entries, key):
        return "\n".join(
            f'<tr data-project="{text(entry["repository"])}" data-number="{entry["number"]}"><td><a href="https://github.com/{entry["repository"]}">{text(entry["repository"])}</a></td>'
            f'<td><a href="{link(entry)}">#{entry["number"]}</a></td><td>{text(entry["title"])}</td>'
            f'<td><time datetime="{entry[key]}">{entry[key]}</time></td></tr>'
            for entry in entries
        )

    names = sorted({entry["repository"] for entry in record["merged"]}, key=str.lower)
    options = "".join(f'<option value="{text(name)}">{text(name)}</option>' for name in names)
    head = '<thead><tr><th scope="col">Project</th><th scope="col">Pull request</th><th scope="col">Change</th><th scope="col">{}</th></tr></thead>'
    waiting = "<p>Nothing is waiting right now.</p>"
    if record["open"]:
        waiting = f'<div class="ledger-scroll" role="region" aria-label="Open pull requests" tabindex="0"><table class="ledger">{head.format("Opened")}<tbody>\n{rows(record["open"], "opened")}\n</tbody></table></div>'
    return {
        "totals": f'<ul class="stats">\n{numbers}\n</ul>',
        "breakdown": f'<ol class="bars">\n{bars}\n</ol>',
        "featured": f'<ul class="picks">\n{featured}\n</ul>',
        "marketplace": f'<ul class="market">\n{market}\n</ul>',
        "projects": f'<ul class="shelf">\n{own}\n</ul>',
        "merged": (
            '<form class="ledger-tools" role="search" hidden>\n'
            '<label>Search<input type="search" autocomplete="off"></label>\n'
            f'<label>Project<select name="project"><option value="">All projects</option>{options}</select></label>\n'
            '<label>Sort by<select name="sort"><option value="newest">Newest first</option><option value="oldest">Oldest first</option>'
            '<option value="project">Project, A to Z</option><option value="most">Most changes first</option>'
            '<option value="high">Pull request number, high to low</option><option value="low">Pull request number, low to high</option></select></label>\n'
            '<label class="short">Rows<select name="rows"><option>10</option><option>25</option><option>50</option><option>100</option></select></label>\n'
            '</form>\n'
            f'<div class="ledger-scroll" role="region" aria-label="Merged pull requests" tabindex="0"><table class="ledger" id="ledger">{head.format("Merged")}<tbody>\n{rows(record["merged"], "merged")}\n</tbody></table></div>\n'
            '<div class="ledger-pages" hidden><output aria-live="polite"></output>'
            '<button class="md-button" type="button">Previous</button><button class="md-button" type="button">Next</button></div>'
        ),
        "open": waiting,
    }


def place(page, parts):
    """Puts each part between its <!-- name --> and <!-- /name --> marks."""
    for name, body in parts.items():
        start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
        if page.count(start) != 1 or page.count(end) != 1:
            raise ValueError(f"the page needs {start} and {end} once each")
        before, rest = page.split(start)
        page = f"{before}{start}\n{body}\n{end}{rest.split(end)[1]}"
    return page


def main(arguments):
    data = ROOT / "data" / "contributions.json"
    record = json.loads(data.read_text("utf-8")) if data.exists() else {"merged": [], "open": []}
    highlights = json.loads((ROOT / "data" / "highlights.json").read_text("utf-8"))
    if not {"--offline", "--check"} & set(arguments):
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            return "Set GITHUB_TOKEN, or use --offline."
        record = merge(record, *fetch(token))
        for item in highlights["marketplace"]:
            releases = ask(f"repos/{item['repository']}/releases?per_page=100", token)
            record["downloads"][item["repository"]] = downloads(releases, item["file"])
    known = {(entry["repository"], entry["number"]) for entry in record["merged"]}
    for item in highlights["featured"]:
        if (item["repository"], item["number"]) not in known:
            return f"Featured but not merged: {item['repository']}#{item['number']}"
    pages = {data: json.dumps(record, indent=2, ensure_ascii=False) + "\n"}
    for path, parts in ((ROOT / "README.md", readme), (ROOT / "docs" / "index.md", home)):
        pages[path] = place(path.read_text("utf-8"), parts(record, highlights))
    if "--check" in arguments:
        stale = [path.name for path, text in pages.items() if path.read_text("utf-8") != text]
        return f"Out of date: {', '.join(stale)}. Run scripts/update.py --offline." if stale else None
    for path, text in pages.items():
        path.write_text(text, "utf-8", newline="\n")
    print("{} merged pull requests in {} projects, {} open".format(*totals(record), len(record["open"])))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
