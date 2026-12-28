#!/usr/bin/env python3
"""Build placement-guide.html: the whole guide as one page with a menu and search.

    python3 tools/build_site.py        # needs pandoc

Open the result in any browser. It works offline and can be hosted anywhere.
"""
import html
import json
import posixpath
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def some(pattern):
    return [p.relative_to(ROOT).as_posix() for p in sorted(ROOT.glob(pattern))]


SECTIONS = [
    ("Plan", ["guide/01-roadmap.md"]),
    ("Languages", ["guide/03-programming.md", "languages/README.md"]),
    ("Python", ["languages/python/README.md", *some("languages/python/[0-9]*.md")]),
    ("Java 25", ["languages/java/README.md", *some("languages/java/[0-9]*.md")]),
    ("C++, JavaScript", ["languages/other-languages.md"]),
    ("DSA", ["dsa/README.md", *some("dsa/[0-9]*.md")]),
    ("CS fundamentals", ["guide/04-cs-fundamentals.md"]),
    ("AI and ML", ["guide/05-ai-ml.md", "ai/README.md", *some("ai/[0-9]*.md")]),
    ("Build and apply", ["guide/06-projects.md", "guide/07-resume.md", "guide/08-linkedin-github.md",
                         "guide/09-internships.md", "guide/11-off-campus.md"]),
    ("Tests and interviews", ["guide/10-on-campus.md", "guide/12-aptitude-communication.md"]),
    ("Reference", ["hiring-notes/README.md", *some("hiring-notes/[0-9]*.md"), *some("code/*.*"),
                   "CONTRIBUTING.md", "LICENSE-CONTENT.md"]),
]
INDEX_NAMES = {"ai/README.md": "Section guide and priorities", "guide/05-ai-ml.md": "How much AI do you need?", "languages/README.md": "How to use the language pages", "dsa/README.md": "Study plan and pattern finder",
               "languages/java/README.md": "Start here: setup and plan", "languages/python/README.md": "Start here: setup and plan"}
LANGUAGE = {".py": "python", ".java": "java", ".sql": "sql"}


def slug(path):
    stem = re.sub(r"^(guide|languages)/", "", path)
    return re.sub(r"[^a-z0-9]+", "-", stem.replace("README.md", "index").removesuffix(".md").lower()).strip("-")


SLUGS = {path: slug(path) for _, paths in SECTIONS for path in paths}


def convert(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    suffix = Path(path).suffix
    if path == "CONTRIBUTING.md" or path == "LICENSE-CONTENT.md":
        text = text.replace("](LICENSE)", "](https://opensource.org/license/mit)")
    if suffix in LANGUAGE:
        text = f"# {Path(path).name}\n\n```{LANGUAGE[suffix]}\n{text}\n```\n"
    # The site has its own Previous and Next links.
    text = re.sub(r"^\[(Previous|All |Next)[^\n]*\)$", "", text, flags=re.M)
    text = re.sub(r"\n---\s*$", "\n", text)
    body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"], input=text,
                          capture_output=True, text=True, check=True).stdout
    title = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)[1])).strip()

    def picture(match):
        svg = (ROOT / posixpath.normpath(posixpath.join(posixpath.dirname(path), match[1]))).read_text(encoding="utf-8")
        key = SLUGS[path]                                   # ids must be unique in one page
        return re.sub(r'(id="|url\(#)(on|off)', rf"\1{key}-\2", svg)

    def link(match):
        target, _, anchor = match[1].partition("#")
        if "://" in target or not target:
            return match[0]
        full = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
        full = full if full in SLUGS else f"{full}/README.md"
        if full not in SLUGS:
            return "<a"
        return f'<a href="#{SLUGS[full]}"' + (f' data-to="{anchor}"' if anchor else "")

    body = re.sub(r'<img src="([^":]+\.svg)"[^>]*/?>', picture, body)
    body = re.sub(r'<a\s+href="([^"]*)"', link, body)
    body = re.sub(r'<(h[1-6]) id="([^"]*)"', r'<\1 data-id="\2"', body)
    body = re.sub(r' id="cb[\d-]+"', "", body)
    body = re.sub(r'<a href="#cb[^>]*></a>', "", body)
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    return title, body


def main():
    paths = list(SLUGS)
    with ThreadPoolExecutor() as pool:
        pages = dict(zip(paths, pool.map(convert, paths)))
    menu, articles = [], []
    for name, members in SECTIONS:
        items = []
        for path in members:
            title, body = pages[path]
            short = INDEX_NAMES.get(path, title)
            if path.startswith("guide/") and path not in INDEX_NAMES:
                short = re.sub(r"^\d+\. ", "", short)
            items.append([SLUGS[path], short])
            articles.append(f'<article id="p-{SLUGS[path]}" hidden>{body}</article>')
        menu.append([name, items])
    page = (ROOT / "tools/site_template.html").read_text(encoding="utf-8")
    page = page.replace("/*MENU*/", json.dumps(menu, ensure_ascii=False)).replace("<!--PAGES-->", "\n".join(articles))
    missing = [m for m in re.findall(r'href="#([a-z0-9-]+)"', page) if m not in SLUGS.values() and m != "home"]
    if missing:
        raise SystemExit(f"Links to pages that do not exist: {sorted(set(missing))}")
    (ROOT / "placement-guide.html").write_text(page, encoding="utf-8")
    print(f"Built placement-guide.html with {len(paths)} pages")


if __name__ == "__main__":
    main()
