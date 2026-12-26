"""Check the paired Markdown pages, local links and explicitly named anchors.

Run from any directory with Python 3.10+. This checks structural consistency,
not the meaning of prose or translated labels inside TeX \text{...}.
"""
from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\n]+)\)")
ANCHOR = re.compile(r'<a name="([^"]+)"></a>')
MATH = re.compile(r"\$\$.*?\$\$|\$[^\n$]+?\$", re.S)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def formulas(text):
    # Word order may change within a paragraph. Keep multiplicities.
    return Counter(re.sub(r"\\text\{[^{}]*\}", "", expr) for expr in MATH.findall(text))


def check_pair(ja, en, pages):
    require(ja in pages and en in pages, f"Missing translation for {ja} or {en}")
    for page, other in ((ja, en), (en, ja)):
        links = LINK.findall(pages[page])
        require(other.name in links, f"{page} needs a link to {other.name}")
        for anchor in ANCHOR.findall(pages[page]):
            if anchor.startswith("sec-"):
                require(f"{other.name}#{anchor}" in links, f"{page} missing switch for {anchor}")
    a, b = pages[ja], pages[en]
    require(ANCHOR.findall(a) == ANCHOR.findall(b), f"Anchor mismatch in {en}")
    require(formulas(a) == formulas(b), f"Formula mismatch in {en}")
    return len(MATH.findall(a))


def main():
    docs = [ROOT / "README.md", ROOT / "README.en.md"]
    for directory in ("docs", "manuscripts", "checks"):
        docs.extend((ROOT / directory).glob("*.md"))
    pages = {path: path.read_text(encoding="utf-8") for path in docs}
    originals = {p.with_name(p.name.replace(".en.md", ".md")) for p in pages}
    count = sum(check_pair(p, p.with_suffix(".en.md"), pages) for p in originals)
    links = 0
    for path, text in pages.items():
        names = ANCHOR.findall(text)
        require(len(names) == len(set(names)), f"Duplicate anchor in {path}")
        for url in LINK.findall(text):
            parts = urlsplit(url)
            if parts.scheme or parts.netloc:
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            require(target.is_relative_to(ROOT) and target.exists(), f"{path} missing {url}")
            if parts.fragment:
                require(unquote(parts.fragment) in ANCHOR.findall(pages[target]),
                        f"{path} missing anchor in {url}")
            links += 1
    print(f"Checked {len(originals)} page pairs, {count} math expressions per language "
          f"and {links} local links.")


if __name__ == "__main__":
    main()
