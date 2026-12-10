#!/usr/bin/env python3
"""Add publication pages to the lab site from a batch JSON file.

Usage (from the repo root):
    python3 scripts/add_publications.py scripts/pubs_batch_2026-12.json \
        --pubroot "/path/to/Publication发表文章" [--dry-run] [--force]

Each batch entry becomes _publications/<date>-<slug>.md in the same format as
the existing pages. Fields per entry:
    title, date (YYYY-MM-DD), venue, pub_type (journal|conference), authors (list),
    abstract, paperurl                                  -- required
    doi, code_url, dataset_url, project_url, video_url  -- optional buttons
    links   : [[label, url], ...] extra lines under "## Links"
    icon    : thumbnail source, relative to --pubroot (converted to JPG)
    image   : site path of an existing thumbnail (used instead of icon)
    replaces: file name in _publications/ that this entry supersedes (renamed)
    redirect_from: [old permalink, ...]
Existing files are not overwritten unless --force is given.
"""
import argparse
import json
import os
import re
import sys


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def q(text):
    """Double-quoted YAML scalar (JSON string syntax is valid YAML)."""
    return json.dumps(text, ensure_ascii=False)


def excerpt(abstract, n=220):
    return abstract if len(abstract) <= n else abstract[:n] + "…"


def citation(e):
    a = e["authors"]
    names = ", ".join(a) if len(a) <= 3 else ", ".join(a[:3]) + " et al."
    return f'{names} ({e["date"][:4]}). {e["title"]}. {e["venue"]}'


def make_thumbnail(src, dst, max_w=1400):
    from PIL import Image

    im = Image.open(src).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, "JPEG", quality=88, optimize=True)
    return im.size


def render(e, slug, image):
    fm = [
        "---",
        f"title: {q(e['title'])}",
        "collection: publications",
        "category: manuscripts",
        f"pub_type: {e['pub_type']}",
        f"permalink: /publication/{slug}",
        f"excerpt: {q(excerpt(e['abstract']))}",
        f"date: {e['date']}",
        f"venue: {q(e['venue'])}",
        f"authors: {q('; '.join(e['authors']))}",
    ]
    if image:
        fm.append(f"image: {image}")
    fm.append(f"paperurl: {q(e['paperurl'])}")
    for key in ("doi", "code_url", "dataset_url", "project_url", "video_url"):
        if e.get(key):
            fm.append(f"{key}: {q(e[key])}")
    if e.get("redirect_from"):
        fm.append("redirect_from:")
        fm += [f"  - {p}" for p in e["redirect_from"]]
    fm.append(f"citation: {q(citation(e))}")
    fm.append("---")

    links = [f"- Paper: {e['paperurl']}"]
    if e.get("doi"):
        links.append(f"- DOI: https://doi.org/{e['doi']}")
    links += [f"- {label}: {url}" for label, url in e.get("links", [])]
    body = ["", "## Abstract", "", e["abstract"], "", "## Links", "", *links, ""]
    return "\n".join(fm + body)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("batch")
    ap.add_argument("--repo", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--pubroot", default=None, help="folder holding <year>/<id>/icon.png")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    entries = json.load(open(args.batch, encoding="utf-8"))
    pubdir = os.path.join(args.repo, "_publications")
    report = []
    for e in entries:
        for key in ("title", "date", "venue", "pub_type", "authors", "abstract", "paperurl"):
            if not e.get(key):
                sys.exit(f"missing '{key}' in entry: {e.get('title')}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", e["date"]) or e["pub_type"] not in ("journal", "conference"):
            sys.exit(f"bad date or pub_type in entry: {e['title']}")
        slug = e.get("slug") or slugify(e["title"])
        year = e["date"][:4]
        dst = os.path.join(pubdir, f"{e['date']}-{slug}.md")

        image = e.get("image")
        thumb_note = "existing image" if image else "no image"
        if not image and e.get("icon"):
            if not args.pubroot:
                sys.exit("--pubroot is needed for entries with 'icon'")
            src = os.path.join(args.pubroot, e["icon"])
            image = f"/images/pubs/{year}/{slug}.jpg"
            thumb_note = f"thumbnail from {e['icon']}"
            if not args.dry_run:
                size = make_thumbnail(src, os.path.join(args.repo, image.lstrip("/")))
                thumb_note += f" {size[0]}x{size[1]}"
        if image and not args.dry_run and not os.path.exists(os.path.join(args.repo, image.lstrip("/"))):
            sys.exit(f"image not found: {image}")

        action = "write"
        if e.get("replaces"):
            old = os.path.join(pubdir, e["replaces"])
            if os.path.exists(old):
                action = f"replace {e['replaces']}"
                if not args.dry_run:
                    os.rename(old, dst)
        elif os.path.exists(dst) and not args.force:
            report.append(("skip (exists)", os.path.basename(dst), thumb_note))
            continue
        if not args.dry_run:
            with open(dst, "w", encoding="utf-8") as f:
                f.write(render(e, slug, image))
        report.append((action, os.path.basename(dst), thumb_note))

    for action, name, note in report:
        print(f"{action:14s} {name}\n{'':14s} [{note}]")
    print(f"{len(report)} entries{' (dry run)' if args.dry_run else ''}")


if __name__ == "__main__":
    main()
