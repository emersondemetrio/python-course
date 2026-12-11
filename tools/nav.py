"""Write the navigation of the course: lesson footers and each language's index.

The reading order comes from the folder and file names (00-..., 01-..., ...):
in each numbered folder, its README.md comes first, then its NN-*.md lessons.
The challenges folder has its own order and is not part of the main path.

It also writes the site menu into mkdocs.yml (between "# nav:start" and "# nav:end").

Run it after adding, removing or renaming a lesson:
    uv run tools/nav.py
"""

import os
import re

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")
LANGUAGES = {
    "pt-br": {
        "previous": "Anterior",
        "index": "Índice",
        "next": "Próxima",
        "challenges": "desafios",
        "challenges_title": "Desafios",
        "overview": "Visão geral",
        "language": "Português",
    },
    "en-us": {
        "previous": "Previous",
        "index": "Index",
        "next": "Next",
        "challenges": "challenges",
        "challenges_title": "Challenges",
        "overview": "Overview",
        "language": "English",
    },
}
NAV = re.compile(r"\n*<!-- nav:start -->.*?<!-- nav:end -->\n*", re.S)
TOC = re.compile(r"<!-- toc:start -->.*?<!-- toc:end -->", re.S)
NUMBERED = re.compile(r"^\d{2}-")


def title_of(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.startswith("# "):
                return line[2:].strip()
    return os.path.basename(path)


def pages_in(folder):
    names = sorted(
        name for name in os.listdir(folder) if NUMBERED.match(name) and name.endswith(".md")
    )
    pages = (
        [os.path.join(folder, "README.md")]
        if os.path.exists(os.path.join(folder, "README.md"))
        else []
    )
    return pages + [os.path.join(folder, name) for name in names]


def link(from_path, to_path):
    return os.path.relpath(to_path, os.path.dirname(from_path)).replace(os.sep, "/")


def write_footer(path, previous, following, index, words):
    parts = []
    if previous:
        parts.append(f"[← {words['previous']}: {title_of(previous)}]({link(path, previous)})")
    parts.append(f"[{words['index']}]({link(path, index)})")
    if following:
        parts.append(f"[{words['next']}: {title_of(following)} →]({link(path, following)})")
    footer = "\n\n<!-- nav:start -->\n\n---\n\n" + " · ".join(parts) + "\n\n<!-- nav:end -->\n"
    with open(path, encoding="utf-8") as file:
        text = NAV.sub("\n", file.read()).rstrip("\n")
    with open(path, "w", encoding="utf-8") as file:
        file.write(text + footer)


def chain(pages, index, words):
    for i, page in enumerate(pages):
        previous = pages[i - 1] if i > 0 else None
        following = pages[i + 1] if i + 1 < len(pages) else None
        write_footer(page, previous, following, index, words)


def build_language(language, words):
    base = os.path.join(ROOT, language)
    index = os.path.join(base, "README.md")
    modules = sorted(name for name in os.listdir(base) if NUMBERED.match(name))
    main_path, toc = [], []
    for module in modules:
        folder = os.path.join(base, module)
        pages = pages_in(folder)
        main_path += pages
        overview = os.path.join(folder, "README.md")
        toc.append(f"\n### [{title_of(overview)}]({link(index, overview)})\n")
        for page in pages:
            if page != overview:
                toc.append(f"- [{title_of(page)}]({link(index, page)})")
    menu = [(words["index"], index)]
    for module in modules:
        folder = os.path.join(base, module)
        pages = pages_in(folder)
        overview = os.path.join(folder, "README.md")
        entries = [
            (words["overview"] if page == overview else title_of(page), page) for page in pages
        ]
        menu.append((title_of(overview), entries))
    chain(main_path, index, words)
    challenges = os.path.join(base, words["challenges"])
    if os.path.isdir(challenges):
        chain(pages_in(challenges), index, words)
        menu.append((words["challenges_title"], [(title_of(p), p) for p in pages_in(challenges)]))
        readme = os.path.join(challenges, "README.md")
        toc.append(f"\n### [{words['challenges_title']}]({link(index, readme)})\n")
    with open(index, encoding="utf-8") as file:
        text = file.read()
    block = "<!-- toc:start -->\n" + "\n".join(toc).strip("\n") + "\n\n<!-- toc:end -->"
    with open(index, "w", encoding="utf-8") as file:
        file.write(TOC.sub(lambda _: block, text))
    return len(main_path), menu


def quote(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def menu_yaml(items, depth):
    lines = []
    for label, target in items:
        pad = "  " * depth
        if isinstance(target, list):
            lines.append(f"{pad}- {quote(label)}:")
            lines += menu_yaml(target, depth + 1)
        else:
            path = os.path.relpath(target, ROOT).replace(os.sep, "/")
            lines.append(f"{pad}- {quote(label)}: {path}")
    return lines


def write_site_menu(menus):
    config = os.path.join(os.path.dirname(ROOT), "mkdocs.yml")
    lines = ["nav:", "  - index.md"]
    for language, menu in menus:
        lines.append(f"  - {quote(language)}:")
        lines += menu_yaml(menu, 2)
    block = "# nav:start\n" + "\n".join(lines) + "\n# nav:end"
    with open(config, encoding="utf-8") as file:
        text = file.read()
    text = re.sub(r"# nav:start.*?# nav:end", lambda _: block, text, flags=re.S)
    with open(config, "w", encoding="utf-8") as file:
        file.write(text)


def main():
    menus = []
    for language, words in LANGUAGES.items():
        if os.path.isdir(os.path.join(ROOT, language)):
            count, menu = build_language(language, words)
            menus.append((words["language"], menu))
            print(f"{language}: {count} pages linked")
    write_site_menu(menus)


if __name__ == "__main__":
    main()
