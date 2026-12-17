# Juliana Freire's Academic Website (`julianafreire.github.io`)

Source repository for [https://julianafreire.github.io](https://julianafreire.github.io), built with Jekyll (based on Academic Pages / Minimal Mistakes) and deployed automatically via GitHub Pages from the `master` branch.

---

## 1. Repository Map

| Path | Purpose |
| :--- | :--- |
| `_pages/about.md` | **Home (`/`)**: short bio, interactive Research Themes, parallel **Recent Papers** + scrollable **News** panels. |
| `_pages/research.md` | **Research (`/research/`)**: project overviews, challenges, systems, paper/GitHub links, and figures (`images/research/`). |
| `_pages/publications.html` | **Publications (`/publications/`)**: filterable list of recent papers (2023 to present) with thumbnails, links, and theme tags. |
| `_pages/talks.html` | **Talks (`/talks/`)**: keynotes, distinguished lectures, invited talks, tutorials, and panels. |
| `_data/research_themes.yml` | Defines the research themes shown on the homepage and used as interactive filter tags on papers. |
| `files/freire.bib` | Master BibTeX file exported from Zotero. |
| `_data/paper_extras.yml` | Persistent sidecar file (keyed by BibTeX key) for extra links (`githuburl`, `videourl`, `demourl`), thumbnails, `featured` flags, and theme tags. |
| `images/papers/` | Paper thumbnail figures (auto-matched when named `<bibtex_key>.png`, `.jpg`, or `.webp`). |
| `scripts/generate_publications.py` | Generates `_publications/*.md` by combining `files/freire.bib`, `images/papers/`, and `_data/paper_extras.yml`. |
| `_publications/` | **Generated output** (do not edit files in `_publications/` by hand; they are recreated by `scripts/generate_publications.py`). |
| `_config.yml` & `_data/navigation.yml` | Site settings, left-sidebar profile links, and top navigation bar links. |
| `_sass/layout/_page.scss` | Custom styling for the homepage, research figures, publications list, theme pills, and talks list. |

---

## 2. How the Unified Publications Pipeline Works

Both the **Homepage (`Recent Papers`)** and the **Publications page (`/publications/`)** are driven by a single pipeline so you never have to enter a paper in two places:

```text
files/freire.bib (from Zotero)  ─┐
images/papers/<bibtex_key>.png  ─┼──► scripts/generate_publications.py ──► _publications/*.md
_data/paper_extras.yml          ─┘                                              │
                                                        ┌───────────────────────┴───────────────────────┐
                                                        ▼                                               ▼
                                            Homepage Recent Papers                         Publications Page (/publications/)
                                         (papers with featured: true)                        (all papers from 2023 onward)
```

> **Important:** `scripts/generate_publications.py` deletes and regenerates all `.md` files inside `_publications/` on every run. Never hand-edit files in `_publications/`; put metadata in Zotero (`files/freire.bib`), `images/papers/`, or `_data/paper_extras.yml` instead.

---

## 3. Low-Overhead Workflow: Adding a New Paper

You can add a new paper (including its thumbnail figure, theme tags, GitHub link, and video link) in **under one minute** using either Zotero directly or `_data/paper_extras.yml`.

### Step 1: Add the Paper in Zotero and Export `files/freire.bib`

1. Add the paper and attach its PDF in **Zotero** as usual.
2. *(Optional, directly inside Zotero)* Add **Zotero Tags** for research themes and homepage visibility. Zotero exports these into `keywords = {...}` automatically:
   - Theme tag IDs (defined in `_data/research_themes.yml`):
     - `harmonization` (*Data Harmonization*)
     - `discovery` (*Data Discovery*)
     - `provenance` (*Provenance & AI Agents*)
     - `urban-vis` (*Urban & Visual Analytics*)
     - `conservation` (*AI for Conservation*)
   - `featured`: includes the paper in the **Recent Papers** panel on the homepage.
   - `new`: displays a `NEW` badge next to the venue on the homepage.
3. *(Optional, directly inside Zotero)* Add extra links in Zotero's **Extra** field (one `key: url` per line). `generate_publications.py` parses these automatically and strips them out so they do not clutter the paper abstract:
   ```text
   github: https://github.com/VIDA-NYU/my-repo
   video: https://www.youtube.com/watch?v=...
   demo: https://...
   docs: https://...
   award: https://...
   ```
4. Export your Zotero collection as BibTeX to `files/freire.bib`.

### Step 2: Save a Key Figure Thumbnail

Take a screenshot of a representative figure from the paper (`Cmd + Shift + 4` on macOS) and save it in `images/papers/` named after the paper's BibTeX key:

```text
images/papers/<bibtex_key>.png
```

( `.jpg`, `.jpeg`, and `.webp` are also detected automatically.) For example, if the BibTeX entry starts with `@article{castelo_urbantrace_2026, ...}`, naming the image `images/papers/castelo_urbantrace_2026.png` attaches it automatically without editing any YAML file.

### Step 3 (Alternative or Override): `_data/paper_extras.yml`

If you prefer not to store links or tags in Zotero, or want to specify a shorter venue name (`short_venue`) for the homepage card, add an entry under the paper's BibTeX key in `_data/paper_extras.yml`. Because this file lives outside `files/freire.bib`, re-exporting from Zotero will never overwrite it:

```yaml
castelo_urbantrace_2026:
  featured: true
  is_new: true
  short_venue: "IEEE VIS / IEEE TVCG"
  image: "/images/papers/urbantrace-2026.png"   # optional if named <bibtex_key>.png
  githuburl: "https://github.com/VIDA-NYU/urbanTrace"
  videourl: "https://www.youtube.com/watch?v=..."
  demourl: "https://..."
  docsurl: "https://..."
  eventurl: "https://ieeevis.org/year/2026/program/content/..."
  eventlabel: "IEEE VIS"
  awardurl: "https://..."
  themes: ["urban-vis", "discovery", "harmonization"]
```

Values in `_data/paper_extras.yml` take precedence over Zotero `keywords` and `Extra` lines.

### Step 4: Regenerate the Publication Files

From the repository root, run:

```bash
python3 scripts/generate_publications.py
```

This updates `_publications/*.md` for both the homepage and `/publications/`. Note that `generate_publications.py` requires `pybtex` and `pyyaml` (`pip install pybtex pyyaml`).

---

## 4. Updating Other Sections of the Website

- **Homepage Bio & News (`_pages/about.md`):**
  - Edit `.home-bio` at the top of `_pages/about.md` to update your bio.
  - Add new `<li class="home-news-item">...</li>` entries at the top of `<ul class="home-news-list">` to post news items inside the scrollable **News** panel.
- **Research Themes (`_data/research_themes.yml`):**
  - Add, rename, or edit themes (`id`, `tag`, `url`, `summary`). Any theme added here automatically appears in the homepage Research Themes grid and in the `/publications/` filter bar.
- **Research Page (`_pages/research.md`):**
  - Edit project descriptions and place accompanying figures in `images/research/`.
- **Talks Page (`_pages/talks.html`):**
  - Add new keynotes, invited talks, tutorials, or panels at the top of the corresponding `<ul class="talk-list">` section.
- **Navigation & Sidebar (`_data/navigation.yml`, `_config.yml`):**
  - Top navigation tabs are configured in `_data/navigation.yml`.
  - Sidebar profile links (Google Scholar, ORCID, PubMed, GitHub, LinkedIn) are configured under `author:` in `_config.yml` (for `github` and `linkedin`, enter only the username/handle path rather than the full URL).

---

## 5. Previewing Locally & Publishing

### Preview Locally

If you use Bundler with all Jekyll gems installed:

```bash
bundle exec jekyll serve -l -H 127.0.0.1
```

Or, using Homebrew Ruby's standalone Jekyll binary directly (without needing `Gemfile.lock` plugins locally):

```bash
cat << 'EOF' > /tmp/jekyll_local.yml
url: "http://localhost:4000"
plugins: []
whitelist: []
EOF

/opt/homebrew/lib/ruby/gems/4.0.0/bin/jekyll serve \
  --source /Users/juliana/Dropbox/WebPage/GitHub/julianafreire.github.io \
  --destination /tmp/juliana_jekyll_site_preview \
  --config /Users/juliana/Dropbox/WebPage/GitHub/julianafreire.github.io/_config.yml,/tmp/jekyll_local.yml \
  --host 127.0.0.1 --port 4000 --livereload
```

Open [http://localhost:4000/](http://localhost:4000/) in your browser. Edits to Markdown, HTML, data files, and Sass rebuild automatically; edits to `_config.yml` require restarting `jekyll serve`.

### Publish to GitHub Pages

Once your local preview looks good, commit and push to `master` (remember to run `python3 scripts/generate_publications.py` before committing if you updated `files/freire.bib` or `_data/paper_extras.yml`):

```bash
git add -A
git commit -m "Update publications and news"
git push origin master
```

GitHub Pages automatically builds and publishes updates to [https://julianafreire.github.io](https://julianafreire.github.io) within 1 to 2 minutes.
