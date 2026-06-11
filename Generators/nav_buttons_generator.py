#!/usr/bin/env python3
"""
add_wiki_navigation.py
======================
Adds "Previous" and "Next" navigation links to all Markdown files
in a GitHub Wiki repository, chained in alphabetical order.
 
Usage:
    python add_wiki_navigation.py <wiki_directory> <base_url>
 
    wiki_directory : path to the cloned wiki folder
    base_url       : full GitHub Wiki base URL, e.g.
                     https://github.com/USER/REPO/wiki
 
Example:
    python add_wiki_navigation.py ./my-repo.wiki https://github.com/alice/myrepo/wiki
 
Options (edit the CONFIG block below):
    PREV_LABEL      Text for the previous-page link
    NEXT_LABEL      Text for the next-page link
    NAV_MARKER      HTML comment used to find/replace existing nav blocks
    EXCLUDE_FILES   File names to skip (e.g. Home.md, _Sidebar.md)
"""
 
import sys
import re
from pathlib import Path
 
# ── CONFIG ────────────────────────────────────────────────────────────────────
PREV_LABEL    = "← Previous"
NEXT_LABEL    = "Next →"
NAV_MARKER    = "<!-- wiki-nav -->"          # wraps the generated block
EXCLUDE_FILES = {"_Sidebar.md", "_Footer.md", "_Header.md"}   # never touch these
# ─────────────────────────────────────────────────────────────────────────────
 
 
def github_wiki_slug(filename: str) -> str:
    """
    Convert a file name to the URL slug GitHub Wiki uses.
    GitHub replaces spaces with hyphens and strips the .md extension.
    Example: 'My Page.md' → 'My-Page'
    """
    stem = Path(filename).stem          # drop .md
    return stem.replace(" ", "-")
 
 
def build_nav_block(prev_file: str | None, next_file: str | None, base_url: str) -> str:
    """Return the full navigation block as a Markdown string."""
    base = base_url.rstrip("/")
    parts = []
    if prev_file:
        slug = github_wiki_slug(prev_file)
        parts.append(f"[{PREV_LABEL}]({base}/{slug})")
    if next_file:
        slug = github_wiki_slug(next_file)
        parts.append(f"[{NEXT_LABEL}]({base}/{slug})")
 
    nav_line = " &nbsp;|&nbsp; ".join(parts)
    return f"{NAV_MARKER}\n{nav_line}\n{NAV_MARKER}"
 
 
def strip_existing_nav(content: str) -> str:
    """Remove any previously generated nav block from the content."""
    pattern = re.compile(
        re.escape(NAV_MARKER) + r".*?" + re.escape(NAV_MARKER),
        flags=re.DOTALL,
    )
    return pattern.sub("", content).strip()
 
 
def process_files(wiki_dir: Path, base_url: str) -> None:
    # Collect .md files recursively, sorted alphabetically (case-insensitive)
    md_files = sorted(
        [f for f in wiki_dir.rglob("*.md")
         if f.is_file()
         and f.name not in EXCLUDE_FILES],
        key=lambda f: f.name.lower(),
    )
 
    if not md_files:
        print("No Markdown files found.")
        return
 
    print(f"Found {len(md_files)} Markdown file(s):\n")
    for i, f in enumerate(md_files):
        print(f"  [{i+1:>2}] {f.name}")
    print()
 
    for i, filepath in enumerate(md_files):
        prev_file = md_files[i - 1].name if i > 0 else None
        next_file = md_files[i + 1].name if i < len(md_files) - 1 else None
 
        content = filepath.read_text(encoding="utf-8")
        clean   = strip_existing_nav(content)
        nav     = build_nav_block(prev_file, next_file, base_url)
 
        # Append nav block at the bottom, separated by a blank line
        new_content = clean + "\n\n" + nav + "\n"
 
        filepath.write_text(new_content, encoding="utf-8")
        prev_label = github_wiki_slug(prev_file) if prev_file else "—"
        next_label = github_wiki_slug(next_file) if next_file else "—"
        print(f"  ✓  {filepath.name:40s}  prev={prev_label}  next={next_label}")
 
    print(f"\nDone — navigation added to {len(md_files)} file(s).")

def generate_nav_buttons() -> None:
    base_url = "https://github.com/RomainGuimbal/SurfacePsycho/wiki/"
    wiki_dir = Path(__file__).parent.parent.resolve()

    if not wiki_dir.is_dir():
        print(f"Error: '{wiki_dir}' is not a directory.")
        sys.exit(1)

    print(f"Wiki directory : {wiki_dir.resolve()}\n")
    print(f"Base URL       : {base_url}\n")
    process_files(wiki_dir, base_url)

if __name__ == "__main__":
    generate_nav_buttons()
