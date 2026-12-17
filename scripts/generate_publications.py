#!/usr/bin/env python3
"""Generate the Jekyll publication collection from files/freire.bib and _data/paper_extras.yml."""

import argparse
import calendar
import json
import re
import unicodedata
from datetime import date
from pathlib import Path

import yaml
from pybtex.database import BibliographyData
from pybtex.database.input import bibtex


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "files" / "freire.bib"
DEFAULT_EXTRAS = ROOT / "_data" / "paper_extras.yml"
DEFAULT_IMAGES_DIR = ROOT / "images" / "papers"
DEFAULT_OUTPUT = ROOT / "_publications"
PUBLICATION_TYPES = {"article", "book", "inbook", "incollection", "inproceedings", "phdthesis", "mastersthesis", "techreport"}
MIN_PUBLICATION_YEAR = 2023
VALID_THEMES = {"harmonization", "discovery", "provenance", "urban-vis", "conservation"}
EXTRA_LINE_KEYS = {
    "github": "githuburl",
    "code": "githuburl",
    "video": "videourl",
    "demo": "demourl",
    "docs": "docsurl",
    "award": "awardurl",
}
MONTHS = {name.lower(): number for number, name in enumerate(calendar.month_name) if name}
MONTHS.update({name.lower(): number for number, name in enumerate(calendar.month_abbr) if name})


class DuplicateKeyParser(bibtex.Parser):
    """Keep duplicate source records instead of letting one abort generation."""

    def process_entry(self, entry_type, key, fields):
        if key in self.data.entries:
            duplicate_number = 2
            duplicate_key = f"{key}-{duplicate_number}"
            while duplicate_key in self.data.entries:
                duplicate_number += 1
                duplicate_key = f"{key}-{duplicate_number}"
            key = duplicate_key
        unique_fields = []
        seen_fields = set()
        for field_name, field_value in fields:
            if field_name.lower() in seen_fields:
                continue
            seen_fields.add(field_name.lower())
            unique_fields.append((field_name, field_value))
        super().process_entry(entry_type, key, unique_fields)


def field(entry, name, default=""):
    value = entry.fields.get(name, default)
    return str(value).strip()


def clean_text(value):
    value = re.sub(r"[{}]", "", value)
    return re.sub(r"\\([&%#])", r"\1", value).strip()


def publication_date(entry):
    year = field(entry, "year")
    if not year.isdigit():
        raise ValueError("missing or invalid year")

    month_value = field(entry, "month").lower().strip("{}")
    month = int(month_value) if month_value.isdigit() else MONTHS.get(month_value[:3], 1)
    month = min(max(month, 1), 12)
    day_value = field(entry, "day")
    day = int(day_value) if day_value.isdigit() else 1
    day = min(max(day, 1), calendar.monthrange(int(year), month)[1])
    return date(int(year), month, day)


def slugify(value):
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", normalized.lower()).strip("-")
    return slug or "publication"


def authors(entry):
    people = entry.persons.get("author", [])
    names = []
    for person in people:
        name = " ".join(person.first_names + person.middle_names + person.last_names)
        names.append(clean_text(name))
    if not names:
        return ""
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + ", and " + names[-1]


def venue(entry):
    return clean_text(field(entry, "journal") or field(entry, "booktitle") or field(entry, "publisher") or field(entry, "howpublished"))


def citation(entry, title, publication_year, publication_venue):
    parts = [authors(entry), f'"{title}."']
    if publication_venue:
        parts.append(publication_venue)
    parts.append(publication_year)
    return " ".join(part for part in parts if part)


def parse_note_extras(raw_note):
    """Extract key: url lines (e.g. github:, video:, demo:) from Zotero's Extra/note field."""
    extracted = {}
    kept_lines = []
    for line in raw_note.splitlines():
        match = re.match(r"^\s*(github|code|video|demo|docs|award)\s*:\s*(https?://\S+)\s*$", line, re.IGNORECASE)
        if match:
            target_field = EXTRA_LINE_KEYS[match.group(1).lower()]
            extracted[target_field] = match.group(2).strip()
        else:
            kept_lines.append(line)
    return extracted, "\n".join(kept_lines).strip()


def parse_keywords(entry):
    raw = field(entry, "keywords")
    if not raw:
        return [], False, False
    themes = []
    featured = False
    is_new = False
    for token in re.split(r"[,;]", raw):
        cleaned = token.strip().lower()
        if cleaned == "featured":
            featured = True
            continue
        if cleaned == "new":
            is_new = True
            continue
        if cleaned.startswith("theme:"):
            cleaned = cleaned.split(":", 1)[1].strip()
        if cleaned in VALID_THEMES and cleaned not in themes:
            themes.append(cleaned)
    return themes, featured, is_new


def find_convention_image(key, images_dir):
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        candidate = images_dir / f"{key}{ext}"
        if candidate.exists():
            return f"/images/papers/{candidate.name}"
    return ""


