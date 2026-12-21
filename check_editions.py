"""Validate the public editions locally. Run python check_editions.py PATH_TO_SITE."""
import argparse
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET

BASE = "https://automorphic-research.github.io/daily-essence/"
ROOT = Path(__file__).resolve().parent


def read(path):
    return path.read_text(encoding="utf-8")


def metadata(page):
    return json.loads(page.split('type="application/ld+json">', 1)[1].split("</script>", 1)[0])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(site):
    directory = site / "daily-essence"
    index = read(directory / "index.html")
    posts = metadata(index)["blogPost"]
    items = ET.parse(directory / "feed.xml").findall("./channel/item")
    locations = [node.text for node in ET.parse(site / "sitemap.xml").findall(".//{*}loc")]
    editions = sorted((ROOT / "issues").glob("*.md"))
    require(editions, "No source editions")
    pages = [f"{n:03}.html" for n in range(len(editions), 0, -1)]
    require(sorted(f.name for f in directory.glob("[0-9][0-9][0-9].html")) == pages[::-1],
            "Missing or orphaned web editions")
    urls = [BASE + page for page in pages]
    require([post["url"] for post in posts] == urls, "Blog post order or coverage")
    for field in ("link", "guid"):
        require([item.findtext(field) for item in items] == urls + [BASE + "fomc.html"],
                f"RSS {field} order or coverage")
    for source, name, post, item in zip(reversed(editions), pages, posts, items):
        page = read(directory / name)
        article = metadata(page)
        url = BASE + name
        text = read(source)
        title = text.splitlines()[0].removeprefix("# ")
        require(name[:3] in text.splitlines()[2], f"{source.name} issue number")
        require(f'href="{name}"' in index, f"{name} missing index link")
        require(locations.count(url) == 1, f"{name} sitemap")
        require(f'rel="canonical" href="{url}"' in page and article["url"] == url,
                f"{name} canonical")
        require(post["headline"] == article["headline"] == item.findtext("title") == title,
                f"{name} title mismatch")
        if name >= "005.html":
            require(source.stem in page and source.stem in text, f"{name} edition date")
            for link in re.findall(r"\]\((https://[^)]+)\)", text):
                require(f'href="{link}"' in page, f"{name} missing {link}")
    print(f"Verified {len(editions)} editions, {len(items)} feed items")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    check(parser.parse_args().site)