def load_extras(extras_path):
    if not extras_path or not extras_path.exists():
        return {}
    data = yaml.safe_load(extras_path.read_text(encoding="utf-8")) or {}
    return data if isinstance(data, dict) else {}


def render(entry, key, extras_map, images_dir):
    title = clean_text(field(entry, "title"))
    published = publication_date(entry)
    publication_venue = venue(entry)
    paper_url = field(entry, "url") or field(entry, "doi")
    if paper_url.startswith("10."):
        paper_url = "https://doi.org/" + paper_url

    note_extras, remaining_note = parse_note_extras(field(entry, "note"))
    abstract = clean_text(field(entry, "abstract") or remaining_note)
    slug = f"{published.isoformat()}-{slugify(title)}"

    entry_extras = dict(note_extras)
    entry_extras.update(extras_map.get(key, {}) or {})

    image_path = entry_extras.get("image") or find_convention_image(key, images_dir)
    kw_themes, kw_featured, kw_new = parse_keywords(entry)
    themes = entry_extras.get("themes") or kw_themes
    featured = bool(entry_extras.get("featured", kw_featured))
    is_new = bool(entry_extras.get("is_new", kw_new))
    author_str = authors(entry)

    metadata = {
        "title": title,
        "collection": "publications",
        "generated_by": "scripts/generate_publications.py",
        "permalink": f"/publication/{slug}",
        "date": published.isoformat(),
        "year": published.year,
        "authors": author_str,
        "venue": publication_venue,
        "citation": citation(entry, title, str(published.year), publication_venue),
        "bibtex_key": key,
    }
    if entry_extras.get("short_venue"):
        metadata["short_venue"] = entry_extras["short_venue"]
    if featured:
        metadata["featured"] = True
    if is_new:
        metadata["is_new"] = True
    if abstract:
        metadata["excerpt"] = abstract
    if paper_url:
        metadata["paperurl"] = paper_url
    if image_path:
        metadata["image"] = image_path
    for extra_key in ("githuburl", "videourl", "demourl", "docsurl", "eventurl", "eventlabel", "awardurl"):
        if entry_extras.get(extra_key):
            metadata[extra_key] = entry_extras[extra_key]
    if themes:
        metadata["themes"] = list(themes)

    lines = ["---"]
    for name, value in metadata.items():
        lines.append(f"{name}: {json.dumps(value, ensure_ascii=False)}")

    body_links = []
    if paper_url:
        body_links.append(f"[View publication]({paper_url})")
    if metadata.get("githuburl"):
        body_links.append(f"[GitHub]({metadata['githuburl']})")
    if metadata.get("videourl"):
        body_links.append(f"[Video]({metadata['videourl']})")
    if metadata.get("demourl"):
        body_links.append(f"[Demo]({metadata['demourl']})")
    if metadata.get("docsurl"):
        body_links.append(f"[Docs]({metadata['docsurl']})")
    if metadata.get("eventurl"):
        label = metadata.get("eventlabel") or "Program"
        body_links.append(f"[{label}]({metadata['eventurl']})")
    if metadata.get("awardurl"):
        body_links.append(f"[Award]({metadata['awardurl']})")

    lines.extend(["---", "", " · ".join(body_links)])
    return slug + ".md", "\n".join(lines).rstrip() + "\n"


def generate(source, output, extras_path=DEFAULT_EXTRAS, images_dir=DEFAULT_IMAGES_DIR, clean=True):
    bibliography: BibliographyData = DuplicateKeyParser().parse_file(str(source))
    extras_map = load_extras(extras_path)
    output.mkdir(parents=True, exist_ok=True)
    generated = {}
    skipped = []

    for key, entry in bibliography.entries.items():
        if entry.type.lower() not in PUBLICATION_TYPES:
            continue
        if field(entry, "year").isdigit() and int(field(entry, "year")) < MIN_PUBLICATION_YEAR:
            continue
        try:
            filename, contents = render(entry, key, extras_map, images_dir)
        except ValueError as error:
            skipped.append(f"{key}: {error}")
            continue
        if filename in generated:
            filename = f"{Path(filename).stem}-{slugify(key)}.md"
        generated[filename] = contents

    if clean:
        for existing in output.glob("*.md"):
            existing.unlink()
    for filename, contents in generated.items():
        (output / filename).write_text(contents, encoding="utf-8")

    print(f"Generated {len(generated)} publications in {output}")
    for warning in skipped:
        print(f"Skipped {warning}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--extras", type=Path, default=DEFAULT_EXTRAS)
    parser.add_argument("--images-dir", type=Path, default=DEFAULT_IMAGES_DIR)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--keep-existing", action="store_true", help="Do not remove old markdown files")
    args = parser.parse_args()
    generate(args.source, args.output, extras_path=args.extras, images_dir=args.images_dir, clean=not args.keep_existing)


if __name__ == "__main__":
    main()
